/** @odoo-module **/

import { Component, onWillStart, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class ODentalLekoDashboard extends Component {
    static template = "odental_leko_ui.Dashboard";

    setup() {
        this.orm = useService("orm");
        this.action = useService("action");
        this.state = useState({ loading: true, error: "", data: null });
        this.requestId = 0;
        onWillStart(() => this.reload());
    }

    async reload(organizationId = null) {
        const requestId = ++this.requestId;
        this.state.loading = true;
        this.state.error = "";
        try {
            const args = organizationId === null ? [] : [organizationId];
            const data = await this.orm.call("odental.leko.dashboard", "get_dashboard", args);
            if (requestId === this.requestId) {
                this.state.data = data;
            }
        } catch {
            if (requestId === this.requestId) {
                this.state.data = null;
                this.state.error = "No se pudo cargar el resumen clínico. Revisa tus permisos o inténtalo de nuevo.";
            }
        } finally {
            if (requestId === this.requestId) {
                this.state.loading = false;
            }
        }
    }

    selectOrganization(event) {
        this.reload(Number(event.target.value));
    }

    openAgenda() {
        this.action.doAction("odental_core.action_odental_appointment");
    }

    openPatients() {
        this.action.doAction("odental_core.action_odental_patient");
    }

    openAppointment(appointment) {
        this.action.doAction({
            type: "ir.actions.act_window",
            name: "Cita",
            res_model: "odental.appointment",
            res_id: appointment.id,
            views: [[false, "form"]],
            target: "current",
        });
    }

    newAppointment() {
        const organizationId = this.state.data?.organization_id;
        if (!organizationId) {
            return;
        }
        this.action.doAction({
            type: "ir.actions.act_window",
            name: "Nueva cita",
            res_model: "odental.appointment",
            views: [[false, "form"]],
            target: "current",
            context: { default_organization_id: organizationId },
        });
    }
}

registry.category("actions").add("odental_leko_ui.dashboard", ODentalLekoDashboard);
