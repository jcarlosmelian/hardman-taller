# Lectura de los pliegos por cuatro licitadores tipo, y predicciones verificables

**Contrato:** «Servicio de vigilancia y seguridad privada en eventos en zonas verdes del municipio de Murcia». Ayuntamiento de Murcia, expte. 2026_0168 (en el PPT, expte. 2026/009/000825).
**Fecha de referencia:** 26 de noviembre de 2026, víspera de la publicación del anuncio (que sería el viernes 27-11-2026).
**Fuentes:** solo el PCAP y el PPT facilitados. No he consultado ninguna fuente externa ni datos del mercado.

> **Cómo leer este documento.** Todo lo que sigue es **predicción, no hecho**. En cada apartado separo:
> - **[Pliego]**: lo que se ve en el texto, con la cláusula exacta;
> - **[Mercado]**: lo que depende de cómo sea el mercado (número de empresas de seguridad activas en la zona, si hay contratista saliente, costes reales del convenio, costumbres del Ayuntamiento). De esto no tengo datos, así que son hipótesis.
>
> Los cálculos son míos y salen de las cifras del propio pliego. Las referencias normativas las cito de memoria y **hay que comprobarlas en el BOE consolidado** antes de usarlas en un escrito. Las marcadas «(a verificar)» son las que menos seguras tengo.

---

## 0. Ficha del contrato (datos del texto)

| Elemento | Dato | Cláusula |
|---|---|---|
| Procedimiento | Abierto simplificado reducido (art. 159.6 LCSP) | PCAP 2.3 |
| Naturaleza | Servicios; servicio especial del Anexo IV LCSP | PCAP 1.2, 2.1 |
| Lotes | No hay; se justifica en la necesidad de una «coordinación unitaria» | PCAP 1.1 |
| PBL | 59.900,00 € + IVA (72.479,00 €) | PCAP 3.1 |
| Desglose | CD 49.349,15; CI 986,98; GG 6.543,70; BI 3.020,17 | PCAP 3.1 |
| Valor estimado | 59.900,00 €, solo 100 € por debajo del umbral de 60.000 € del art. 159.6 | PCAP 3.3 |
| Precios unitarios máximos | 20,54 / 22,65 / 22,26 / 24,37 €/h (L-V diurna / L-V nocturna / S-D-F diurna / S-D-F nocturna) | PCAP 3.1 |
| Reparto estimado | 55 % diurnas y 45 % nocturnas; 60 % laborables y 40 % festivos | PCAP 3.1 |
| Importe de adjudicación | Igual al de licitación, sea cual sea la baja (no se aplica la medida 3, apdo. 5.2, del Plan de Saneamiento) | PCAP 3.1 |
| Horas previstas | Unas 2.800: Navidad ~2.300, Primavera ~400, Feria de Septiembre ~100 | PPT 2 |
| Duración | 12 meses desde el 15-11 o desde la aceptación, si es posterior; sin prórroga | PCAP 4.1 |
| Criterios (todos por fórmula) | Precio 39; horas adicionales 10; protocolo de acoso 20; curso PRL presencial 16; curso de resolución de conflictos online 15 | PCAP 8 |
| Plazo de ofertas | 10 días hábiles desde el día siguiente a la publicación | PCAP 10 |
| Preguntas | 5 días naturales desde la publicación; se contestan al menos 6 días antes del cierre | PCAP 28 |
| Recursos | Reposición potestativa o contencioso directo | PCAP 26 |

**Calendario que se deduce del texto** (si el anuncio sale el 27-11-2026):
- Las preguntas se pueden hacer hasta el **2-12-2026**.
- El plazo de ofertas acaba el **14-12-2026**, contando el 8-12 como festivo. Si el 7-12 también fuera festivo en la Región de Murcia (el 6-12 cae en domingo), acabaría el **15-12-2026**. Este segundo punto no lo puedo confirmar y es [Mercado/calendario].

---

## 1. Rasgos del pliego que afectan a los cuatro licitadores

**1.1. En la práctica, el contrato se decide solo por precio.** [Pliego]
- Los 61 puntos que no son precio son binarios, baratos de conseguir y no exigen ningún esfuerzo real que distinga a unos licitadores de otros (PCAP 8 y Anexo I):
  - el protocolo de acoso se marca SÍ/NO;
  - los dos cursos se marcan SÍ/NO;
  - las horas adicionales tienen un tope de 10 puntos, que se alcanza con 20 horas nocturnas (dos bolsas de 10 a 5 puntos cada una).
- Por eso cualquier licitador racional sacará 61/61, y la adjudicación se decidirá por los 39 puntos del precio.
- Formalmente se cumple el 51 % de criterios de calidad que el art. 145.4 LCSP exige para los servicios del Anexo IV (aquí son el 61 %). En la sustancia, ese porcentaje no mide calidad.

