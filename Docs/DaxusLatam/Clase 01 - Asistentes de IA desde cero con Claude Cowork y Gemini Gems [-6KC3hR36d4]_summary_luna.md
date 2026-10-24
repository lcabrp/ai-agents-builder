# Resumen detallado — Inmersión «Agentes de inteligencia artificial en la práctica», clase 1

## Temas principales

1. Contexto y objetivos de la inmersión
2. Diferencias entre IA generativa, asistentes y agentes
3. Método IDEAL para comunicarse con la IA
4. Creación de un asistente en Gemini Gems
5. Uso de Claude Cowork para trabajar con archivos locales
6. Datos de mercado y adelanto de la próxima clase
7. Certificado, materiales, regalo y actividades para participantes

## 1. Contexto y objetivos de la inmersión

La sesión fue presentada como la primera clase de una inmersión de Daxus sobre agentes de inteligencia artificial. La idea central fue que, tras aprender a utilizar herramientas de IA para responder preguntas y generar contenido, el siguiente paso es hacer que estas herramientas ejecuten tareas en nuestro nombre.

La presentadora, **Ingrid Estupiñán**, se identificó como profesora de inteligencia artificial y SQL en Daxus, ingeniera de telecomunicaciones y con un máster en análisis y visualización de datos masivos. También mencionó su experiencia acompañando a empresas en procesos de transformación digital. La acompañó **Saira Hurtado**, experta en Power BI y Excel, profesora de Daxus y CEO de Daxus Latam.

Daxus se describió como una escuela de análisis de datos y programación de América Latina. En la sesión se afirmaron estas cifras sobre la institución:

- Más de **60.000 alumnos** formados en la academia.
- Alcance en más de **30 países de Latinoamérica**.
- Más de **2 millones de personas** impactadas mediante iniciativas gratuitas, según la introducción.
- Más adelante también se mencionó haber acompañado a más de **2.500 personas** en “inversiones gratuitas como esta”; el término aparece así en la transcripción.
- Se mencionó que Daxus cuenta con “CED en Brasil”, tal como se dijo en la sesión.

### ¿A quién está dirigida la formación?

La inmersión se presentó como útil para quienes quieren:

- Crear agentes y generar ingresos extra con proyectos independientes.
- Automatizar tareas repetitivas del trabajo.
- Adquirir una habilidad demandada para cambiar de rumbo profesional.
- Aspirar a un ascenso o mejorar su hoja de vida para procesos de selección.
- Aplicar IA en áreas distintas, porque el conocimiento se considera transversal.

### Programa anunciado

- **Clase 1:** asistentes de IA desde cero con Gemini Gems y Claude Cowork.
- **Clase 2:** creación del primer agente de IA con **N8N**.
- **Clase 3:** automatización y mejora del agente, con otros ejemplos.
- **Clase 4:** tres pasos para convertir la habilidad o el agente en ingresos extra.

La clase 1 duraría aproximadamente **1 hora y 45 minutos**. Ingrid pidió a los participantes que primero siguieran la explicación y tomaran notas, en lugar de intentar replicar simultáneamente cada paso. La repetición de la clase estaría disponible hasta el **viernes**.

## 2. Evolución: IA generativa, asistentes y agentes

La instructora explicó los conceptos como una progresión de capacidades y autonomía:

1. **Inteligencia artificial (IA):** se describió como un asistente inteligente que aprende de grandes volúmenes de información y utiliza ese conocimiento para apoyar distintas tareas.
2. **IA generativa:** además de trabajar con información, genera contenido —por ejemplo, texto, imágenes, audio o música— a partir de instrucciones o *prompts*. Se mencionaron herramientas como **Gemini**, **Claude**, **ChatGPT** y **Grok**. La IA generativa se situó dentro de una evolución que comenzó a finales de **2022**.
3. **Asistente de IA:** combina IA generativa con conocimiento y configuración propios para responder de acuerdo con un contexto y una finalidad específicos. En este nivel, la persona todavía debe enviar instrucciones o preguntas.
   - Ejemplos de uso: atención al cliente, recursos humanos, ventas y soporte técnico.
4. **Agente de IA:** puede tomar decisiones sobre los pasos a seguir, usar herramientas y conocimiento, y ejecutar una tarea para entregar un resultado con más autonomía.
   - Ejemplos mencionados: clasificación de *leads* o clientes, auditorías financieras, gestión de entrenamientos operativos y resolución de reclamaciones.

La característica que destacó la instructora para distinguir estos niveles fue el **grado de autonomía**: los agentes pueden ejecutar tareas completas con menos intervención humana que los asistentes.

## 3. Método IDEAL para comunicarse con la IA

