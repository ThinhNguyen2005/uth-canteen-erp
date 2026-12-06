# -*- coding: utf-8 -*-
from odoo import _, api, fields, models
from odoo.exceptions import AccessError, ValidationError


class ResPartner(models.Model):
    _inherit = "res.partner"

    CANTEEN_STUDENT_FIELDS = frozenset(
        {"is_canteen_student", "canteen_student_code", "canteen_student_class"}
    )

    is_canteen_student = fields.Boolean(
        string="Là sinh viên UTH",
        default=False,
        index=True,
        groups="canteen_management.group_canteen_cashier,canteen_management.group_canteen_manager",
    )
    canteen_student_code = fields.Char(
        string="Mã số sinh viên (MSSV)",
        size=32,
        index=True,
        copy=False,
        groups="canteen_management.group_canteen_cashier,canteen_management.group_canteen_manager",
    )
    canteen_student_class = fields.Char(
        string="Lớp / Khoa",
        size=64,
        groups="canteen_management.group_canteen_cashier,canteen_management.group_canteen_manager",
    )

    _unique_canteen_student_code = models.UniqueIndex(
        "(canteen_student_code) WHERE canteen_student_code IS NOT NULL AND canteen_student_code != ''",
        "Mã số sinh viên (MSSV) phải là duy nhất trên toàn hệ thống!",
    )

    @api.constrains("is_company", "is_canteen_student")
    def _check_student_not_company(self):
        for partner in self:
            if partner.is_company and partner.is_canteen_student:
                raise ValidationError(
                    _("Đối tác loại công ty không thể đánh dấu là sinh viên UTH!")
                )

    @api.constrains("canteen_student_code")
    def _check_canteen_student_code(self):
        partner_model = self.sudo()
        for partner in self:
            code = partner.canteen_student_code
            if not code:
                continue
            if any(ch.isspace() for ch in code):
                raise ValidationError(
                    _("Mã số sinh viên (MSSV) không được chứa khoảng trắng!")
                )
            duplicate_count = partner_model.search_count([
                ("id", "!=", partner.id),
                ("canteen_student_code", "=", code),
            ])
            if duplicate_count:
                raise ValidationError(
                    _("Mã số sinh viên (MSSV) phải là duy nhất trên toàn hệ thống!")
                )

    def _is_canteen_manager(self):
        return self.env.su or self.env.user.has_group(
            "canteen_management.group_canteen_manager"
        )

    @api.model_create_multi
    def create(self, vals_list):
        if not self._is_canteen_manager():
            for vals in vals_list:
                if any(vals.get(field) for field in self.CANTEEN_STUDENT_FIELDS):
                    raise AccessError(
                        _("Chỉ Quản lý Căn tin mới có quyền thiết lập thông tin sinh viên UTH!")
                    )
        return super().create(vals_list)

    def write(self, vals):
        touched = self.CANTEEN_STUDENT_FIELDS & set(vals)
        if touched and not self._is_canteen_manager():
            if not self.env.user.has_group("canteen_management.group_canteen_cashier"):
                raise AccessError(
                    _("Chỉ Quản lý Căn tin mới có quyền chỉnh sửa thông tin sinh viên UTH!")
                )
            for partner in self:
                partner_su = partner.sudo()
                for field in touched:
                    if (partner_su[field] or False) != (vals[field] or False):
                        raise AccessError(
                            _("Chỉ Quản lý Căn tin mới có quyền chỉnh sửa thông tin sinh viên UTH!")
                        )
            vals = {k: v for k, v in vals.items() if k not in touched}
            if not vals:
                return True
        return super().write(vals)