**1.2. La fórmula del precio funciona con dos regímenes distintos.** [Pliego, PCAP 8]
- Primero se calcula la dispersión σ de las bajas.
- **Si σ es menor que el 5 % del precio de licitación**, se aplica una fórmula proporcional inversa (MO/Oi), que reparte los puntos de forma muy plana. Ejemplos:
  - con bajas de 3, 6, 8 y 10 %, los puntos son 36,19 / 37,34 / 38,15 / 39;
  - una oferta sin baja sacaría, según la fórmula, 39 × 0,90 = 35,1 puntos frente a una baja del 10 %.
- **Si σ es igual o mayor que el 5 %**, se aplica una fórmula lineal sobre la baja, que reparte los puntos de forma muy pronunciada. Ejemplos:
  - con bajas de 2 y 14 %, los puntos son 5,57 y 39;
  - con bajas de 0,5, 8, 12 y 16 %, son 1,22 / 19,5 / 29,25 / 39.
- **Contradicciones y huecos del texto:**
  - El régimen plano dice que se darán «0 puntos a aquellas ofertas cuyo importe sea igual al importe de licitación», pero la fórmula MO/Oi les da unos 35 puntos.
  - σ se calcula sobre «el importe de la baja» y se compara con el 5 % «del precio de licitación». Es coherente si todo se expresa en euros (5 % de 59.900 = 2.995 €, que equivale a 5 puntos porcentuales de baja), pero el texto no lo dice.
  - La fórmula de σ no aparece en el texto: después de «del siguiente modo:» hay un hueco. Puede ser una imagen que no se ha extraído. Por eso no se sabe si σ es poblacional o muestral.
- **Consecuencia:** cada licitador obtiene más o menos puntos según lo que oferten los demás, y de forma discontinua. Además, con dos licitadores basta una diferencia de 10 puntos de baja para cambiar de régimen.

**1.3. El PBL no cubre las 2.800 horas del PPT a precios máximos.** [Pliego, cálculo propio]
- Con el reparto de PCAP 3.1, el precio medio ponderado es **22,18 €/h**.
- 2.800 h × 22,18 € = **62.097 €**, más que el PBL (59.900 €) y más que el umbral del art. 159.6 (60.000 €).
- Con baja cero, el PBL solo paga unas **2.701 horas**. Hace falta una baja de alrededor del **3,5 %** para llegar a las 2.800 horas previstas.

| Baja | Horas que paga el PBL |
|---|---|
| 0 % | 2.701 |
| 3,5 % | 2.799 |
| 5 % | 2.843 |
| 10 % | 3.001 |
| 15 % | 3.178 |

- Como el importe de adjudicación es siempre el del PBL (PCAP 3.1), la baja no ahorra dinero al Ayuntamiento: se traduce en más horas.

**1.4. Lo que dejan de margen los costes del propio pliego.** [Pliego, cálculo propio]
- Los costes directos equivalen a **18,27 €/h** sobre 2.701 h (17,62 €/h sobre 2.800 h).
- Gastos generales más beneficio industrial suman el **16 %** del PBL; con los costes indirectos, el **17,6 %**.
- Por tanto, una baja de más del 15-17 % solo es posible recortando costes directos, es decir, el coste laboral del convenio. Eso apunta a que habrá ofertas que se presumirán anormales y tendrán que justificarse (PCAP 12.1).

**1.5. La fecha de inicio prevista ya ha pasado.** [Pliego]
- PCAP 4.1 fija el inicio el 15-11-2026, y PCAP 3.1 prevé una anualidad 2026 «desde el 15 hasta el 30 de noviembre» (3.019,95 €).
- El pliego está firmado el 3-11-2026 (pie del Anexo II) y se publica el 27-11.
- El propio mecanismo de PCAP 4.1 («o desde la fecha de aceptación […] si ésta fuera posterior») y el reajuste de anualidades evitan que sea un defecto invalidante. Pero desplazan toda la ejecución en el tiempo (ver predicciones).

**1.6. Se exime de acreditar la solvencia y a la vez se exige.** [Pliego]
- PCAP 6.6 exime de acreditar la solvencia «durante el procedimiento de adjudicación» invocando el art. 159.6.b) (citado como «159.6. be)»).
- En cambio:
  - PCAP 7.1 y 7.2 fijan solvencia técnica y económica, con clasificación alternativa M-2-1 (PCAP 7.3);
  - PCAP 7.4 exige reunirla antes de que acabe el plazo de ofertas;
  - el Anexo II pide acreditar la solvencia económica con las cuentas depositadas.

**1.7. No cabe recurso especial.** [Pliego y norma]
- El valor estimado (59.900 €) está muy por debajo de los 100.000 € que el art. 44.1.a) LCSP exige para los servicios.
- PCAP 26 solo prevé reposición potestativa o contencioso. Esto reduce mucho la probabilidad de que se recurra.

**1.8. El presupuesto no desglosa los costes salariales.** [Pliego]
- PCAP 3.1 solo da una cifra global de «costes directos» y remite a la memoria justificativa.
- No desglosa los costes salariales por género y categoría profesional a partir del convenio de referencia, como pide el art. 100.2 LCSP.

