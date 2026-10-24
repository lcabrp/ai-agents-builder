# Resumen Detallado: Inmersión en Agentes de Inteligencia Artificial (Clase 3)

---

## Tabla de Contenidos
1. [Testimonios y Casos de Éxito de la Comunidad](#1-testimonios-y-casos-de-éxito-de-la-comunidad)
2. [Contexto de la Inmersión, Dinámica y Reglas de Certificación](#2-contexto-de-la-inmersión-dinámica-y-reglas-de-certificación)
3. [Caso de Estudio y Flujo de Automatización con N8N y Anthropic](#3-caso-de-estudio-y-flujo-de-automatización-con-n8n-y-anthropic)
4. [Construcción de Paneles Interactivos y Visualización con Claude (Artefactos y MCP)](#4-construcción-de-paneles-interactivos-y-visualización-con-claude-artefactos-y-mcp)
5. [Oferta de Black Friday: Máster en Inteligencia Artificial de Daxus](#5-oferta-de-black-friday-máster-en-inteligencia-artificial-de-daxus)
6. [Sesión de Preguntas y Respuestas (Q&A)](#6-sesión-de-preguntas-y-respuestas-qa)
7. [Puntos no Resueltos y Dudas Pendientes](#7-puntos-no-resueltos-y-dudas-pendientes)
8. [Acciones y Próximos Pasos](#8-acciones-y-próximos-pasos)

---

## 1. Testimonios y Casos de Éxito de la Comunidad

* **Sócrates Cabral:**
  * Ingeniero industrial de profesión.
  * Conoció la herramienta N8N a través de cursos con agentes.
  * Implementó automatizaciones para procesos manuales de forma gradual en su compañía.
* **Testimonios anónimos presentados:**
  * **Caso 1:** Obtuvo su empleo actual con un 25% de incremento salarial, bajo esquema híbrido (asistencia a oficina 3 veces por semana), recibiendo un aumento adicional del 10% un año después.
  * **Caso 2:** Ingresó al máster, aplicó el método de estructuración de prompts para eliminar alucinaciones y errores en IA, y fue ascendido a jefe de auditoría con un incremento salarial de $500 USD mensuales.
  * **Caso 3:** Triplicó sus ingresos mediante la plataforma Daxus, pasando de llenar tablas operativas a desempeñarse como analista de *Business Intelligence*.
  * **Caso 4:** Logró duplicar sus ingresos dentro de su mismo puesto laboral.
  * **Caso 5:** Contratado como director de operaciones para una compañía en Estados Unidos, alcanzando casi el doble de su salario previo.
  * **Caso 6:** Cambió de empleo incrementando ingresos en un 25%; actualmente se desempeña como consultora independiente con múltiples clientes y empresas.
  * **Caso 7:** Pasó de ganar un salario mínimo a triplicarlo, asumiendo la jefatura de operaciones; amplió su equipo a cargo de 20 a 200 asesores, innovó con IA y cocreó un bot corporativo.
  * **Caso 8:** Obtuvo una promoción en un lapso de 6 meses con un aumento salarial del 30% gracias a las formaciones de Daxus.

---

## 2. Contexto de la Inmersión, Dinámica y Reglas de Certificación

* **Interacción inicial:**
  * La Profe Say reportó alta energía en el chat y saludó a estudiantes conectados: Eric, Berito, María José, Cristian, Héctor, Carmen, Daniel, Joel, Paul, Emy y Ariel.
* **Recapitulación del itinerario del evento:**
  * **Clase 1 (lunes):** Comunicación con IA, fundamentos y primeros asistentes.
  * **Clase 2 (martes):** Automatización en N8N con un agente autónomo para responder correos de soporte.
  * **Clase 3 (sesión actual):** Automatización integral de reclutamiento (N8N, Anthropic, Google Sheets y Claude). Duración estipulada: 1 hora y 45 minutos.
  * **Clase 4 (jueves / mañana):** Tres pasos para monetizar agentes de IA y generar ingresos extra.
* **Reglas y condiciones para la certificación gratuita de la inmersión:**
  1. Conectarse y participar en vivo en todas las sesiones.
  2. Identificar y apuntar la «frase del día» dictada durante cada transmisión.
     * Frase del día de la Clase 3: *«Quiero ser un profesional del futuro con inteligencia artificial»*.
  3. Completar el formulario que se enviará el sábado mediante los grupos de WhatsApp; es requisito validar las cuatro frases dictadas en la semana.
* **Dinámica operativa de la sesión:**
  * Compromiso solicitado en el chat: publicar `#HastaElFinal`.
  * Se indicó explícitamente a los alumnos no ejecutar el ejercicio técnico en simultáneo con la clase, sino prestar atención, tomar apuntes y replicar el proceso después con la grabación.
  * Todos los materiales y prompts se entregan al finalizar la sesión vía WhatsApp.
  * Ingrid puntualizó que esta corresponde a la última inmersión y su última clase sobre agentes en el año.

---

## 3. Caso de Estudio y Flujo de Automatización con N8N y Anthropic

### Contexto del problema
* **Empresa:** Luma Marketing (agencia en fase de expansión).
* **Problema operativo:** Apertura de vacantes con recepción masiva de hojas de vida en formato PDF. Recursos Humanos tardaba días en la lectura individual y carecía de criterios homogéneos de evaluación.
* **Flujo manual original:**
  1. Recepción del currículum enviado por el candidato.
  2. Descarga y lectura manual del PDF por parte de RRHH.
  3. Comparación contra los requisitos de la vacante.
  4. Asignación de puntaje y redacción de la evaluación (aplica, no aplica, posible candidato).
  5. Registro manual de la información en una hoja de cálculo.
  6. Toma de decisión sobre convocatorias a entrevista o prueba técnica.
* **Criterio de delegación de tareas:** Toda la carga operativa de extracción, lectura, comparación y tipificación se delega al agente de IA; el ser humano de Recursos Humanos retiene de forma exclusiva la toma de decisiones finales e inversiones críticas.

---

### Construcción Paso a Paso del Flujo en N8N

1. **Creación del lienzo:**
   * En el panel de N8N, hacer clic en «Crear nuevo flujo de trabajo» sobre el lienzo en blanco.
   * *Aclaración sobre cuentas:* Quienes presentaron fallos técnicos para crear su cuenta el día previo deben refrescar o reintentar al día siguiente, no en el transcurso de la sesión.
2. **Recepción con Formulario Nativo:**
   * Presionar el botón `+`, buscar la herramienta «forms» y seleccionar el disparador «N8N Formulario» (evento de nuevo formulario).
   * *Pregunta sobre formularios externos:* Se confirmó que es posible usar herramientas externas (como Tally o Google Forms) siempre que cuenten con integración disponible o conectores en N8N.
   * Estructura del nodo: Basada en el esquema «EPS» (Entrada, Parámetros y Salida).
   * Renombrar el nodo a `formulario`.
   * Parámetros:
     * **Título:** «vacante analista de datos junior».
     * **Descripción:** «envía tu hoja de vida en PDF. Nos contaremos contigo.» (aclarando la obligatoriedad del formato PDF).
   * En la sección «elementos», agregar tres campos:
     * Elemento 1: Tipo texto, etiqueta `nombre completo`.
     * Elemento 2: Tipo dato `email`, etiqueta `email` (el sistema valida la sintaxis y emite una advertencia visual en rojo si no es correcta).
     * Elemento 3: Tipo dato `file` (documento), etiqueta `adjunta hoja de vida`.
   * En el formulario nativo se puede activar la casilla para exigir campos obligatorios.
   * Datos de la prueba piloto: Nombre «Andrés Felipe», correo `andremplo.com` (ajustado en la prueba), adjuntando el archivo `hoja de vida andrés gómez.pdf`. Al enviar, el nodo cambia a color verde.
3. **Extracción del Archivo Binario (PDF):**
   * El archivo recibido ingresa a N8N como tipo de dato binario (`binal`).
   * Agregar el nodo `extract from file` («extrae el archivo»). Este nodo dispone de 12 acciones distintas de extracción (incluye Excel, JSON, PDF).
   * Seleccionar la acción específica: «extraer PDF».
   * Renombrar el nodo a `extrae hoja de vida` (o `extrae información`).
   * **Configuración obligatoria:** Cambiar el campo de variable de entrada que por defecto viene como `data`, colocándole el identificador exacto de salida que entrega el formulario (en la sesión: `HB`).
   * Al ejecutar el nodo, se obtiene el texto plano estructurado del documento.
4. **Procesamiento y Normalización de Datos:**
   * Agregar el nodo `edit` (mismo utilizado en la clase 2) y renombrarlo como `Procesamiento`.
   * *Criterio de orden:* El orden de los nodos importa desde el diseño inicial para desacoplar el origen de los datos; procesar la información permite que, si a futuro la fuente cambia a Outlook u otra plataforma, se mantenga el resto del flujo inalterado cambiando solo el nodo inicial.
   * Se recomienda asignar nombres descriptivos («dicientes») a todos los nodos.
   * Analogía aplicada: «Torta de zanahoria» (descartar lo innecesario y tomar solo los insumos clave).
   * Desde la sección de Entrada (donde figuran `formulario` y `extrae hoja de vida`):
     * Arrastrar `nombre completo` desde el formulario.
     * Arrastrar `email` desde el formulario.
     * Arrastrar exclusivamente el campo `texto` desde el nodo `extrae hoja de vida`, renombrándolo como `hoja de vida`.
   * Ejecutar el nodo y fijar/pinear los datos (indicado en color morado) para congelar la muestra y no tener que diligenciar el formulario en cada prueba.
5. **Configuración del Agente de Inteligencia Artificial:**
   * Agregar el nodo `AI Agents`. Inicialmente muestra una advertencia en rojo hasta definir la fuente manual del `prompt`.
   * Conectar el proveedor: Seleccionar **Anthropic** (N8N también ofrece OpenAI).
   * En la cuenta de prueba de Ingrid restaban $0.82 USD de crédito API (N8N ofrece 14 días de prueba y $2 USD de crédito de prueba para llamadas API).
   * Modelos citados bajo Anthropic: Haiku («Hequs»), Sonnet («Sonet»), Opus, Fables. Se seleccionó uno estándar, destacando que con una calibración adecuada de prompt no se precisa el modelo más costoso.
   * En el campo `prompt`, mapear variables: «nombre del candidato», «email» y «hoja de vida».
   * En la ejecución preliminar sin calibrar, el agente respondió: *«Como no indicaste qué necesitas, hice una evaluación general de la hoja de vida»*. Regla técnica: los modelos de IA no dicen «no sé» ni abandonan el chat; siempre intentan responder, por lo que es mandatorio calibrarlos.
6. **Calibración con el Método IDEAL (System Message):**
   * En el agente, ir a «agregar opciones» y abrir el campo «Mensaje del sistema» (*System Message*).
   * Estructura aplicada:
     * **Identidad / Rol:** Apoyo técnico al reclutador de selección de talento.
     * **Intención:** Evaluar el nivel de ajuste de los candidatos para la vacante y consolidar el resultado en una base de datos.
     * **Detalle:** Parámetros de la vacante «analista de datos junior» en «Luma Marketing». Obligatorios: Excel intermedio, nociones de SQL, experiencia previa y diferenciales competitivos.
     * **Ejemplos:** Formato de entradas que recibirá el modelo.
     * **Calificación (criterios paramétricos):**
       * De 8 a 10: Cumple completamente los requisitos obligatorios.
       * De 5 a 7: Cumple parcialmente (requiere revisión manual por parte del reclutador).
       * De 0 a 4: No cumple o ajuste deficiente (perfil descartado).
     * **Acción (A).**
     * **Límite (L).**
   * *Uso de Markdown:* Se explicó que los asteriscos y sintaxis Markdown jerarquizan prioridades, títulos, viñetas y clasificaciones para que el LLM procese la estructura sin alucinaciones.
7. **Integración con Google Sheets mediante Tools:**
   * En la sección de herramientas (`tools`) del nodo de agente, dar clic en `+` y seleccionar `Google Sheets` (debe especificar que sea de tipo `tool`).
   * Si las credenciales de N8N ya están configuradas de la clase anterior, no se vuelven a solicitar.
   * Configurar la operación: `append row` (insertar fila).
   * Seleccionar el archivo: `Evaluación CB`, pestaña `hoja 1`.
   * Campos mapeados en la hoja de cálculo:
     1. Fecha.
     2. Nombre.
     3. Contacto / Email.
     4. Resumen de la hoja de vida.
     5. Calificación (numérica).
     6. Mensaje de contacto (redactado por el modelo según la calificación obtenida).
   * Renombrar el recurso como `hojas de vida` o `Registro hojas de vida`.
   * Al ejecutar el nodo integrado:
     * **Caso Andrés Felipe:** El modelo insertó fecha, correo, resumen (*«Administrador de empresas de 3 años»*) y asignó una calificación de **6**.
     * **Caso Camila (`camila@ejemplo.com`):** Se despineó el formulario, se ingresaron sus datos y su PDF; el agente analizó la información y le otorgó una calificación de **2**.
     * **Caso Valentina:** Mencionada junto a Andrés y Camila como banco de pruebas.
   * Conclusión técnica: Toda la data queda alojada en entornos y hojas de cálculo bajo control de la propia empresa, no en bases de terceros.

---

## 4. Construcción de Paneles Interactivos y Visualización con Claude (Artefactos y MCP)

* **Definición de Conectores:** Integraciones nativas que permiten a Claude leer e interactuar con fuentes de información externas directamente sin necesidad de copiar y pegar datos.
* **Configuración técnica en Claude Desktop:**
  * En la app de escritorio de Claude, ingresar a «Personalización» > «Conectores».
  * Buscar el conector de «Google Drive» (requiere autenticación si es la primera vez). Claude dispone de una librería de 5.862 herramientas conectables.
* **Definición de Artefactos:** Módulos de visualización dinámica e interfaces interactivas que Claude genera en tiempo real a partir de un prompt estructurado (gráficos, tablas interactivas, mini-aplicaciones).
* **Estructura del prompt para el panel de RRHH:** Construido bajo intención, detalle, ejemplos, acción, límites, paleta de colores e identidad gráfica predefinida.
* **Resultado del Artefacto de Luma:**
  * Al conectarse vía MCP a la hoja de Google Sheets, Claude generó un panel con:
    * Navegación entre vacantes y candidatos.
    * Actualización dinámica del banco de postulantes.
    * Acumulados y métricas generales.
    * Gráficos de distribución de puntajes.
    * Segmentación y filtros según estatus: Cumple (8-10), Cumple parcialmente (5-7) y No cumple (0-4).
* **Diferenciación de herramientas (Claude vs. Lovable vs. Claude Code):**
  * Ante la duda de por qué usar Claude en lugar de Lovable: se explicó que Lovable es potente para aplicaciones web, pero Claude integra su motor analítico, conectores y la funcionalidad de consola de código (`Code` / ícono de corchetes y línea de comando).
  * *Demostración de desarrollo web:* Se mostró cómo en una sola mañana la ponente desarrolló con Claude Code una página web completa para Luma Marketing con:
    * Secciones: «Nosotros», «Servicios», «Cómo trabajamos» y «Cultura de Luma».
    * Alternador de modo oscuro y modo claro.
    * Módulo «Trabaja con nosotros», mascota corporativa y vacante de «marketing digital» (remota).
    * Formulario de postulación con campos parametrizados (nombre, correo, país, experiencia en redes, herramientas, LinkedIn, carga de hoja de vida).
    * Dashboard interno exclusivo para Recursos Humanos: protegido mediante contraseña, con métricas, gráficos, segmentación de candidatos y opción para anonimizar/ocultar información sensible.
  * *Panel interno de Daxus:* Se mostró un software de gestión de personal a la medida que incluye visualización de contratos, métricas de aprendizaje, valores, evaluaciones, proyectos, pausas activas y calendarios.

---

## 5. Oferta de Black Friday: Máster en Inteligencia Artificial de Daxus

* **Estructura académica de la oferta:**
  * **Máster en Inteligencia Artificial:** De cero a avanzado (más de 40 horas de formación distribuidas en 4 módulos o niveles).
  * **Cursos de especialización incluidos:**
    * Proyectos prácticos con Lovable.
    * Proyectos con Claude Code / Codex.
    * Módulo «Dominando Claude» (conectores, artefactos, skills, by coding; más de 17 horas).
    * Módulo «Dominando N8N» (integraciones avanzadas y flujos robustos).
    * Módulo «Agentes de inteligencia artificial nivel avanzado».
    * Contenidos de Copilot (no incluye Copilot Studio).
    * Herramientas de generación de imagen y video: Runway, Flow con Google, ChatGPT (se mencionó Midjourney en la sesión; se incorporarán actualizaciones de video con Claude).
  * **Daxus Inglés:** Formación integral de inglés dictada por docente especializada (no automatizada con IA), con certificado propio de finalización.
  * **Desafío ingresos extra con IA:** Programa práctico exclusivo que se desarrollará en enero, enfocado en retos, clases en vivo y monetización.
  * **Certificación internacional UNIFATEC / MEC:**
    * Certificado de extensión universitaria tipo diplomado.
    * Avalado en alianza con la universidad brasileña UNIFATEC y reconocido ante el Ministerio de Educación de Brasil (MEC).
    * Válido internacionalmente (incluyendo México, Colombia y otros países de la región).
    * Sin cobro adicional para la rendición de la prueba de diplomado.
  * **Soporte y recursos:** Comunidad exclusiva de estudiantes en la plataforma Circle, resolución de dudas técnicas con especialistas y actualizaciones automáticas de clases sin costo ante cambios en las herramientas de IA.
* **Precios y planes de financiamiento:**
  * *Condición oficial fuera de evento:* $1.000 USD (Máster $500 USD + Daxus Inglés $500 USD anual).
  * *Precio estándar de inmersión:* $494 USD ($247 USD Máster + $247 USD Inglés).
  * *Precio especial de contado (Etapa VIP - Hoy):* **$137 USD al año** (cubre los 12 meses de acceso total a las 12 formaciones de la plataforma).
  * *Facilidad de financiamiento directo (Etapa VIP - Hoy):* **3 cuotas mensuales de $55 USD** (total $165 USD).
    * La primera cuota se abona al momento de la inscripción; la segunda a los 30 días y la tercera a los 60 días.
    * Se libera el acceso integral a todos los módulos y beneficios desde el pago de la primera cuota.
    * El diferencial respecto al precio de contado ($165 vs. $137 USD) se debe a que la academia asume el riesgo financiero y los costos administrativos ante la universidad desde el inicio.
    * Alternativa bancaria: Se puede optar por pagar de contado ($137 USD) y diferir en 12 cuotas directamente con la tarjeta de crédito del titular.
  * *Garantía de satisfacción:* 15 días calendario de reembolso del 100% del dinero mediante la pasarela Hotmart.
  * *Vigencia de la oferta:*
    * La Etapa VIP a $137 USD y el financiamiento en 3 cuotas son exclusivos de la noche de la transmisión en vivo por cupos limitados.
    * Las inscripciones de Black Friday cierran el domingo (fuera de la etapa VIP el costo regular asciende a $500 USD).
    * Quienes ingresen en Etapa VIP congelan su tarifa para renovaciones futuras al mismo valor.

---

## 6. Sesión de Preguntas y Respuestas (Q&A)

### Métodos de Pago y Transaccionalidad
* **Argentina:** Se habilitó botón de moneda local en la pasarela para evitar retenciones o impuestos bancarios internacionales. Medios admitidos: tarjeta de crédito, transferencia bancaria local y criptomonedas.
* **Venezuela:** Acceder al enlace oficial, seleccionar «Venezuela» para ver tarifas en dólares, o abonar mediante criptomonedas y métodos locales habilitados.
* **Guatemala:** Acceso por Hotmart, disponible tanto de contado como en la opción de 3 cuotas.
* **Colombia:** La pasarela oficial (Hotmart) liquida en pesos colombianos según la tasa bancaria de procesamiento internacional (diferente a la TRM oficial del Banco de la República).
* **Perú:** Si la plataforma predetermina soles y se desea pagar en dólares, cambiar el selector de país a «Estados Unidos».
* **Terceros pagadores (ej. familiar en EE. UU. pagando para alumno en México):** El familiar puede realizar el pago con su método local; posterior a la compra se contacta a soporte para transferir el titular de la cuenta y la emisión del certificado a nombre del alumno.
* **Intentos de compra compartida (ej. 5 usuarios por cuenta):** Rechazado tajantemente. La suscripción, el acceso a la comunidad Circle, las sesiones y la certificación MEC son estrictamente individuales e intransferibles.

### Contenidos y Alcance del Programa
* **Excepción de inglés:** No se realizan descuentos ni exclusiones si el estudiante ya domina el idioma inglés; el paquete de Etapa VIP es integral.
* **Venta individual de Claude:** El curso «Dominando Claude» no se comercializa de forma independiente; forma parte del paquete formativo.
* **Costos ocultos de software:** No se entregan licencias pagas de herramientas de IA ni descuentos comerciales para N8N u otras plataformas; los cursos están diseñados para ser ejecutados con los planes y créditos gratuitos de cada herramienta.
* **Módulos de Diseño Gráfico y Marketing:** No hay una ruta pura de diseño gráfico actualmente; se prevé su incorporación en enero o febrero. Se cuenta con módulos de generación de imagen (Runway, Flow, ChatGPT) y se evaluará la inclusión de marketing digital a futuro.
* **Copilot Studio:** Se aborda Microsoft Copilot estándar, pero no Copilot Studio.

### Metodología, Ritmo y Horarios
* **Modalidad de cursada:** 100% virtual y asincrónica a ritmo propio. El contenido ya está cargado en la plataforma.
* **Duración promedio:** Más de 40 horas lectivas en el máster. Con una dedicación de 2 a 3 horas diarias (incluyendo fines de semana), se finaliza en un periodo estimado de 2 a 3 meses.
* **Clases en vivo:** Se imparten 1 o 2 sesiones de refuerzo o actualización al mes (en diciembre no habrá). Se realizan habitualmente a las 7:00 p.m. o 7:15 p.m. hora Colombia (u horarios especiales como sábados a las 4:00 p.m. según docentes invitados). Siempre quedan grabadas en la plataforma.
* **Edades admitidas:** Se admiten estudiantes de colegio o secundaria (se citó el caso de una contadora que matriculó a su hijo menor).
* **Vigencia del acceso:** 12 meses continuos a partir del momento exacto del registro y pago.
* **Inserción laboral:** Se explicó que los profesionales destacan al aplicar IA para automatizar flujos operativos en sus propias ramas de especialidad; se citó el caso real de Yahoo solicitando de 5 a 6 años de experiencia en Claude Code a pesar de ser una herramienta de reciente creación.

### Certificaciones y Examen MEC
* **Tipos de certificados:**
  1. *Certificados de finalización:* Se emiten al culminar de forma individual cada uno de los 12 cursos de la plataforma.
  2. *Certificado tipo Diplomado MEC (UNIFATEC):* Exclusivo del Máster en Inteligencia Artificial.
* **Requisitos para el Diplomado MEC:**
  * Haber cursado y culminado la totalidad de los 4 módulos del máster.
  * Mantener la suscripción activa (dentro de los 12 meses).
  * Presentar y aprobar un examen evaluativo 100% virtual (no exige desplazamientos a Brasil).
  * No tiene costo adicional de expedición.
  * Si se reprueba el examen, es posible volver a rendirlo las veces que sea necesario mientras la membresía esté activa. La tasa histórica de reprobación es mínima para quienes siguen las clases.
  * Horas acreditadas: La intensidad horaria del certificado se ajusta y amplía automáticamente conforme se añaden nuevas clases actualizadas al máster.
* **Validez de créditos:** El expositor reiteró expresamente que se trata de un certificado de extensión «tipo diplomado de formación complementaria».

---

## 7. Puntos no Resueltos y Dudas Pendientes

* **Pregunta incomprensible sobre pantalla:** Consulta en el chat sobre si *«en algún momento saldrá una en pantalla»*, la cual los expositores no lograron entender y quedó sin contestar.
* **Consulta sobre «grupo denominado»:** Pregunta de Pablo sobre *«un grupo denominado»* que no se comprendió (los presentadores asumieron que aludía a los grupos de WhatsApp donde se comparten materiales).
* **Consulta sobre «prom»:** Pregunta del participante Rodrigo sobre un *«prom»* que los presentadores no descifraron.
* **Consulta de usuario «Trave Trav Your Note»:** El participante reclamó que omitieron su pregunta previa, pero el equipo no localizó cuál era dicha consulta en el historial.
* **Duda conceptual sobre «solo certificado de finalización»:** Planteamiento del usuario Bengala MX (*«¿cómo así que solo certificado de finalización?»*) que los presentadores no comprendieron.
* **Cifra de renovación de Tero:** Se mencionó verbalmente la cifra de *$17* como costo de renovación tras el primer año (posible lapsus o precio no formalizado, frente al criterio general de mantener la tarifa VIP de $137).

---

## 8. Acciones y Próximos Pasos

* **Acciones para Asistentes de la Inmersión:**
  * No intentar realizar la práctica técnica durante la clase; descargar la grabación y los materiales para replicar el flujo paso a paso.
  * Descargar los materiales y prompts de la clase 3 directamente desde los enlaces enviados en los grupos oficiales de WhatsApp (denominados «inmersión» o «inmersión en agentes de inteligencia artificial»).
  * Guardar la frase del día: *«Quiero ser un profesional del futuro con inteligencia artificial»*.
  * Estar atentos al formulario de certificación que se compartirá el sábado por los grupos de WhatsApp para ingresar las 4 frases y solicitar el certificado de asistencia.
  * Conectarse puntualmente a la Clase 4 (jueves, misma hora y canal): *«Tres pasos para transformar los agentes de inteligencia artificial en ingresos extra»*.
* **Acciones para Inscripciones al Máster en Inteligencia Artificial:**
  * Ingresar al enlace oficial (`daxus.com` o el vínculo provisto en el chat) antes de la finalización de la transmisión para congelar el precio de la **Etapa VIP ($137 USD de contado o 3 cuotas de $55 USD)**.
  * Aquellos que tramiten pago financiado deben pulsar el botón «método financiado de pago» dentro de la plataforma y seleccionar su país.
  * En caso de pago exitoso sin recepción de correo: revisar bandeja de spam o correo no deseado buscando el asunto *«acceso liberado»*.
  * Acceder a la plataforma formativa dirigiéndose a `daxus.com` > «área del estudiante» con las credenciales recibidas (se corrigió la indicación errónea de ingresar por Hotmart).
  * Casos con incidencias de facturación o comprobantes faltantes (ej. Milton y Daniel): contactar de inmediato al equipo de soporte mediante el botón de WhatsApp en la página de checkout o escaneando el código QR en pantalla.
  * Alumnos de generaciones previas (ej. Rodrigo): comunicarse con soporte con su correo registrado para evaluar opciones de actualización al Máster.
  * Alumnos que pagaron a nombre de un tercero (ej. caso Leandro para su esposa): reportar de inmediato a soporte para cambiar la titularidad del usuario y del certificado final.
* **Acciones para el Equipo de Daxus:**
  * Reemplazar y reenviar en los grupos de WhatsApp el archivo PDF del material que presentó errores de descarga incompletos durante la emisión en vivo.
  * Mantener activo el canal de especialistas de soporte para atender la pasarela de pagos y validaciones de moneda local.