from datetime import datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from odoo import api, fields, models
from odoo.exceptions import AccessError


class ODentalLekoDashboard(models.AbstractModel):
    _name = "odental.leko.dashboard"
    _description = "Resumen clínico O Dental"

    @api.model
    def get_dashboard(self, organization_id=None):
        """Read-only, scoped to the active company AND explicit clinic membership.

        Record rules remain in force. In particular, this method never sudo()s
        appointments or returns a different clinic's patient information.
        """
        if not self.env.user.has_group("odental_core.group_odental_user"):
            raise AccessError("No tienes acceso al espacio clínico de O Dental.")

        user = self.env.user
        company = self.env.company
        organizations = self.env["odental.organization"].search([
            "&", "&",
            ("company_id", "=", company.id),
            ("active", "=", True),
            "|",
            ("owner_user_id", "=", user.id),
            ("user_ids", "in", [user.id]),
        ], order="name, id")
        allowed_ids = set(organizations.ids)
        if organization_id is not None:
            if type(organization_id) is not int or organization_id not in allowed_ids:
                raise AccessError("La organización clínica no está disponible.")
            selected = organizations.filtered(lambda org: org.id == organization_id)
        else:
            selected = organizations[:1]

        choices = [{"id": org.id, "name": org.name} for org in organizations]
        empty = {
            "organizations": choices,
            "organization_id": selected.id if selected else False,
            "company_name": company.name,
            "date": fields.Date.context_today(self).isoformat(),
            "metrics": {"appointments": 0, "confirmed": 0, "pending": 0, "busy": 0},
            "appointments": [],
            "has_more": False,
        }
        if not selected:
            return empty

        try:
            tz = ZoneInfo(self.env.context.get("tz") or user.tz or "UTC")
        except ZoneInfoNotFoundError:
            tz = ZoneInfo("UTC")
        today = fields.Date.context_today(self)
        start_local = datetime.combine(today, time.min, tzinfo=tz)
        end_local = datetime.combine(today + timedelta(days=1), time.min, tzinfo=tz)
        start_utc = start_local.astimezone(timezone.utc).replace(tzinfo=None)
        end_utc = end_local.astimezone(timezone.utc).replace(tzinfo=None)

        appointment_model = self.env["odental.appointment"]
        domain = [
            ("organization_id", "=", selected.id),
            ("company_id", "=", company.id),
            ("active", "=", True),
            ("start_datetime", ">=", fields.Datetime.to_string(start_utc)),
            ("start_datetime", "<", fields.Datetime.to_string(end_utc)),
            ("state", "in", ["scheduled", "confirmed", "in_progress", "done", "no_show"]),
        ]
        clinical = domain + [("entry_type", "=", "clinical")]
        busy = domain + [("entry_type", "=", "busy")]
        empty["metrics"] = {
            "appointments": appointment_model.search_count(clinical),
            "confirmed": appointment_model.search_count(
                clinical + [("state", "=", "confirmed")]
            ),
            "pending": appointment_model.search_count(
                clinical + [("state", "=", "scheduled")]
            ),
            "busy": appointment_model.search_count(busy),
        }
        empty["has_more"] = (
            empty["metrics"]["appointments"] + empty["metrics"]["busy"] > 50
        )
        records = appointment_model.search(
            domain, order="start_datetime asc, id asc", limit=50
        )
        labels = {
            "scheduled": "Programada",
            "confirmed": "Confirmada",
            "in_progress": "En atención",
            "done": "Finalizada",
            "no_show": "No asistió",
        }
        empty["appointments"] = [{
            "id": record.id,
            "time": fields.Datetime.context_timestamp(
                self, record.start_datetime
            ).strftime("%H:%M"),
            "patient": (
                record.patient_id.name if record.entry_type == "clinical"
                else "No disponible"
            ),
            "professional": record.professional_id.name,
            "service": (
                record.service_id.name if record.entry_type == "clinical"
                else ""
            ),
            "state": labels.get(record.state, record.state),
            "kind": record.entry_type,
            "conflict": bool(record.external_conflict),
        } for record in records]
        return empty