**1.9. El PPT no aclara el perfil del personal ni el régimen de autorizaciones.** [Pliego]
- PPT 2 habla de «vigilantes de seguridad y controladores acreditados».
- PPT 3 exige al personal técnico un «Certificado Profesional de Vigilancia y Seguridad Privada, emitido por academias habilitadas por el Ministerio de Interior». La habilitación legal del vigilante es la que otorga el Ministerio del Interior, no un certificado de academia.
- PPT 3 menciona a un «Jefe de Seguridad» que no se define.
- PPT 4 deja a cargo del adjudicatario «licencias, permisos y autorizaciones». La vigilancia en espacios públicos con seguridad privada exige, según la Ley 5/2014 (art. 41, a verificar), autorización previa y coordinación con las Fuerzas y Cuerpos de Seguridad. El pliego no dice quién la tramita ni con qué antelación.

**1.10. El pliego no dice nada sobre subrogación de personal.** [Pliego / Mercado]
- No hay información sobre trabajadores a subrogar (art. 130 LCSP).
- Si existe contratista saliente y el convenio estatal de seguridad privada impone la subrogación en un servicio discontinuo de eventos como este, falta información esencial. No sé si hay contratista saliente ni cuál es el alcance exacto de la cláusula convencional en servicios discontinuos: es [Mercado].

**1.11. Plazos de subsanación muy cortos.** [Pliego]
- **24 horas** para subsanar la falta de firma de la oferta o defectos del Archivo C (PCAP 9.2 y 11.2).
- **7 días hábiles** para el requerimiento de documentación (PCAP 12.3).
- **3 días hábiles** para aceptar la adjudicación, con penalidad del 3 % si no se acepta (PCAP 13.1 y 13.2).

---

## 2. Licitador 1: pyme de la provincia, con experiencia en el objeto y poca estructura administrativa

### ¿Se presentaría?
**Probablemente sí, siempre que ya esté inscrita en el ROLECSP o en el registro autonómico.**

[Pliego] Lo que le favorece:
- Solvencia baja:
  - volumen de negocio de 59.900 € (PCAP 7.2);
  - servicios similares por 41.930 € en el mejor de los tres últimos años (PCAP 7.1.a);
  - dos personas trabajadoras (PCAP 7.1.b);
  - o la clasificación M-2-1 (PCAP 7.3).
- Un único archivo y sin memoria técnica (PCAP 9.1, 159.6). Preparar la oferta cuesta poco.
- Cercanía: los servicios son en Murcia ciudad y pedanías, con partes de trabajo según la programación (PPT 3). La capacidad de respuesta local es útil aunque no puntúe.

[Pliego] Lo que la frena:
- La inscripción en el ROLECSP es obligatoria, o al menos hay que haber presentado la solicitud antes de que acabe el plazo, con acuse de recibo (PCAP 6.6 y 7.4).
- El plazo de 10 días hábiles incluye el puente del 6 al 8 de diciembre.
- Firma electrónica y herramienta de licitación de la PLACSP (PCAP 9.2 y 10), con subsanaciones de 24 h.

[Mercado] La decisión de fondo depende de si tiene plantilla suficiente para el pico de Navidad. Unas 2.300 h concentradas en pocas semanas suponen varios vigilantes a la vez en la Plaza Circular (PPT 2). Si es la contratista saliente, casi seguro que se presenta.

### Preguntas de aclaración que haría (plazo: PCAP 28)
1. **Protocolo de acoso** (PCAP 8): si vale un protocolo elaborado y gestionado por una asesoría o un servicio de prevención ajeno, cuando la empresa no tiene «área de Recursos Humanos». También si vale el protocolo frente al acoso sexual y por razón de sexo que ya tenga, o hace falta uno específico de acoso laboral.
2. **Formador de los cursos** (PCAP 8): si se admiten titulaciones equivalentes al «graduado en Relaciones Laborales», como diplomado en RRLL, grado en RRLL y RRHH, técnico superior en PRL o profesor acreditado de seguridad privada.
3. **Horas adicionales** (PCAP 8 y Anexo I):
   - si se ofertan en horas («20») o en bolsas («2»);
   - si son gratuitas;
   - si tienen que ser L-V o S-D-F;
   - qué pasa si el Ayuntamiento no las pide en el primer semestre.
4. **Registro** (PCAP 6.6 frente a 7.4): si basta la inscripción en el Registro de Licitadores de la Región de Murcia o hace falta el ROLECSP.
5. **Solvencia** (PCAP 6.6 frente a 7.1-7.4 y Anexo II): si hay que tenerla y acreditarla o está exenta.
6. **Garantía definitiva**: el Anexo II la menciona, pero el cuerpo del PCAP no la exige.
7. **Personal**: si «Certificado Profesional […] emitido por academias» (PPT 3) equivale a la habilitación de vigilante del Ministerio del Interior. También si los «controladores» de PPT 2 pueden ser personal distinto de los vigilantes.
8. **Subrogación**: si existe personal adscrito al contrato anterior que haya que subrogar (art. 130 LCSP).

### Lo que le excluye o le da ventaja
- **Excluyente en potencia** [Pliego]:
  - no estar inscrita en el ROLECSP ni haber pedido la inscripción antes del cierre (PCAP 6.6);
  - no estar inscrita en el Registro Nacional de Empresas de Seguridad Privada o en el autonómico (PCAP 6.1). Si es una empresa de «servicios auxiliares», queda fuera.