La instructora presentó el método **IDEAL**, creado en Daxus para estructurar instrucciones y obtener respuestas más útiles. La calidad del resultado, explicó, es directamente proporcional a la calidad y claridad de la comunicación con la herramienta.

### Componentes del método

1. **I — Intención**
   - ¿Qué quiero lograr?
   - ¿Cuál es mi objetivo al comunicarme con la IA?

2. **D — Detalles**
   - ¿Qué información y contexto necesita la herramienta?
   - Se pueden incluir antecedentes, experiencia, proyectos, datos de la empresa y otras condiciones relevantes.

3. **E — Ejemplos**
   - ¿Hay un modelo de respuesta que la IA pueda seguir?
   - Se puede indicar si se prefiere una respuesta en viñetas, párrafos u otro formato, y aportar ejemplos del tono o estilo deseados.

4. **A — Acción**
   - ¿Qué debe hacer la IA?
   - Es la asignación concreta de la tarea y fue señalada como una parte especialmente importante del método.

5. **L — Límites**
   - ¿Qué restricciones, parámetros o formato debe respetar?
   - Por ejemplo, evitar tecnicismos, usar un tono determinado o ajustarse a una extensión.

### Ejemplo 1: preparación para una entrevista

La instructora comparó una consulta genérica —“Necesito prepararme para una entrevista de trabajo. Dame algunos consejos”— con una instrucción más detallada. La consulta genérica produjo una respuesta útil, pero poco específica, porque no incluía la empresa, el cargo ni el contexto profesional.

Con una instrucción estructurada, la herramienta pudo elaborar un plan de preparación más concreto, que incluía:

- Un plan de preparación para **5 días**, ajustable si la entrevista era al día siguiente.
- Temas prioritarios como **KPIs financieros, SQL y Power BI**.
- Preguntas de práctica con respuestas sugeridas.
- Un simulacro y ejemplos de código SQL.

El ejemplo recalcó que dar más contexto puede requerir más tiempo, pero mejora la pertinencia de la respuesta.

### Ejemplo 2: revisión de un contrato de alquiler

La instructora mostró cómo aplicar IDEAL a un contrato de alquiler:

- **Intención:** necesitaba firmar un contrato de alquiler con urgencia para no perder el apartamento.
- **Detalles:** estaba mudándose a un nuevo apartamento, había recibido el contrato de la inmobiliaria y no era abogada ni conocía todos los riesgos legales.
- **Ejemplos/formato:** pidió una explicación organizada por temas y riesgos, en puntos.
- **Acción:** solicitó analizar el contrato, verificar posibles mejoras para evitar problemas futuros y señalar cláusulas potencialmente abusivas.
- **Límites:** pidió evitar términos complejos y jerga jurídica.

La herramienta identificó aspectos para revisar, como pagos y costos, multas, entrega y devolución del inmueble y condiciones de incumplimiento. La instructora advirtió que no se debe cargar información personal innecesaria: recomendó omitir la parte inicial del contrato si contiene datos confidenciales.

Después del análisis, mostró cómo solicitar un borrador de correo para la inmobiliaria, con tono simpático y amigable, proponiendo modificaciones. Recalcó que la IA puede hacer gran parte del trabajo, pero que la persona debe revisar, aplicar su criterio y completar o reemplazar los campos pendientes antes de enviar el resultado. La herramienta no sustituye el criterio de un abogado; puede servir para preparar preguntas y detectar aspectos que luego se validen con un profesional.

## 4. Creación de un asistente en Gemini Gems

La herramienta utilizada fue **Gemini**, disponible en **gemini.google.com**. La demostración consistió en crear un asistente para una cafetería ficticia llamada **Tierra Café**, con el objetivo de responder dudas del personal y ayudar a estandarizar sus prácticas.

### Proceso mostrado

1. Abrir Gemini y acceder a **Gems**. En la demostración se indicó que también se podía encontrar desde la rueda de configuración si no aparecía en el panel lateral.
2. Elegir la opción para crear una nueva Gem.
3. Completar el nombre y la descripción:
   - Nombre: **Asistente Tierra Café**.
   - Descripción: una guía para que los empleados consulten buenas prácticas y resuelvan dudas sobre los servicios de la cafetería.
4. Escribir las instrucciones usando el método IDEAL:
   - **Intención:** crear un agente especializado en el entrenamiento del personal de atención al cliente de Tierra Café, para que el equipo comprenda y aplique los estándares de servicio, la cultura organizacional y los procedimientos internos.
   - **Detalles:** incluir estándares, valores, procedimientos, buenas prácticas y manejo de quejas. Las respuestas debían ser claras y objetivas.
   - **Acción:** responder dudas, simular situaciones reales y reforzar buenas prácticas de atención.
   - **Límites:** responder solo sobre el entrenamiento y alinear la información con los documentos internos de la empresa; usar un tono acogedor, motivador y educativo, y ser directo.
