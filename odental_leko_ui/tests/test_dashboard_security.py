from odoo.exceptions import AccessError
from odoo.tests.common import TransactionCase


class TestODentalLekoDashboardSecurity(TransactionCase):
    def setUp(self):
        super().setUp()
        group = self.env.ref("odental_core.group_odental_user")
        company = self.env.company
        self.assistant = self.env["res.users"].create({
            "name": "Asistente de prueba",
            "login": "odental_leko_assistant@example.test",
            "company_id": company.id,
            "company_ids": [(6, 0, [company.id])],
            "groups_id": [(6, 0, [self.env.ref("base.group_user").id, group.id])],
        })
        self.allowed = self.env["odental.organization"].create({
            "name": "Clínica autorizada",
            "code": "OD-LEKO-A",
            "company_id": company.id,
            "owner_user_id": self.env.user.id,
            "user_ids": [(4, self.assistant.id)],
        })
        self.other = self.env["odental.organization"].create({
            "name": "Otra clínica",
            "code": "OD-LEKO-B",
            "company_id": company.id,
            "owner_user_id": self.env.user.id,
        })

    def test_assistant_sees_only_her_clinic(self):
        dashboard = self.env["odental.leko.dashboard"].with_user(self.assistant)
        result = dashboard.get_dashboard()
        self.assertEqual(result["organization_id"], self.allowed.id)
        self.assertEqual(
            [choice["id"] for choice in result["organizations"]],
            [self.allowed.id],
        )
        with self.assertRaises(AccessError):
            dashboard.get_dashboard(self.other.id)

    def test_organization_id_cannot_be_guessed_or_coerced(self):
        dashboard = self.env["odental.leko.dashboard"].with_user(self.assistant)
        for value in (self.other.id, 0, True, str(self.other.id)):
            with self.subTest(value=value), self.assertRaises(AccessError):
                dashboard.get_dashboard(value)
