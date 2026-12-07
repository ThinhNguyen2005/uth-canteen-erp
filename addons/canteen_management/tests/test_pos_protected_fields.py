from odoo.exceptions import AccessError
from odoo.tests.common import new_test_user
from odoo.addons.point_of_sale.tests.common import TestPoSCommon


class TestCanteenPosProtectedFields(TestPoSCommon):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.cashier = new_test_user(
            cls.env,
            login="canteen_pos_guard_cashier",
            groups="base.group_user,point_of_sale.group_pos_user",
            company_id=cls.company.id,
            company_ids=[(6, 0, cls.company.ids)],
        )
        cls.session = cls.env["pos.session"].with_user(cls.cashier).create({
            "config_id": cls.basic_config.id,
        })
        cls.orders = cls.env["pos.order"].with_user(cls.cashier)

    def _new_order(self, **values):
        self.assertFalse(self.orders.env.su)
        return self.orders.create({
            "session_id": self.session.id,
            "amount_paid": 0,
            "amount_total": 0,
            "amount_tax": 0,
            "amount_return": 0,
            **values,
        })

    def test_create_ignores_empty_protected_fields(self):
        order = self._new_order(service_state=False, fulfillment_type=None)
        self.assertFalse(order.service_state)
        self.assertFalse(order.fulfillment_type)

    def test_numeric_zero_is_not_an_empty_protected_value(self):
        order = self._new_order()
        order.write({"service_state": None, "fulfillment_type": False})
        for field in ("service_state", "fulfillment_type"):
            with self.subTest(field=field), self.assertRaises(AccessError), self.env.cr.savepoint():
                self._new_order(**{field: 0})
            with self.subTest(field=field), self.assertRaises(AccessError), self.env.cr.savepoint():
                order.write({field: 0})
        self.assertFalse(order.service_state)
        self.assertFalse(order.fulfillment_type)

    def test_cashier_keeps_system_only_fields_untouched(self):
        samples = {
            "canteen_request_key": "test-request-key",
            "canteen_request_hash": "test-request-hash",
            "canteen_tracking_token": "test-tracking-token",
        }
        order = self._new_order(**dict.fromkeys(samples, None))
        order.sudo().write(samples)
        order.write({**dict.fromkeys(samples, False), "internal_note": "Cashier note"})
        self.assertEqual(order.internal_note, "Cashier note")
        for field, value in samples.items():
            with self.subTest(field=field), self.assertRaises(AccessError), self.env.cr.savepoint():
                order.read([field])
            with self.subTest(field=field), self.assertRaises(AccessError), self.env.cr.savepoint():
                self._new_order(**{field: value})
            with self.subTest(field=field), self.assertRaises(AccessError), self.env.cr.savepoint():
                order.write({field: "invalid-input"})
            self.assertEqual(order.sudo()[field], value)

    def test_write_keeps_unchanged_protected_fields(self):
        order = self._new_order()
        order.sudo().write({
            "service_state": "received",
            "fulfillment_type": "takeaway",
        })
        order.write({
            "service_state": "received",
            "fulfillment_type": "takeaway",
            "internal_note": "Native sync note",
        })
        self.assertEqual(order.service_state, "received")
        self.assertEqual(order.fulfillment_type, "takeaway")
        self.assertEqual(order.internal_note, "Native sync note")

    def test_cashier_cannot_change_protected_service_state(self):
        order = self._new_order()
        order.sudo().write({"service_state": "received"})
        with self.assertRaises(AccessError), self.env.cr.savepoint():
            order.write({"service_state": "ready"})
        self.assertEqual(order.service_state, "received")

    def test_batch_write_is_atomic_if_protected_value_would_change(self):
        first = self._new_order()
        second = self._new_order()
        first.sudo().write({"fulfillment_type": "takeaway"})
        second.sudo().write({"fulfillment_type": "dine_in"})
        batch = first | second
        before = batch.mapped("internal_note")
        with self.assertRaises(AccessError), self.env.cr.savepoint():
            batch.write({"fulfillment_type": "takeaway", "internal_note": "Rejected batch"})
        self.assertEqual(batch.mapped("internal_note"), before)
        self.assertEqual(batch.mapped("fulfillment_type"), ["takeaway", "dine_in"])
