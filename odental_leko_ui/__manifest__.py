{
    "name": "O Dental · interfaz LEKO",
    "summary": "Panel clínico con el lenguaje visual de LEKO y datos de O Dental",
    "version": "18.0.1.0.0",
    "category": "Services/Healthcare",
    "author": "MEGATK / MEDITEKSA",
    "license": "LGPL-3",
    "depends": ["odental_core", "web"],
    "data": ["views/dashboard_views.xml"],
    "assets": {
        "web.assets_backend": [
            "odental_leko_ui/static/src/dashboard.js",
            "odental_leko_ui/static/src/dashboard.xml",
            "odental_leko_ui/static/src/dashboard.scss",
        ],
    },
    "installable": True,
    "application": False,
}
