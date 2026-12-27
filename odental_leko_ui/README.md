# O Dental · primera entrega de interfaz compatible con LEKO

Este módulo añade **Resumen** al menú O Dental de Odoo 18. La agenda y los
expedientes continúan en sus modelos clínicos; el panel lee solo citas de la
organización de la empresa activa a la que pertenece explícitamente el usuario.
La apariencia toma el lenguaje visual de LEKO (azul #0063a7, morado #804386,
tarjetas claras y navegación lateral), sin sustituir el menú ni los permisos de
Odoo. Se instala por separado de los demás módulos.

## Alcance

- Citas del día, confirmadas, por confirmar y bloques privados.
- Lista de hasta 50 turnos, con nombre de paciente, profesional y servicio
  solo para citas clínicas. Un bloqueo privado aparece como «No disponible».
- Selector de organizaciones autorizadas, accesos a Agenda y Pacientes,
  apertura de cita y creación de cita con organización preseleccionada.
- Mensajes informativos sobre el plan comercial, VINKA y el futuro espacio de
  anuncios de Mediteksa. No cobran, canjean ni publican campañas.

El panel usa permisos y reglas de registro existentes, además de comprobar
pertenencia explícita a la organización y compañía actual. No usa `sudo()`
para leer citas, ni modifica fichas, tarifas, tokens o registros.

## Validación pendiente

La sintaxis y estructura de este incremento se revisan localmente. La
instalación, los tests Odoo y la comprobación visual en móvil y escritorio
requieren un build Odoo.sh aislado con los módulos clínicos; no se atribuyen
como pruebas completadas. No desplegar en producción a partir del prototipo.

Ver [SUBSCRIPTION_VINKA_ADS.md](SUBSCRIPTION_VINKA_ADS.md) para el contrato
comercial pendiente y la revisión crítica del diseño.