5. Usar la vista previa para **probar y testear** el asistente. La instructora recalcó que es necesario probar las respuestas porque los modelos pueden cometer errores.
6. Añadir documentos como fuentes de conocimiento.
7. Volver a probar las respuestas y guardar la Gem.
8. Compartirla mediante la opción de compartir, que genera un enlace para otras personas.

### Documentos incorporados como conocimiento

Se mostraron documentos internos de Tierra Café, entre ellos:

- Manual de cultura.
- Menú de Tierra Café.
- Guía de situaciones especiales.
- Guía de comunicación.
- Tabla de temas de alergias.

La demostración enfatizó que, para construir asistentes más robustos, es importante documentar los procesos y mantener actualizada esa información. Si cambia un proceso —por ejemplo, el procedimiento sobre alergias— se debe actualizar el material del asistente.

### Pruebas y ejemplo de uso

Se preguntó a la Gem cuál era su rol. Respondió que era un asistente especializado en entrenar y orientar al personal de atención al cliente de Tierra Café, y que su objetivo era ayudar al equipo a reflejar la identidad, cultura y estándares de servicio.

Después se planteó una situación: un cliente tiene restricción a la lactosa. El asistente recomendó:

- Preguntar amablemente si el cliente tiene alergias o restricciones.
- Consultar con la cocina.
- No asumir que un producto es apto.
- Sugerir alternativas, como opciones sin leche o productos con leche de almendras o de avena, según corresponda.
- Evitar la contaminación cruzada.

La instructora explicó que se pueden compartir asistentes con personal de distintas sedes —mencionó, como ejemplo, Argentina, México y Barcelona— para centralizar información y apoyar la estandarización de procesos. También señaló que la misma idea se puede aplicar a distintas áreas y sectores: mencionó alumnos ingenieros civiles que crean asistentes para consultar costos de contratos, redactar contratos o consultar insumos de obras.

## 5. Uso de Claude Cowork con archivos locales

La segunda demostración práctica fue con **Claude Cowork** —mencionado también en la sesión como “Cloud Cowork”, “Cowork” y variantes de “Claude”—, una herramienta que se presentó como intermedia entre un asistente y un agente: responde preguntas y, además, puede ejecutar tareas en el computador.

### Instalación y permisos

- Se indicó que primero hay que buscar **Claude Desktop** en el navegador y descargar la aplicación correspondiente al sistema operativo.
- En la demostración se utilizó un computador con **Windows**; también se mencionaron opciones para **Mac** y **Linux**.
- Para utilizar Cowork, se indicó que se requiere una **cuenta paga**.
- La ventaja destacada frente al uso desde el navegador es que la aplicación puede trabajar con archivos locales dentro de una carpeta seleccionada.
- La instructora recomendó otorgar acceso únicamente a la carpeta donde se desea trabajar y revisar los permisos, en lugar de conceder acceso general sin supervisión.

### Ejemplo 1: organizar la carpeta de descargas

1. Seleccionar la carpeta de trabajo en Claude Cowork.
2. Añadir la carpeta **Descargas** y permitir el acceso.
3. Elegir el modo **manual** si es la primera vez, para observar los pasos; se indicó que, una vez probado y confiable el proceso, se puede usar el modo automático.
4. Enviar una instrucción para organizar los archivos en subcarpetas según el tipo: Word, PDF, Excel e imágenes.
5. Revisar el resultado en la carpeta.

La herramienta informó que había organizado **53 archivos** en **cinco supercarpetas**, sin dejar archivos sueltos en la carpeta raíz.

### Ejemplo 2: crear una hoja de gastos a partir de facturas

1. Seleccionar y autorizar únicamente la carpeta **Facturas**.
2. Usar el modo manual durante la primera interacción, según la recomendación de la instructora.
3. Pedir a Claude Cowork que revise los documentos e imágenes de distintos formatos de esa carpeta.
4. Solicitar un archivo de Excel en la misma carpeta con estas columnas:
   - Fecha.
   - Valor.
   - Descripción.
   - Proveedor.
5. Añadir la instrucción de que no era necesario listar todos los ítems de cada recibo: se debía crear un resumen en la descripción.
6. Revisar la solicitud de permisos para operar en la carpeta y aprobarla si se desea que el proceso continúe.
7. Revisar el archivo generado y el resultado final.