- **Le da ventaja** [Pliego]:
  - la solvencia, al alcance de casi cualquier empresa de seguridad activa;
  - la exclusión de la solvencia técnica del apartado a) para empresas de menos de cinco años (PCAP 7.1);
  - el criterio de desempate (PCAP 8): menor porcentaje de contratos temporales y mayor porcentaje de mujeres o de personas con discapacidad. Si tiene plantilla fija o fija discontinua, gana.
- **Le perjudica** [Pliego / Mercado]:
  - el protocolo «gestionado por el área de Recursos Humanos» (PCAP 8), redactado pensando en estructuras grandes;
  - los cursos, que tendrá que contratar fuera;
  - la carga documental de ejecución:
    - declaraciones trimestrales (PCAP 14.6 y 14.7);
    - certificados negativos de delitos sexuales en 7 días (PCAP 14.3);
    - documentación de las condiciones especiales (PCAP 16);
    - el incumplimiento documental se penaliza como grave, con un 2-5 % (PCAP 19.1).

### Cómo maximizaría la puntuación
- **Horas adicionales (10 puntos):** escribir «20» (dos bolsas de 10 horas nocturnas). Más de 20 no suma puntos. Ojo con escribir «2» o «10»: riesgo de perder 5 o 10 puntos.
- **Protocolo (20 puntos):** marcar SÍ («compromiso de implantar en el primer trimestre»).
- **Curso PRL presencial (16 puntos):** marcar SÍ. Coste orientativo: 5 h × 5 vigilantes, más el formador.
- **Curso de conflictos online (15 puntos):** marcar SÍ.
- **Precio (39 puntos):** es donde se decide. Una baja moderada y sostenible, por debajo del margen de gastos generales y beneficio (16 % del PBL). Le conviene no pasar de la media en más de 10 puntos de precio, para no caer en anormalidad (PCAP 8, tres o más licitadores). [Mercado] Su ventaja de costes, si existe, está en el desplazamiento y la supervisión local, no en el salario, que fija el convenio.

---

## 3. Licitador 2: empresa grande de ámbito nacional, que se presenta a decenas de licitaciones al año

### ¿Se presentaría?
**Probablemente sí, si tiene delegación en Murcia o en la zona de Levante.** Si no, es dudoso.

[Pliego] A favor:
- Preparar la oferta cuesta casi nada: un Anexo I con cuatro SÍ/NO y un porcentaje (PCAP 9 y Anexo I).
- La solvencia y la clasificación se cumplen sobradamente.
- El protocolo y los cursos los tiene ya hechos y los puede «disponer» desde el primer día (PCAP 8).
- Con ROLECSP, el requerimiento de PCAP 12.3 es casi automático.

[Pliego] En contra:
- Importe pequeño (59.900 €), sin prórroga (PCAP 4.1).
- La Administración no está obligada a consumir el presupuesto (PCAP 3.1).
- La demanda se concentra en un pico estacional que obliga a reforzar plantilla en Navidad, el periodo de más demanda para todo el sector.

[Mercado] La decisión depende de su política comercial en contratos pequeños y de si ya presta servicios al Ayuntamiento (sinergias de supervisión y retenes).

### Preguntas de aclaración
Normalmente hace pocas preguntas y nunca las que revelen su estrategia de precio. Las probables:
1. **Fórmula del precio** (PCAP 8): la contradicción entre «0 puntos» y MO/Oi, cómo se calcula σ (poblacional o muestral, en euros o en porcentaje) y la fórmula que no aparece en el texto. Es la pregunta de más valor para quien modeliza precios.
2. **Subrogación** (art. 130 LCSP) y **contratista saliente**.
3. **Autorizaciones de seguridad privada en espacios públicos** (PPT 4): quién las tramita y en qué plazo.
4. **Intercomunicadores** (PPT 3): cuántos se ceden al responsable municipal y si son a cargo del contratista.
5. **Fecha real de inicio y reajuste de anualidades** (PCAP 4.1).

### Lo que le excluye o le da ventaja
- **Ventaja** [Pliego]:
  - los 61 puntos «gratis» desde el primer día;
  - las 24 h de subsanación y los 7 días de requerimiento no le suponen riesgo;
  - capacidad para atender picos con plantilla de otras zonas.
- **Desventaja** [Pliego]:
  - en el desempate (PCAP 8: discapacidad, temporalidad, mujeres) puede salir peor o mejor según su plantilla [Mercado];
  - las penalidades por incumplimientos documentales le pesan poco.
- **Nada le excluye.**

### Cómo maximizaría la puntuación
- **Los 61 puntos no económicos:** igual que la pyme (20 horas nocturnas, SÍ, SÍ, SÍ).
- **Precio:** usaría su modelo de costes con el convenio estatal y una baja calculada para quedar primera sin pasar el umbral de anormalidad. Puede apostar por una baja algo mayor, sabiendo que:
  - si la oferta se presume anormal, tiene 5 días hábiles y capacidad técnica para justificarla (PCAP 12.1), alegando economías de escala y supervisión compartida;
  - si σ supera el 5 %, la fórmula lineal premia mucho a la baja mayor.
