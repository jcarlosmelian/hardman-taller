# Cartera reducida para el taller — contratos menores de 2024 del Ayuntamiento de Zaragoza

**Datos sintéticos: esta cartera tiene 60 filas; 55 son reales y cinco son inventadas para el ejercicio (empresas, NIF, expedientes e importes). La clave está en la guía del formador.**

Fuente: datos abiertos de contratación pública del Ayuntamiento de Zaragoza (API de la sede electrónica), descargados en diciembre de 2026. Solo el Ayuntamiento (sin sociedades ni patronatos). Una fila por adjudicación: si un expediente tiene lotes adjudicados a empresas distintas, hay una fila por lote. Se incluyen también los expedientes de 2024 que quedaron desiertos, desistidos o sin adjudicar (sin adjudicatario).

Los datos se dan tal como se publican, con sus errores. Las personas físicas adjudicatarias o licitadoras se han sustituido por un seudónimo («Persona física 07», «PF-07»), el mismo para la misma persona en toda la relación.

Campos:
- id_registro: identificador del registro en los datos abiertos.
- expediente: número de expediente (número de tramitación + año).
- lote: lote, si lo hay.
- procedimiento: Menor, Abierto, Abierto Simplificado, Basado en Acuerdo Marco, Emergencia, Negociado sin publicidad, Otros.
- tipo: Obras, Servicios, Suministros u Otros.
- estado: estado del expediente en la publicación.
- objeto: título del contrato.
- servicio_gestor y organo_contratacion.
- aplicacion_presupuestaria: solo en los contratos menores (tomada de la relación interna de contratos menores).
- fecha_adjudicacion, fecha_formalizacion (AAAA-MM-DD).
- duracion_dias: duración publicada, en días.
- presupuesto_licitacion_sin_iva; importe_adjudicacion_sin_iva; importe_adjudicacion_con_iva (euros).
- adjudicatario, nif_adjudicatario.
- n_licitadores: número de licitadores publicado.
- otras_ofertas_sin_iva: ofertas no ganadoras publicadas (NIF: importe sin IVA).
- cpv; modificado (marca publicada de contrato modificado).
