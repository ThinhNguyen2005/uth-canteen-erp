# -*- coding: utf-8 -*-
import logging

import psycopg2

from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError, ValidationError

_logger = logging.getLogger(__name__)


class CanteenMealSlot(models.Model):
    _name = "canteen.meal.slot"
    _description = "Canteen Meal Slot"
    _inherit = ["mail.thread"]
    _order = "start_at, id"

    SLOT_LOCK_TIMEOUT = "3000ms"

    ALLOWED_STATE_TRANSITIONS = {
        "draft": {"open", "full"},
        "open": {"full", "closed"},
        "full": {"open", "closed"},
        "closed": set(),
    }

    name = fields.Char(
        string="Tên ca ăn",
        required=True,
        size=128,
        index=True,
        tracking=True,
    )
    product_id = fields.Many2one(
        comodel_name="product.product",
        string="Món / Suất ăn",
        required=True,
        ondelete="restrict",
        index=True,
        tracking=True,
    )
    start_at = fields.Datetime(
        string="Thời điểm bắt đầu",
        required=True,
        index=True,
        tracking=True,
    )
    end_at = fields.Datetime(
        string="Thời điểm kết thúc",
        required=True,
        index=True,
        tracking=True,
    )
    capacity = fields.Integer(
        string="Sức chứa tối đa",
        required=True,
        default=50,
        tracking=True,
    )
    booked_count = fields.Integer(
        string="Số suất đã đặt",
        compute="_compute_booked_count",
        store=True,
        precompute=True,
        index=True,
        readonly=True,
        copy=False,
    )
    state = fields.Selection(
        selection=[
            ("draft", "Nháp"),
            ("open", "Mở đặt chỗ"),
            ("full", "Đã hết chỗ"),
            ("closed", "Đã kết thúc"),
        ],
        string="Trạng thái",
        required=True,
        default="draft",
        copy=False,
        index=True,
        tracking=True,
    )
    booking_ids = fields.One2many(
        comodel_name="canteen.meal.booking",
        inverse_name="slot_id",
        string="Danh sách đặt chỗ",
    )
    active = fields.Boolean(
        string="Hiệu lực",
        required=True,
        default=True,
    )

    _check_time_range = models.Constraint(
        "CHECK(start_at < end_at)",
        "Thời gian bắt đầu ca ăn phải trước thời gian kết thúc!",
    )
    _check_non_negative_capacity = models.Constraint(
        "CHECK(capacity >= 0)",
        "Sức chứa tối đa của ca ăn không được âm!",
    )
    _check_non_negative_booked_count = models.Constraint(
        "CHECK(booked_count >= 0)",
        "Số suất đã đặt không được âm!",
    )
    _check_booked_within_capacity = models.Constraint(
        "CHECK(booked_count <= capacity)",
        "Số suất đã đặt không được vượt quá sức chứa tối đa!",
    )
    _check_open_capacity_positive = models.Constraint(
        "CHECK(state != 'open' OR capacity > 0)",
        "Ca ăn đang mở đặt chỗ phải có sức chứa lớn hơn 0!",
    )

    @api.depends("booking_ids.state", "booking_ids.quantity")
    def _compute_booked_count(self):
        counts = {}
        if self.ids:
            grouped = self.env["canteen.meal.booking"].sudo()._read_group(
                domain=[
                    ("slot_id", "in", self.ids),
                    ("state", "in", ["confirmed", "served"]),
                ],
                groupby=["slot_id"],
                aggregates=["quantity:sum"],
            )
            counts = {slot.id: total or 0 for slot, total in grouped if slot}

        for slot in self:
            slot.booked_count = counts.get(slot.id, 0)

    @api.constrains("start_at", "end_at")
    def _check_time_range_values(self):
        for slot in self:
            if slot.start_at and slot.end_at and slot.start_at >= slot.end_at:
                raise ValidationError(
                    _("Thời gian bắt đầu ca ăn phải trước thời gian kết thúc!")
                )

    @api.constrains("state", "capacity", "booked_count")
    def _check_capacity_values(self):
        for slot in self:
            if slot.capacity < 0:
                raise ValidationError(_("Sức chứa tối đa của ca ăn không được âm!"))
            if slot.booked_count < 0:
                raise ValidationError(_("Số suất đã đặt không được âm!"))
            if slot.booked_count > slot.capacity:
                raise ValidationError(
                    _("Số suất đã đặt không được vượt quá sức chứa tối đa!")
                )
            if slot.state == "open" and slot.capacity <= 0:
                raise ValidationError(
                    _("Ca ăn đang mở đặt chỗ phải có sức chứa lớn hơn 0!")
                )

    def _check_manager_access(self):
        if not self.env.su and not self.env.user.has_group(
            "canteen_management.group_canteen_manager"
        ):
            raise AccessError(
                _("Chỉ Quản lý Căn tin mới có quyền mở hoặc đóng ca ăn!")
            )

    def _sync_capacity_state(self):
        for slot in self:
            if slot.state == "open" and slot.booked_count >= slot.capacity:
                slot.sudo().write({"state": "full"})
            elif slot.state == "full" and slot.booked_count < slot.capacity:
                slot.sudo().write({"state": "open"})

    def _lock_for_update(self, slot_ids=None, nowait=False):
        raw_ids = self.ids if slot_ids is None else slot_ids
        ordered_ids = sorted(
            {
                sid
                for sid in raw_ids
                if isinstance(sid, int) and not isinstance(sid, bool) and sid > 0
            }
        )
        if not ordered_ids:
            return {}

        slot_model = self.env["canteen.meal.slot"].sudo()
        booking_model = self.env["canteen.meal.booking"].sudo()
        slot_model.flush_model(
            ["capacity", "booked_count", "state", "active", "start_at"]
        )
        booking_model.flush_model(["partner_id", "slot_id", "state", "quantity"])

        cr = self.env.cr
        lock_clause = "FOR UPDATE NOWAIT" if nowait else "FOR UPDATE"
        query = (
            "SELECT id, capacity, booked_count, state, active "
            "FROM canteen_meal_slot "
            "WHERE id IN %s "
            "ORDER BY id ASC "
            f"{lock_clause}"
        )
        try:
            with cr.savepoint():
                prev_timeout = None
                if not nowait:
                    cr.execute("SELECT current_setting('lock_timeout')")
                    row = cr.fetchone()
                    prev_timeout = row[0] if row else None
                    cr.execute(
                        "SELECT set_config('lock_timeout', %s, true)",
                        (self.SLOT_LOCK_TIMEOUT,),
                    )
                cr.execute(query, (tuple(ordered_ids),))
                locked_rows = cr.dictfetchall()
                if prev_timeout is not None:
                    cr.execute(
                        "SELECT set_config('lock_timeout', %s, true)",
                        (prev_timeout,),
                    )
        except psycopg2.OperationalError as err:
            pgcode = getattr(err, "pgcode", None)
            if pgcode == "55P03":
                _logger.warning(
                    "Lock contention on canteen.meal.slot ids %s: %s",
                    ordered_ids,
                    err,
                )
                raise UserError(
                    _(
                        "Hệ thống đang bận xử lý lượt đặt khác cho ca ăn này, vui lòng thử lại sau giây lát!"
                    )
                ) from err
            if pgcode in ("40001", "40P01"):
                _logger.warning(
                    "Transaction contention (%s) on canteen.meal.slot ids %s; propagating for transaction retry: %s",
                    pgcode,
                    ordered_ids,
                    err,
                )
            raise

        if not locked_rows:
            return {}

        locked_ids = sorted(row["id"] for row in locked_rows)
        cr.execute(
            "SELECT slot_id, COALESCE(SUM(quantity), 0) AS booked_count "
            "FROM canteen_meal_booking "
            "WHERE slot_id IN %s AND state IN ('confirmed', 'served') "
            "GROUP BY slot_id",
            (tuple(locked_ids),),
        )
        fresh_counts = {
            row["slot_id"]: int(row["booked_count"] or 0)
            for row in cr.dictfetchall()
        }

        slot_model.browse(locked_ids).invalidate_recordset(
            ["capacity", "booked_count", "state", "active", "start_at"]
        )

        result = {}
        for row in locked_rows:
            row_data = dict(row)
            row_data["booked_count"] = fresh_counts.get(row["id"], 0)
            result[row["id"]] = row_data
        return result

    @api.model_create_multi
    def create(self, vals_list):
        self._check_manager_access()
        self.check_access("create")
        return super().create(vals_list)

    def write(self, vals):
        self.check_access("read")
        self._check_manager_access()
        self.check_access("write")
        changed_fields = set(vals)
        locked_slots = {}
        if self.ids and ({"active", "capacity", "state"} & changed_fields):
            locked_slots = self._lock_for_update()
            self.invalidate_recordset(
                ["capacity", "booked_count", "state", "active", "start_at"]
            )
        if vals.get("active") is False and self.ids:
            active_bookings = self.env["canteen.meal.booking"].sudo().search_count(
                [
                    ("slot_id", "in", self.ids),
                    ("state", "=", "confirmed"),
                ]
            )
            if active_bookings:
                raise UserError(
                    _(
                        "Không thể vô hiệu hóa ca ăn đang còn phiếu đặt chỗ đã xác nhận!"
                    )
                )
        if "capacity" in vals:
            new_capacity = vals["capacity"]
            if (
                not isinstance(new_capacity, int)
                or isinstance(new_capacity, bool)
                or new_capacity < 0
            ):
                raise ValidationError(_("Sức chứa tối đa của ca ăn không được âm!"))
            for slot in self:
                booked_count = (
                    locked_slots[slot.id]["booked_count"]
                    if slot.id in locked_slots
                    else slot.booked_count
                )
                if booked_count > new_capacity:
                    raise ValidationError(
                        _("Số suất đã đặt không được vượt quá sức chứa tối đa!")
                    )
                target_state = vals["state"] if "state" in vals else slot.state
                if target_state == "open" and new_capacity <= 0:
                    raise ValidationError(
                        _("Ca ăn đang mở đặt chỗ phải có sức chứa lớn hơn 0!")
                    )
        if "state" in vals:
            target_state = vals["state"]
            allow_direct = self.env.su
            for slot in self:
                if target_state == slot.state:
                    continue
                allowed = self.ALLOWED_STATE_TRANSITIONS.get(slot.state, set())
                if target_state not in allowed:
                    raise ValidationError(
                        _("Không thể chuyển trạng thái ca ăn từ '%s' sang '%s'!")
                        % (slot.state, target_state)
                    )
                if not allow_direct:
                    raise AccessError(
                        _(
                            "Không được ghi trực tiếp trạng thái ca ăn; vui lòng dùng hành động Mở ca hoặc Đóng ca!"
                        )
                    )
        res = super().write(vals)
        if "capacity" in vals and "state" not in vals:
            self._sync_capacity_state()
        return res

    def unlink(self):
        self.check_access("read")
        self._check_manager_access()
        self.check_access("unlink")
        return super().unlink()

    def action_open_slot(self):
        self._check_manager_access()
        self.check_access("read")
        if not self:
            return True
        locked_slots = self._lock_for_update()
        self.invalidate_recordset(
            ["capacity", "booked_count", "state", "active", "start_at"]
        )
        next_states = {}
        for slot in self:
            if slot.state != "draft":
                raise UserError(_("Chỉ có thể mở ca ăn đang ở trạng thái Nháp!"))
            if not slot.active:
                raise UserError(_("Không thể mở ca ăn đã bị vô hiệu hóa!"))
            if slot.capacity <= 0:
                raise UserError(
                    _("Sức chứa ca ăn phải lớn hơn 0 trước khi mở đặt chỗ!")
                )
            booked_count = (
                locked_slots[slot.id]["booked_count"]
                if slot.id in locked_slots
                else slot.booked_count
            )
            next_states[slot.id] = "full" if booked_count >= slot.capacity else "open"
        for slot in self:
            slot.sudo().write({"state": next_states[slot.id]})
        return True

    def action_close_slot(self):
        self._check_manager_access()
        self.check_access("read")
        if not self:
            return True
        self._lock_for_update()
        self.invalidate_recordset(
            ["capacity", "booked_count", "state", "active", "start_at"]
        )
        for slot in self:
            if slot.state not in ("open", "full"):
                raise UserError(
                    _("Chỉ có thể đóng ca ăn đang ở trạng thái Mở hoặc Đã hết chỗ!")
                )
        for slot in self:
            slot.sudo().write({"state": "closed"})
        return True