- [Mercado] Su margen real para bajar depende de lo que de verdad le cuesten la estructura y el absentismo, que no conozco.

---

## 4. Licitador 3: el que busca la puntuación máxima con el mínimo compromiso real

### ¿Se presentaría?
**Sí.** El pliego está hecho a su medida.

[Pliego] Las razones:
- Los 61 puntos se consiguen con compromisos binarios de muy bajo coste y verificación débil.
- Las acreditaciones llegan tarde: el protocolo, los cursos y los certificados se entregan «anexos a la factura del primer trimestre o la inmediata posterior» (PCAP 8). En la práctica, hasta 4-6 meses después del inicio.
- El importe de adjudicación es siempre el PBL (PCAP 3.1). La baja reduce el margen por hora, pero no el techo de facturación si el Ayuntamiento pide horas suficientes.

### Preguntas de aclaración
Tiende a **no preguntar**: la ambigüedad le favorece y sus preguntas educarían a la competencia. Como mucho preguntaría, de forma anónima en la práctica:
1. Si las 20 horas adicionales **se pierden** si el Ayuntamiento no las pide en el primer semestre (PCAP 8). Si la respuesta es sí, mejor para él.
2. Si el curso online (PCAP 8) puede ser **asíncrono o grabado**.
3. Si la **formación permanente obligatoria** de los vigilantes, que exige la normativa sectorial citada en PPT 4 (Orden INT/318/2011), puede servir también para el curso de resolución de conflictos.

### Lo que le excluye o le da ventaja
- **Ventaja** [Pliego]:
  - el protocolo admite «disponer o compromiso», sin requisitos de contenido, sin difusión y sin verificar su aplicación (PCAP 8): basta un PDF firmado;
  - los cursos tienen mínimos bajos y verificables solo por certificado: 5 h y 5 trabajadores;
  - las horas adicionales se limitan al primer semestre.
- **Límite** [Pliego]:
  - incumplir lo ofertado y valorado es obligación contractual esencial (PCAP 18.a) e infracción muy grave, con penalidad del 5-10 % del importe de adjudicación (2.995-5.990 €) o resolución (PCAP 19.1 y 19.2);
  - no presentar la documentación social con las facturas es grave, con un 2-5 % (PCAP 19.1);
  - como la penalidad cuesta más que cumplir lo mínimo (estimo unos cientos de euros por curso), su estrategia racional es **cumplir lo justo, no incumplir**.

### Cómo maximizaría la puntuación con el mínimo compromiso
- **Horas adicionales (10 puntos):** exactamente 20 horas nocturnas. Intentaría colocarlas en L-V nocturno, la franja más barata de las nocturnas, y dentro de servicios ya programados, para no movilizar a nadie extra. Si el Ayuntamiento no las pide en el primer semestre, alegaría que han caducado.
- **Protocolo (20 puntos):** marcar SÍ con un protocolo genérico de plantilla, firmado y fechado dentro del primer trimestre, y entregado con la factura del trimestre siguiente.
- **Curso PRL presencial (16 puntos):**
  - una sola sesión de 5 h, a exactamente 5 trabajadores adscritos, con un graduado en RRLL contratado por horas;
  - aprovechar la formación en PRL que ya obliga el art. 19 LPRL para que no suponga coste adicional;
  - escoger para la sesión a trabajadores que ya estén «adscritos» en la relación nominal (PCAP 14.3), que la empresa puede modificar (PCAP 14.3).
- **Curso online (15 puntos):** el mismo formador, 5 h de contenido grabado y certificado. Si se puede, integrado en la formación permanente obligatoria.
- **Precio (39 puntos):** aquí no puede escatimar, porque todos tendrán 61 puntos. Buscaría la baja más alta que no se presuma anormal y apostaría a que σ quede por debajo del 5 %. En el régimen plano, unos pocos puntos de baja de menos le cuestan solo 1-2 puntos.
- **Riesgo para él:** si σ supera el 5 %, una baja conservadora se hunde (por ejemplo, 5,57 puntos frente a 39 con bajas de 2 y 14 %).

---

## 5. Licitador 4: competidor que estudia si le conviene recurrir los pliegos

### ¿Recurriría? ¿Se presentaría?
**[Pliego] Recurrir le sale caro y le da poco.**
- No cabe recurso especial (art. 44.1.a LCSP, VE < 100.000 €).
- La vía es la reposición potestativa ante el mismo órgano, sin suspensión automática, o el contencioso (PCAP 26).
- El plazo de ofertas acaba unos 17 días después de la publicación, y un recurso no lo paraliza.
- Si presenta oferta, se entiende que acepta los pliegos sin reservas (PCAP 10; art. 139.1 LCSP). Después solo podría alegar vicios de nulidad de pleno derecho.

**Predicción:** prefiere preguntar en el plazo de PCAP 28 y presentar oferta. Solo recurriría si se queda fuera por un requisito concreto o si quiere forzar una nueva licitación por razones comerciales [Mercado].

### Cláusulas que podría impugnar y con qué argumento (de más a menos fuerza, según mi estimación)

