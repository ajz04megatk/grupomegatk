# O Dental, VINKA y anuncios · evaluación de producto

## Decisión de precio

O Dental tendrá una suscripción objetivo de **US$5 al mes**, según la
instrucción de Luis. Es una propuesta separada del precio de LEKO Lite de US$5
por terminal después de su período inicial gratuito. No sumar ni sustituir
ambos conceptos sin una oferta y factura explícitas. Definir si el alcance es
por organización, sede o profesional antes de ponerlo en vigencia.

## Canje VINKA

La versión local VINKA 0.31 permite canjes de beneficios del mismo comercio,
con revisión y confirmación idempotente. **No ofrece un contrato de canje entre
negocios para pagar una suscripción de O Dental.** Tampoco se ha definido
cuántos puntos equivalen a US$5 ni quién financia esa recompensa.

Ruta inicial más sencilla: Mediteksa podría financiar un beneficio VINKA
«Un mes de O Dental» dentro de su propio programa. La clínica sería la cuenta
afiliada y un representante autorizado confirmaría el canje. Esto usaría
puntos ganados en ese programa, sin convertir puntos de otros comercios.
El canje de puntos acumulados en varios programas requiere una política
separada de conversión y compensación. Aun en la ruta inicial falta un
adaptador confiable que convierta el comprobante confirmado de VINKA en
vigencia de O Dental; el comprobante actual indica «Entrega pendiente».

Contrato objetivo entre servicios, no implementado:

1. El administrador de la clínica elige pagar el período o solicitar canje.
   O Dental crea un período identificable: organización, plan, mes, moneda,
   precio, versión de tarifa y clave idempotente estable.
2. VINKA identifica al titular con permiso, programa y comercio emisor. Antes
   de descontar, muestra costo en puntos, saldo, vigencia y quién financia el
   beneficio; el cliente confirma en una revisión corta.
3. La confirmación de VINKA devuelve una referencia firmada/consultable de un
   único canje. O Dental concede exactamente un período al recibir y validar
   ese resultado. Respuesta incierta: consultar la misma clave, nunca crear
   otra operación automáticamente.
4. Si el canje se confirma y la concesión falla, conservar el evento pendiente
   y conciliar; no descontar otra vez. Si se revoca o disputa, registrar un
   ajuste trazable sin borrar períodos anteriores ni terminar de inmediato una
   atención clínica en curso.
5. El titular puede ver historial de períodos, origen (pago/canje/promoción),
   referencia y saldo de vigencia. VINKA no recibe diagnósticos, imágenes,
   nombres de pacientes ni datos de agenda.

Antes de activar: equivalencia, financiación, vencimiento y recuperación de
puntos; alcance del plan; impuestos/facturación aplicables; proveedor de cobro;
identidad, autorización y conciliación del canje; período de gracia y soporte.
El costo de puntos debe limitarse por política comercial y no inferirse de la
cotización LEKO Lite ni de una tasa de acumulación de prueba.

## Anuncios Mediteksa

Crear después un catálogo de campañas con: empresa anunciante, marca, título,
imagen aprobada, URL de destino, fechas, ubicaciones, idioma, prioridad,
frecuencia máxima y estado de aprobación. Se mostrarán en un panel separado
del expediente y del odontograma; nunca en una impresión clínica ni bloqueando
la atención. La segmentación inicial puede usar solo rol, idioma y país/sede
autorizados; no usar motivo de consulta, diagnóstico, tratamientos, imágenes,
edad o datos de pacientes. Registrar impresiones agregadas sin identificar
pacientes; enlaces externos claramente identificados.

El primer incremento deja un espacio informativo sin campañas activas.

## LEKO y Odoo

Odoo sigue siendo origen de citas y expediente. LEKO Lite dev.9 es un borrador
local con datos ficticios, sin API productiva compartida. La interoperabilidad
futura debe versionar identidad de organización, permisos, eventos y comandos,
probar aislamiento por empresa y separar operaciones comerciales de historia
clínica. No transferir datos clínicos al ERP general por mostrar el mismo
estilo visual.

## Revisión crítica pendiente

- Cambiar de empresa con el panel abierto: comprobar que Odoo recarga el
  contexto y no deja cifras de la empresa anterior en pantalla.
- Probar con usuario clínico sin organización, varios profesionales, dos
  clínicas y permisos de asistente; rechazar ID de organización ajena.
- Revisar el día local y transición horaria, citas que cruzan medianoche,
  estados no asistió/cancelada y límite de 50 filas.
- Probar pantalla pequeña, teclado, etiquetas y colores de conflicto.
- Para VINKA: repetir respuesta, respuesta perdida, confirmación concurrente,
  reverso, saldo insuficiente y desacuerdo entre canje y concesión.
- Para anuncios: aprobación editorial, enlaces, contenido, caducidad,
  aislamiento de campañas y ausencia de datos sensibles en métricas.