En la demostración, el Excel distinguió gastos en **COP** y en **dólares**, sin sumarlos como si fueran una sola moneda, y presentó un resumen. La instructora señaló que el procesamiento puede ahorrar tiempo frente a abrir cada documento y transcribir los datos manualmente.

También recomendó elegir el modelo según la dificultad de la tarea: un modelo de menor razonamiento para trabajos sencillos y uno más robusto para tareas complejas, con el objetivo de ajustar los recursos utilizados.

## 6. Datos de mercado y adelanto de la próxima clase

Al comienzo de la transmisión, se presentaron varias cifras para contextualizar la demanda de agentes e integraciones de IA:

- Según **“KPNG”**, tal como se pronunció en la sesión, el porcentaje de grandes empresas que usa agentes de IA pasó del **11 % al 54 % en un año**, descrito como casi cinco veces más en **12 meses**.
- Según un informe de **Upwork de 2026**, la demanda de profesionales que crean agentes e integraciones de IA se duplicó en las principales plataformas freelance durante el último año.
- Se afirmó que el **89 %** de los líderes en México planea incorporar agentes durante “este año”.
- Se dijo que en Colombia el **90 %** prevé hacerlo en los próximos **12 a 18 meses**.
- Se mencionó que en países como Argentina, México y Colombia hay pagos de **“entre los 10 y $ por hora”** para estos perfiles. La cantidad después del signo “$” no se distingue en la transcripción, por lo que no puede precisarse.
- Se afirmó que **Bimbo** ya ha desplegado más de **650 agentes de IA** en áreas como servicio al cliente, logística y ventas.

También se mostró un ejemplo de correo respondido automáticamente por un agente de IA, con un tono y contexto de Daxus, como adelanto del flujo de automatización que se construiría en la clase siguiente.

El mensaje laboral de la sesión fue que la IA no necesariamente sustituirá a todos los profesionales; el riesgo sería ser desplazado por alguien que domine estas herramientas. Se insistió en la importancia de la supervisión humana, la adaptación y la capacidad de orientar la IA.

### Oferta formativa anunciada

Se anunció que al finalizar la clase del día siguiente se abrirían inscripciones para una nueva cohorte del **Máster en Inteligencia Artificial**, con una oferta anticipada de **Black Friday**. Entre los elementos mencionados para el programa estaban:

- Clases grabadas para avanzar al propio ritmo.
- Seguimiento directo.
- Contenido desde nivel básico hasta avanzado.
- Soporte para preguntas.
- Comunidad de estudiantes.
- Certificados profesionales.
- Material premium.

## 7. Certificado, materiales, regalo y actividades

### Requisitos del certificado de participación

Se indicaron estas reglas:

1. Participar en vivo todos los días.
2. Anotar la frase del día de cada clase.
3. Completar el formulario que se enviaría el **sábado** mediante los grupos de WhatsApp.
4. Acertar las **cuatro frases** para poder expedir el certificado.

La transcripción señala que se compartió la frase del día de esta clase, pero no incluye cuál fue la frase. Por tanto, no es posible recuperarla de este texto.

### Materiales y regalo

- Los materiales de la clase se enviarían a los grupos de **WhatsApp** al terminar la transmisión.
- Se pidió unirse a esos grupos mediante el enlace de la descripción de YouTube.
- Se ofreció como regalo para los asistentes en vivo una guía para armar un mapa de carrera con agentes de IA. Se describió con contenido sobre oportunidades profesionales, comprensión del ecosistema, planificación, construcción, áreas profesionales, herramientas y un *checklist*.
- El regalo se iba a dejar en la descripción de YouTube por unos minutos para que los participantes en vivo pudieran descargarlo.

### Desafío en Instagram

Se pidió a los participantes:

1. Abrir Instagram y buscar **Daxus Latam**.
2. Comentar en la primera foto indicada, donde aparecía Ingrid, qué les pareció la clase.
3. Etiquetar a un amigo que también pudiera beneficiarse de la formación.
4. Seguir a Daxus Latam en Instagram y en YouTube.

## Próximos pasos

- **Asistir a la clase 2**, anunciada para el día siguiente a las **7:30 p. m., hora de Colombia**, en el canal de **Daxus Latam**.
- En esa clase se enseñaría a crear el primer agente de automatización con **N8N**.
- Unirse al grupo de WhatsApp desde el enlace de la descripción de YouTube para recibir los materiales.
- Anotar la frase del día de cada clase y participar en vivo para cumplir los requisitos del certificado.
- Completar el formulario del sábado y acertar las cuatro frases.
- Aplicar el método **IDEAL** y probar las respuestas antes de compartir o utilizar un asistente en un entorno de trabajo.