| # | Cláusula | Argumento | Fuerza estimada |
|---|---|---|---|
| 1 | **PCAP 3.1** (PBL sin desglose salarial) | El art. 100.2 LCSP exige que, cuando el coste salarial forma parte del precio, el PBL desglose los costes salariales estimados por género y categoría profesional a partir del convenio de referencia. El PCAP da una cifra global y remite a una memoria que no forma parte del pliego. | Media-alta. La doctrina de los tribunales contractuales no es uniforme sobre si basta la memoria publicada; hay que verificarla. |
| 2 | **PCAP 3.1, 3.3 y 2.3, frente a PPT 2** (valor estimado y procedimiento) | A precios unitarios máximos y con el reparto horario del propio PCAP, las 2.800 h del PPT valen 62.097 €, más que el umbral de 60.000 € del art. 159.6. El VE de 59.900 € (100 € por debajo del umbral) no cubre la necesidad descrita, y PCAP 3.1 afirma que las horas se han calculado según las necesidades. Se alegaría que el VE está infravalorado para encajar en el simplificado reducido, con exención de solvencia, plazo de 10 días y sin garantía. Base: arts. 100, 101 (prohibición de elegir el método de cálculo para eludir normas de adjudicación, art. 101.4, a verificar) y 159.6 LCSP. Argumento complementario y discutible: el exceso del 10 % de unidades del art. 309 eleva el gasto posible a 65.890 €. | Media. La defensa del Ayuntamiento será que las horas son «aproximadas» y el PBL «de máximos». |
| 3 | **PCAP 8, criterio de precio** | Fórmula contradictoria: la regla de «0 puntos» choca con MO/Oi, y la fórmula de σ no está en el texto, o no se lee. Además, el régimen dual hace que la puntuación de cada oferta dependa de forma discontinua de las demás, lo que daña la transparencia y la previsibilidad de los criterios (arts. 1, 132, 145 y 146 LCSP). | Media. |
| 4 | **PCAP 6.6 frente a 7.1-7.4 y Anexo II** (solvencia) | El art. 159.6.b) obliga a eximir de la acreditación de la solvencia. El PCAP dice que exime, pero exige reunirla antes del cierre (7.4) y acreditar la económica con cuentas depositadas (Anexo II). Lo alegaría quien no llegue al volumen de 59.900 € o a los 41.930 € de servicios similares (por ejemplo, una empresa joven de más de 5 años con poca facturación). | Media. Depende de la interpretación de «eximir de la acreditación». |
| 5 | **PCAP 8, protocolo de acoso (20 puntos)** | (a) Valora algo que la ley ya exige, al menos en el acoso sexual y por razón de sexo (art. 48 LO 3/2007; a verificar su extensión al acoso laboral, que se suele vincular a la evaluación de riesgos psicosociales de la LPRL). (b) Es una política general de la empresa («gestionado por el área de Recursos Humanos»), no una característica de la prestación, y por eso le falta vinculación con el objeto (art. 145.5.a y 145.6 LCSP). (c) No distingue entre licitadores y pesa 20 puntos. | Media-baja. Los criterios sociales suelen admitirse si se refieren al personal adscrito. |
| 6 | **PCAP 8, cursos (16 + 15 puntos)** | Exigir al formador el título de «graduado en Relaciones Laborales» no guarda relación con el contenido: la PRL la imparten habitualmente técnicos de prevención, y la resolución de conflictos en seguridad privada, profesorado acreditado del sector. Es desproporcionado y excluye titulaciones equivalentes. Además, el curso de PRL se solapa con la obligación legal del art. 19 LPRL, y el de conflictos con la formación permanente sectorial. | Baja-media. |
| 7 | **Silencio sobre subrogación** (art. 130 LCSP) | Si el convenio aplicable impone la subrogación y hay plantilla adscrita, el pliego debía informar de las condiciones de los trabajadores. Lo alegaría un recién llegado frente a un contratista saliente. | Depende del [Mercado]: de si hay contratista saliente y personal subrogable en un servicio discontinuo. |
| 8 | **PCAP 4.1 y 3.1** (fecha de inicio pasada y anualidad 2026) | Fecha de inicio imposible y anualidades incoherentes con la tramitación. | Baja. Lo salvan la cláusula «o desde la aceptación» y el reajuste previsto. Sirve más como pregunta que como motivo. |
| 9 | **PCAP 1.1** (no división en lotes) | Restricción de la competencia. | Baja. La justificación de coordinación unitaria es razonable para un contrato de 59.900 €. |

**Mejor estrategia para este licitador [predicción]:**
- Preguntar por los puntos 3, 4 y 7 en el plazo de PCAP 28, para dejar constancia sin coste.
- Presentar oferta.
- Reservar la impugnación para la adjudicación, si pierde por un desempate, por una exclusión por anormalidad o por la aplicación de la fórmula.

---

## 6. Predicciones verificables

Grados de confianza: **alta** (≥ 75 %), **media** (45-75 %), **baja** (< 45 %). Cuando una predicción depende sobre todo del mercado, lo indico.

