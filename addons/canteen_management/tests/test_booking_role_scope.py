from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests.common import TransactionCase


class TestBookingRoleScope(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.booking_model = cls.env["canteen.meal.booking"]
        cls.product = cls.env["product.product"].create({"name": "Role scope test meal"})
        cls.manager = cls._user("manager")
        cls.cashier = cls._user("cashier")
        cls.owner = cls._user("user")
        cls.slot = cls.env["canteen.meal.slot"].create({
            "name": "Role scope test slot",
            "product_id": cls.product.id,
            "start_at": "2099-12-01 11:00:00",
            "end_at": "2099-12-01 12:00:00",
            "capacity": 3,
        })
        cls.slot.action_open_slot()
        values = {"partner_id": cls.owner.partner_id.id, "slot_id": cls.slot.id, "state": "draft"}
        cls.allowed, cls.excluded = cls.booking_model.create([values, values])

    @classmethod
    def _user(cls, role):
        group = cls.env.ref(f"canteen_management.group_canteen_{role}")
        return cls.env["res.users"].create({
            "name": f"Booking scope {role}",
            "login": f"test_canteen_booking_scope_{role}",
            "group_ids": [(6, 0, [cls.env.ref("base.group_user").id, group.id])],
        })

    def test_confirm_batch_preserves_out_of_scope_records(self):
        rule = self.env.ref("canteen_management.access_booking_manager")
        rule.domain = repr([("id", "=", self.allowed.id)])
        batch = (self.allowed | self.excluded).with_user(self.manager)
        self.assertFalse(batch.env.su)
        with self.assertRaises(AccessError), self.env.cr.savepoint():
            batch.action_confirm_booking()
        self.assertEqual((self.allowed | self.excluded).mapped("state"), ["draft", "draft"])
        self.assertEqual(self.slot.booked_count, 0)
        self.allowed.with_user(self.manager).action_confirm_booking()
        self.assertEqual(self.allowed.state, "confirmed")
        self.assertEqual(self.slot.booked_count, 1)

    def test_read_alone_does_not_authorize_workflow(self):
        record = self.allowed
        cashier_record = record.with_user(self.cashier)
        owner_record = record.with_user(self.owner)
        self.assertFalse(cashier_record.has_access("read"))
        self.assertTrue(owner_record.has_access("read"))
        with self.assertRaises(AccessError), self.env.cr.savepoint():
            owner_record.action_confirm_booking()
        record.with_user(self.manager).action_confirm_booking()
        self.assertTrue(cashier_record.has_access("read"))
        self.assertFalse(cashier_record.has_access("write"))
        with self.assertRaises(AccessError), self.env.cr.savepoint():
            owner_record.action_mark_booking_served()
        self.assertEqual(record.state, "confirmed")
        self.assertEqual(self.slot.booked_count, 1)
        cashier_record.action_mark_booking_served()
        self.assertEqual(record.state, "served")
        self.assertEqual(self.slot.booked_count, 1)

    def test_owner_reads_booking_on_full_and_closed_slot_and_self_cancels(self):
        booking_model = self.booking_model.with_user(self.owner)
        booking = booking_model.create({"slot_id": self.slot.id, "quantity": 3})
        self.assertEqual(self.slot.state, "full")
        self.assertEqual(booking.slot_id.name, self.slot.name)
        booking.invalidate_recordset(["can_cancel_booking"])
        self.assertTrue(booking.can_cancel_booking)
        booking.invalidate_recordset(["can_cancel_booking"])
        self.assertFalse(booking.with_user(self.cashier).can_cancel_booking)
        booking.invalidate_recordset(["can_cancel_booking"])
        self.assertTrue(booking.with_user(self.manager).can_cancel_booking)
        self.allowed.invalidate_recordset(["can_cancel_booking"])
        self.assertFalse(self.allowed.with_user(self.owner).can_cancel_booking)
        self.allowed.invalidate_recordset(["can_cancel_booking"])
        self.assertTrue(self.allowed.with_user(self.manager).can_cancel_booking)

        booking.action_cancel_booking()
        self.assertEqual(booking.state, "cancelled")
        self.assertEqual(self.slot.state, "open")
        self.assertEqual(self.slot.booked_count, 0)

        second_booking = booking_model.create({"slot_id": self.slot.id, "quantity": 1})
        self.slot.with_user(self.manager).action_close_slot()
        self.assertEqual(self.slot.state, "closed")
        self.assertEqual(second_booking.slot_id.name, self.slot.name)
        second_booking.invalidate_recordset(["can_cancel_booking"])
        self.assertFalse(second_booking.can_cancel_booking)
        with self.assertRaises(UserError), self.env.cr.savepoint():
            second_booking.action_cancel_booking()

    def test_owner_cannot_self_cancel_inside_30_minute_cutoff(self):
        now = fields.Datetime.now()
        near_slot = self.env["canteen.meal.slot"].with_user(self.manager).create({
            "name": "Near cutoff slot",
            "product_id": self.product.id,
            "start_at": now + timedelta(minutes=20),
            "end_at": now + timedelta(minutes=80),
            "capacity": 2,
        })
        near_slot.with_user(self.manager).action_open_slot()
        booking = self.booking_model.with_user(self.owner).create({"slot_id": near_slot.id, "quantity": 1})
        booking.invalidate_recordset(["can_cancel_booking"])
        self.assertFalse(booking.can_cancel_booking)
        with self.assertRaises(UserError), self.env.cr.savepoint():
            booking.action_cancel_booking()
        booking.invalidate_recordset(["can_cancel_booking"])
        self.assertTrue(booking.with_user(self.manager).can_cancel_booking)
        booking.with_user(self.manager).action_cancel_booking()
        self.assertEqual(booking.state, "cancelled")

    def test_partner_student_fields_role_visibility_and_write_guard(self):
        partner_creation = self.env.ref("base.group_partner_manager")
        base_user = self.env.ref("base.group_user")
        contact_editor = self.env["res.users"].create({
            "name": "External contact editor",
            "login": "test_canteen_contact_editor",
            "group_ids": [(6, 0, [base_user.id, partner_creation.id])],
        })
        cashier_editor = self.env["res.users"].create({
            "name": "Cashier contact editor",
            "login": "test_canteen_cashier_editor",
            "group_ids": [(6, 0, [base_user.id, partner_creation.id, self.env.ref("canteen_management.group_canteen_cashier").id])],
        })
        manager_editor = self.env["res.users"].create({
            "name": "Manager contact editor",
            "login": "test_canteen_manager_editor",
            "group_ids": [(6, 0, [base_user.id, partner_creation.id, self.env.ref("canteen_management.group_canteen_manager").id])],
        })

        partner_model = self.env["res.partner"]
        student = partner_model.with_user(manager_editor).create({
            "name": "Student PII Target",
            "is_canteen_student": True,
            "canteen_student_code": "UTH2026999",
            "canteen_student_class": "CNTT22",
        })

        for user in (contact_editor, self.owner):
            scoped = partner_model.with_user(user)
            fields_meta = scoped.fields_get()
            for fname in ("is_canteen_student", "canteen_student_code", "canteen_student_class"):
                self.assertNotIn(fname, fields_meta)
            form_arch = scoped.get_view(view_type="form")["arch"]
            self.assertNotIn("canteen_student", form_arch)
            with self.assertRaises(AccessError), self.env.cr.savepoint():
                student.with_user(user).read(["canteen_student_code"])

        # External contact editor can manage non-student partner data, but cannot read/write student PII.
        normal = partner_model.with_user(contact_editor).create({"name": "Ordinary Supplier"})
        self.assertEqual(normal.name, "Ordinary Supplier")
        with self.assertRaises(AccessError), self.env.cr.savepoint():
            partner_model.with_user(contact_editor).create({"name": "Fake PII", "is_canteen_student": True})
        with self.assertRaises(AccessError), self.env.cr.savepoint():
            student.with_user(contact_editor).write({"canteen_student_code": "HACK"})
        student.with_user(contact_editor).write({"phone": "0909000111"})
        self.assertEqual(student.phone, "0909000111")

        # Canteen user cannot elevate their own res.partner record into a verified student profile.
        with self.assertRaises(AccessError), self.env.cr.savepoint():
            self.owner.partner_id.with_user(self.owner).write({"is_canteen_student": True})

        # Cashier can read student PII (readonly in view), but cannot modify or forge it.
        cashier_partner = partner_model.with_user(cashier_editor)
        data = student.with_user(cashier_editor).read([
            "is_canteen_student",
            "canteen_student_code",
            "canteen_student_class",
        ])
        self.assertEqual(data[0]["canteen_student_code"], "UTH2026999")
        cashier_arch = cashier_partner.get_view(view_type="form")["arch"]
        self.assertIn("canteen_student", cashier_arch)
        with self.assertRaises(AccessError), self.env.cr.savepoint():
            student.with_user(cashier_editor).write({"canteen_student_code": "HACK"})
        with self.assertRaises(AccessError), self.env.cr.savepoint():
            cashier_partner.create({"name": "Fake Student", "is_canteen_student": True})
        walkin = cashier_partner.create({"name": "Walk-in Guest", "is_canteen_student": False})
        self.assertFalse(walkin.sudo().is_canteen_student)
        student.with_user(cashier_editor).write({"phone": "0909000222"})
        self.assertEqual(student.phone, "0909000222")