| # | Predicción | Confianza | Por qué |
|---|---|---|---|
| P1 | **Número de ofertas: entre 3 y 6, con 4 como valor central.** Al menos una empresa con sede o delegación en la Región de Murcia y al menos una de ámbito nacional o suprarregional. Ninguna UTE. | Media-baja (depende del mercado) | [Pliego] Ofertar cuesta poco, la solvencia es baja y todos los criterios son automáticos. Frenan el importe pequeño, el ROLECSP obligatorio, el plazo corto con puente y la habilitación de seguridad privada, que limita el universo a empresas inscritas. [Mercado] No conozco cuántas empresas de seguridad operan en la zona. |
| P2 | **Contrato no desierto.** | Alta | Hay al menos una empresa interesada casi con seguridad en un servicio recurrente y con requisitos bajos. |
| P3 | **Puntuación no económica: todas o todas menos una de las ofertas admitidas sacan 61/61.** Si alguna pierde puntos, será en «horas adicionales» por error de forma (escribir bolsas en vez de horas, o menos de 20). | Alta | [Pliego] Los criterios son binarios y baratos (PCAP 8 y Anexo I). El único campo numérico es ambiguo. |
| P4 | **El adjudicatario será la oferta con mayor baja de entre las no excluidas.** | Alta (condicionada a P3) | Con 61 puntos para todos, el orden lo decide el precio. |
| P5 | **Bajas: media entre el 5 y el 10 %, baja máxima entre el 9 y el 15 %.** Ninguna oferta sin baja, o como mucho una simbólica (≤ 1 %). | Media-baja | [Pliego] El margen de gastos generales y beneficio es del 16 % del PBL; los costes directos son unos 18,3 €/h, y por debajo se toca el convenio. La regla de «0 puntos» castiga la baja cero. [Mercado] No conozco las bajas históricas del sector en Murcia. |
| P6 | **Se aplicará el régimen plano (σ < 5 puntos porcentuales), con una diferencia de puntos de precio entre primera y última oferta inferior a 5 puntos.** | Media | Si las bajas se agrupan en el rango de P5, σ sale por debajo de 5 (por ejemplo, con 3/6/8/10 % σ ≈ 2,6). Bastaría una oferta muy agresiva para pasar al régimen lineal. |
| P7 | **Ofertas anormalmente bajas: probabilidad de que al menos una se presuma anormal de alrededor del 30 %. Si ocurre, más probable que se justifique y se acepte a que se excluya.** | Baja-media | [Pliego] Con tres o más ofertas, el umbral es un precio más de un 10 % por debajo de la media (PCAP 8). Con una media del 8 %, haría falta una baja superior al 17 %, por encima del margen de GG y BI. La segunda vía (5 % y 20 % más de puntos en el resto) casi no se activará si todos tienen 61. |
| P8 | **Preguntas de aclaración publicadas: probabilidad de al menos una de alrededor del 50 %.** Si las hay, los temas más probables por orden: (1) horas adicionales (forma de expresarlas, gratuidad, caducidad); (2) subrogación o contratista saliente; (3) solvencia y registro (ROLECSP o autonómico, exención del 159.6); (4) fórmula del precio; (5) titulación del formador. | Media-baja | [Pliego] El plazo es corto (hasta el 2-12-2026) y la mayoría de criterios son claros. Pero hay ambigüedades reales en PCAP 6.6/7.4 y 8. [Mercado] Muchos contratos municipales pequeños no reciben ninguna pregunta. |
| P9 | **El Ayuntamiento no publicará una corrección de errores del PCAP antes del cierre del plazo.** Si hay respuestas a preguntas, serán interpretativas. | Media | La cláusula 4.1 ya resuelve la fecha de inicio. Corregir la fórmula obligaría a ampliar el plazo. |
| P10 | **Nadie recurrirá los pliegos.** | Alta (~90 %) | No cabe recurso especial (VE < 100.000 €); la reposición no suspende; el plazo es breve; presentar oferta supone aceptar los pliegos (PCAP 10). |
| P11 | **Nadie recurrirá la adjudicación.** Si alguien lo hace, será por reposición y por anormalidad, desempate o aplicación de la fórmula. | Media-alta (~85 %) | El mismo coste-beneficio que en P10, con un importe pequeño. |
| P12 | **El contrato no empezará el 15-11-2026.** | Prácticamente segura (es un hecho del calendario) | Se publica el 27-11-2026 y las ofertas cierran el 14 o 15-12-2026. |
| P13 | **Fecha real de inicio (aceptación de la adjudicación): con más probabilidad entre el 11-01 y el 12-02-2027. Probabilidad de que empiece antes del 31-12-2026: ≤ 20 %.** | Media | [Pliego] Sumando apertura, posible audiencia por anormalidad (5 días hábiles), requerimiento (7 días hábiles), subsanación (3 días hábiles), adjudicación por la Junta de Gobierno Local y aceptación (3 días hábiles), con Navidad y Reyes de por medio. Solo sería antes de fin de año si el primer clasificado entrega la documentación el mismo día y la Junta adjudica antes del 24-12. |
| P14 | **Qué pasa con las horas si no empieza a tiempo:** (a) este contrato no cubrirá la Navidad 2026 (unas 2.300 h, el 82 % de las previstas), o solo un tramo final si empieza a finales de diciembre; (b) la ventana de 12 meses se desplaza y cubrirá Primavera 2027, Feria 2027 y Navidad 2027, terminando hacia enero-febrero de 2028; (c) habrá reajuste de anualidades (PCAP 4.1): la anualidad 2026 (3.019,95 €) quedará a cero y hará falta crédito en 2028, porque la mensualidad de diciembre de 2027 se imputa a 2028 (PCAP 3.1). | (a) Alta si P13 se cumple; (b) Alta; (c) Alta en el reajuste, media-alta en el crédito 2028 | [Pliego] PCAP 4.1 («o desde la fecha de aceptación […]», «reajuste de anualidades») y la regla de imputación de diciembre de PCAP 3.1. |
| P15 | **La vigilancia de la Navidad 2026 se cubrirá con un instrumento distinto de este contrato.** Lo más probable: el prestador anterior sigue prestando el servicio de hecho y se paga después por reconocimiento extrajudicial de crédito o figura análoga. Alternativas: contratos menores o personal municipal. | Baja (depende del mercado y de la gestión municipal) | [Pliego] La anualidad «desde el 15 de noviembre» sugiere que había un contrato anterior que acabó el 14-11-2026, pero es una inferencia. No es posible la prórroga del art. 29.4 LCSP, porque el anuncio no se publicó con 3 meses de antelación. Un contrato menor (< 15.000 € en servicios) no basta para unas 2.300 h (≈ 51.000 €). |
| P16 | **El presupuesto cubrirá las 2.800 h previstas si la baja adjudicada es ≥ 3,5 %. Con la baja esperada (P5) cubrirá unas 2.850-3.000 h, más las 20 h adicionales.** | Alta (aritmética, condicionada a P5) | PCAP 3.1: importe de adjudicación igual al PBL y precio medio ponderado de 22,18 €/h. |
| P17 | **No habrá modificación del contrato. Probabilidad de que se use el exceso del 10 % de unidades (art. 309 LCSP; PCAP 15): alrededor del 20 %.** | Media | Con baja, el PBL tiene holgura de horas (P16). Solo un crecimiento de los eventos de Navidad 2027 lo agotaría. |
| P18 | **El protocolo de acoso y los certificados de los cursos se entregarán con la factura del segundo trimestre, no con la del primero. Los cursos durarán exactamente 5 h y tendrán 5 asistentes.** | Media | [Pliego] PCAP 8 permite «la inmediata posterior» y fija mínimos que se convertirán en máximos. |
| P19 | **No se impondrán penalidades durante la ejecución.** | Media-alta | [Pliego] Se requiere previamente al contratista con plazo de 2 días (PCAP 14.6) y la documentación es fácil de completar a tiempo. [Mercado] Depende de la práctica del responsable del contrato. |
| P20 | **Las 20 horas nocturnas adicionales se aplicarán, si se aplican, a las Fiestas de Primavera 2027.** | Media (condicionada a P13) | [Pliego] Tienen que ser efectivas en el primer semestre (PCAP 8). Si el inicio es en enero o febrero de 2027, el único evento en ese semestre es Primavera (PPT 2). |
| P21 | **No se exigirá garantía definitiva.** | Media-alta | El cuerpo del PCAP no la exige y el art. 159.6 la excluye en el simplificado reducido (a verificar el apartado concreto). La mención del Anexo II es de modelo genérico. |
| P22 | **No habrá empate que obligue a aplicar los criterios sociales de desempate (PCAP 8).** | Alta | El empate solo se da si coinciden exactamente las bajas. Es posible con bajas redondas (por ejemplo, 10,00 %), pero improbable. |
| P23 | **El importe de adjudicación publicado será 59.900 € + IVA (72.479 €), sea cual sea la baja, y lo que se publique como precio ofertado será el porcentaje de baja sobre los precios unitarios.** | Alta | PCAP 3.1 y Anexo I. |

---

## 7. Límites de este análisis
- **Solo he leído el PCAP y el PPT.** No he visto la memoria justificativa, a la que remite PCAP 3.1, ni el anuncio, ni el perfil del contratante.
- **Puede faltar la fórmula de σ.** El texto extraído no la contiene (PCAP 8). Puede ser un problema de extracción y no del pliego original. Antes de usar el argumento 3 de la sección 5, hay que mirar el PDF.
- **No conozco el mercado:** número de empresas de seguridad activas en Murcia, si hay contratista saliente, bajas históricas, coste real por hora del convenio vigente. Las predicciones P1, P5, P8 y P15 dependen sobre todo de esto.
- **No he podido comprobar las citas normativas.** Las de la LCSP (arts. 29.4, 44.1.a, 100.2, 101, 130, 139.1, 145, 146, 149, 159.4 y 159.6, 309), la LO 3/2007 (art. 48), la LPRL (art. 19) y la Ley 5/2014 (art. 41) están citadas de memoria y hay que verificarlas en la fuente antes de usarlas fuera de este análisis.
