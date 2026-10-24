# Semana de Inmersión: Agentes de Inteligencia Artificial en la Práctica (Clase 1)

---

## Tabla de Contenidos / Temas Clave
1. Contexto Global, Mercado Laboral y Presentación del Evento
2. Metodología y Conceptos Fundamentales: De Prompts a Agentes
3. El Método IDEAL para Ingeniería de Prompts (Casos Prácticos)
4. Creación de Asistentes Personalizados con Gemini Gems (Caso "Tierracafé")
5. Automatización Local con Claude Desktop / Cowork
6. Panorama Empresarial de IA Agéntica y Cierre de la Sesión
7. Acciones Pendientes y Próximos Pasos (Action Items)

---

## 1. Contexto Global, Mercado Laboral y Presentación del Evento

* **Evolución de la IA Generativa y Agéntica:**
  * En los últimos años, la IA pasó de generar textos, correos, resúmenes e imágenes en segundos a permitir interacciones conversacionales fluidas y la creación de video cinematográfico, audio, música y desarrollo de software/sistemas.
  * El impacto social y técnico de la IA generativa y audiovisual se compara formalmente con la invención de la imprenta o el surgimiento de internet.
  * **Diferencia operativa:** Los asistentes tradicionales requieren un prompt por paso (ej. consultar destinos para planificar un viaje). Los agentes de IA se conectan a herramientas externas, toman decisiones y ejecutan flujos de trabajo de principio a fin de forma autónoma con una instrucción general (ej. «quiero viajar al exterior»).
  * Sectores con despliegue activo de agentes: Aviación, ciberseguridad, banca, pagos y turismo.
  * *Métricas de adopción corporativa:* Según datos de KPNG citados en la sesión, la proporción de grandes empresas que utilizan agentes de IA creció del 11% al 54% en un año (un incremento de casi 5 veces en 12 meses).
  * *Demanda laboral:* Según el informe de Upwork para 2026, la demanda de desarrolladores de agentes e integraciones de IA se duplicó en el último año dentro de las mayores plataformas globales de freelance.

* **Perfil de la Institución y Presentadores:**
  * **Daxus:** Escuela latinoamericana de programación y analítica de datos, con sede en Brasil.
    * Historial de alumnos: Más de 60,000 estudiantes formados mediante programas completos en más de 30 países de América Latina.
    * Alcance gratuito: El narrador inicial reporta más de 2 millones de personas impactadas en inmersiones gratuitas, mientras que Ingrid Estupiñán menciona haber acompañado a más de 2,500 personas en estas dinámicas.
  * **Ingrid Estupiñán:** Docente de Daxus en IA y SQL, ingeniera de telecomunicaciones con máster en análisis y visualización de datos masivos.
  * **Saira Hurtado (Profe Zaira):** CEO de Daxus Latam, docente en Power BI y Excel. Supervisó la interacción en tiempo real en la sesión.
  * Participación geográfica registrada en el chat: Asistentes conectados desde Argentina, Chile, Colombia, Ecuador, Guatemala, México, Panamá, Perú, Puerto Rico, República Dominicana, resto de América Latina y Europa.

* **Estructura y Reglas del Evento:**
  * Enfoque general: Construcción de agentes funcionales sin requerir código de programación.
  * Cronograma de la Inmersión:
    * *Clase 1 (hoy):* Asistentes de IA desde cero con Claude Coworker / Desktop y Gemini Gems. Duración estimada: 1 hora y 45 minutos.
    * *Clase 2 (mañana):* Creación del primer agente de inteligencia artificial utilizando N8N.
    * *Clase 3:* Automatización y escalado de agentes a nivel profesional con casos adicionales.
    * *Clase 4:* Estrategia de tres pasos para monetizar agentes y generar ingresos extra.
  * Dinámica de certificación:
    1. Asistir en vivo a las 4 clases de la inmersión.
    2. Anotar la «frase del día» comunicada en vivo en cada sesión.
    3. Completar el formulario de validación que se compartirá el sábado por WhatsApp certificando las cuatro frases exactas.
  * Las grabaciones de las sesiones estarán disponibles únicamente hasta el viernes.

---

## 2. Metodología y Conceptos Fundamentales: De Prompts a Agentes

* **Definiciones Base:**
  * *Inteligencia Artificial:* Asistente inteligente entrenado sobre grandes volúmenes de datos para dar soporte y ejecutar tareas (*corrección en vivo de Ingrid tras iniciar con "agente de..."*).
  * *Prompt:* Instrucción, solicitud o comando estructurado enviado al modelo para detonar una respuesta o nuevo contenido. Auge masivo de herramientas identificado desde finales de 2022 (con hitos como ChatGPT, Gemini, Claude y Grok).
  * *Asistente de IA:* Fórmula técnica definida como:
    $$\text{Asistente de IA} = \text{Contexto} + \text{IA Generativa}$$
    Consiste en unir capacidades generativas con conocimiento corporativo y parámetros preconfigurados. Áreas de uso común: Atención al cliente, RRHH, soporte técnico y ventas. Depende de la intervención de un usuario que emita un comando para accionar cada respuesta.
  * *Agente de IA:* Sistema con calibración avanzada para definir un paso a paso autónomo, invocar herramientas, consultar bases de conocimiento y resolver problemas complejos sin necesidad de comandos manuales repetitivos ni prompts intermedios continuos.

* **Comparativa de Autonomía:**
  * La separación técnica entre un asistente y un agente radica directamente en el grado de autonomía y la capacidad de interactuar con software de forma desatendida.
  * Casos representativos para agentes: Clasificación de leads, conciliación/auditorías financieras, gestión de entrenamientos y procesamiento de reclamaciones.

---

## 3. El Método IDEAL para Ingeniería de Prompts (Casos Prácticos)

* **Fundamento Operativo:**
  * Axioma formativo de Daxus: *«El resultado de la inteligencia artificial es directamente proporcional a la manera en la que tú te comunicas con ella.»*
  * Error crítico identificado: Operar la IA tratándola como el buscador de Google con prompts escuetos y genéricos.

* **Estructura del Método IDEAL:**
  * **I - Intención:** Define el objetivo específico de la interacción. ¿Qué se quiere lograr?
  * **D - Detalles:** Toda la información de contexto, parámetros técnicos y antecedentes necesarios para encuadrar la solución.
  * **E - Ejemplos:** Modelos de salida requeridos (ej. viñetas, tablas, extensión, estructura por párrafos).
  * **A - Acción (\*):** Tarea concreta y operativa asignada al modelo. Ingrid resalta marcarla con asterisco como elemento central.
  * **L - Límite:** Restricciones explícitas de tono, terminología, exclusiones, longitud o perfil del destinatario.
  * *Aclaración técnica sobre el "Rol":* Ingrid aclara que no es obligatorio asignar un rol mediante una letra dedicada; queda implícito cuando la Intención y la Acción están bien calibradas, evitando forzar roles desajustados.

* **Caso Práctico 1: Preparación para Entrevista de Trabajo (vía Claude / `clot.ai`):**
  * *Prompt inicial genérico:* «Necesito prepararme. Prepararme, ¿cierto? para una entrevista de trabajo. Dame algunos consejos. Consejos. Vamos a escribir así. Listo. Necesito prepararme para una entrevista de trabajo. Dame algunos consejos.»
    * *Resultado:* Respuesta genérica sobre investigar la empresa, dashboards o SQL básico sin enfoque contextual.
  * *Prompt bajo Metodología IDEAL:* Orientado a un rol de análisis de datos para uno de los mayores bancos de América Latina, con requerimiento de SQL y Power BI.
    * *Resultado:* Plan de preparación para 5 días priorizado por KPIs bancarios/financieros, simulación de 10 preguntas técnicas con respuestas sugeridas y bloques de código SQL funcional (agrupaciones y filtrado).

* **Caso Práctico 2: Auditoría y Negociación de Contrato de Alquiler:**
  * Regla de seguridad de datos: No suministrar información confidencial, nombres propios ni cédulas ubicadas al inicio del documento. Subir únicamente las cláusulas a inspeccionar.
  * Implementación del prompt en Word:
    * *Intención:* Evaluar con urgencia un contrato de arrendamiento para un departamento antes de firmarlo.
    * *Detalle:* Mudanza a nuevo departamento sin formación legal previa; necesidad de identificar riesgos y cláusulas abusivas.
    * *Ejemplo:* Explicación organizada por viñetas clasificadas por temática y nivel de riesgo.
    * *Acción:* Analizar el contrato detectando oportunidades de mejora y señalando cláusulas abusivas que requieran modificación.
    * *Límite:* Omitir tecnicismos y jerga jurídica compleja; lenguaje simple.
  * *Hallazgos detectados por Claude:* Penalizaciones del 10% por mora en el pago; cláusula de entrega que exigía devolución con pintura nueva integral independientemente del desgaste natural; sanciones severas por faltas menores (ej. colgar cuadros con clavos o animales domésticos).
  * *Acción encadenada:* Solicitud a la IA para redactar un correo formal a la inmobiliaria en tono amigable sugiriendo cambios en fiadores, restricciones de uso del inmueble y asignación de fuero legal.
  * *Regla porcentual de trabajo colaborativo:* La IA realiza el 80% del esfuerzo bruto/operativo; el 20% final corresponde al criterio humano (verificación de fuentes y sustitución de campos variables).

---

## 4. Creación de Asistentes Personalizados con Gemini Gems (Caso "Tierracafé")

* **Concepto y Acceso:**
  * Acceso vía `gemini.google.com` (disponible en la capa gratuita).
  * Rutas de ingreso: Panel lateral en la sección «Gems» («Jems») o a través del icono de engranaje (configuración) > «Gema».
  * Diferenciador frente a la búsqueda web abierta: Las gemas restringen sus respuestas a bases de conocimiento propietarias cargadas por la organización, impidiendo que busquen información abierta descontextualizada.

* **Paso a Paso de Configuración de la Gema «Asistente tierra café»:**
  1. Pulsar el botón azul «Nueva GEM».
  2. Asignar nombre: `Asistente tierra café`.
  3. Definir descripción: Guía de consulta interna para empleados de Tierracafé sobre buenas prácticas y servicios.
  4. Redactar las **Instrucciones** utilizando el Método IDEAL:
     * *Intención:* Crear un agente especializado en entrenamiento de servicio al cliente de Tierracafé para alinear al equipo a los estándares y cultura de la cafetería.
     * *Detalles:* Estándares de servicio, valores, protocolos de atención, buenas prácticas y manejo de quejas.
     * *Ejemplo:* Salidas concisas, claras y estructuradas en puntos (sin explicaciones redundantes).
     * *Acción:* Atender consultas operativas, simular situaciones de servicio reales y recordar políticas internas.
     * *Límites:* Contestar exclusivamente sobre entrenamiento y operaciones; ceñirse estrictamente a los documentos internos adjuntos; mantener un tono motivador, empático y educativo; deshabilitar enlaces externos que alteren las directrices corporativas.
  5. Cargar la documentación en la sección **Conocimiento** (vía botón `+` desde almacenamiento local o integración de OneDrive):
     * Manual de cultura de Tierracafé.
     * Menú oficial de la cafetería.
     * Guía de manejo de situaciones especiales.
     * Tabla de protocolos de alergias.
  6. Validar y calibrar en el panel lateral de «Vista Previa»:
     * Validación de rol: El asistente confirmó su objetivo de orientar al personal conforme a la cultura interna sin necesidad de configurar un prompt de sistema tradicional.
     * Consulta del menú: Desglosó la oferta en café, pastelería y otros productos basándose únicamente en el archivo cargado.
     * Simulación de contingencia: Ante la consulta *«Tengo un cliente con restricción a la lactosa. ¿Cómo puedo proceder?»*, el asistente ordenó: consultar amablemente alergias en la toma del pedido, validar con cocina sin inferir ingredientes, ofrecer leches vegetales (almendra, avena) y resguardar la manipulación contra contaminación cruzada.
  7. Guardar y Compartir:
     * Tras guardar, ingresar a la gema desde la barra lateral.
     * Seleccionar «Compartir» mediante el ecosistema de Google y copiar el enlace generado para distribuirlo entre sucursales o franquicias.

---

## 5. Automatización Local con Claude Desktop / Cowork

* **Características de la Herramienta:**
  * Claude Cowork opera como un entorno híbrido asistente-agente capaz de interactuar directamente sobre el sistema de archivos del sistema operativo anfitrión.
  * *Requisitos:* Requiere plan de pago y la instalación de la aplicación local **Claude Desktop** (disponible para Windows, macOS y Linux; no opera a nivel de archivos desde el navegador estándar).

* **Proceso de Instalación y Autorización de Carpetas Locales:**
  1. Descargar la aplicación desde la web oficial buscando `cloud desktop download`.
  2. Ejecutar el instalador correspondiente al sistema operativo (Windows en la demo) e iniciar sesión.
  3. Dentro de la interfaz, ubicar la sección «Carpeta» y dar clic en «Agregar una carpeta».
  4. Localizar el directorio en el explorador de archivos local (ej. `Escritorio > Descargas`).
  5. Otorgar permisos de ejecución. *Recomendación técnica:* Pulsar «Permitir» sesión por sesión en lugar de «Permitir siempre» para auditar las llamadas a herramientas y acciones sobre los archivos locales.
  6. Selección de modo: Se recomienda el modo «Manual» para principiantes a fin de autorizar comando por comando; usar modo «Automático» para procesos recurrentes y estandarizados.

* **Casos Prácticos Ejecutados en Claude Desktop:**
  * *Caso A: Organización Masiva de Documentos:*
    * Se autorizó una carpeta de descargas desordenada con 53 archivos mixtos (PDF, Word, Excel, imágenes).
    * Se instruyó organizar los elementos creando subcarpetas clasificadas por formato de archivo.
    * Resultado: Clasificación integral en 5 subcarpetas sin archivos remanentes en el directorio raíz.
  * *Caso B: Extracción y Consolidación Contable de Facturas:*
    * Se conectó a una carpeta denominada `facturas` con tickets e imágenes de cobros.
    * *Instrucción de procesamiento:* Inspeccionar facturas con formatos heterogéneos, generar un resumen simplificado de ítems por compra (sin transcribir inventarios completos línea por línea) y construir un archivo Excel con las columnas: `fecha`, `valor`, `descripción` y `proveedor`.
    * *Resultado de ejecución:* Demoró cerca de 5 minutos utilizando un modelo ligero. Claude Desktop generó la hoja de cálculo respetando la segregación contable de monedas, separando tablas para pesos colombianos (COP) y dólares (USD) para evitar errores de cálculo por suma directa.

* **Adelanto de Agente Autónomo (Email N8N para la Clase 2):**
  * Demostración de respuesta automática a correos entrantes dirigida a dudas del Máster en IA:
    * El agente detecta el nombre del remitente (`Ingrid`), aplica tono natural preconfigurado, extrae datos de la formación de Daxus e incluye enlaces institucionales sin intervención humana.

---

## 6. Panorama Empresarial de IA Agéntica y Cierre de la Sesión

* **Datos de Mercado y Proyecciones en Latinoamérica:**
  * México: El 89% de los líderes empresariales contempla integrar agentes de IA durante el presente año.
  * Colombia: El 90% prevé implementar flujos con agentes autónomos en una ventana de 12 a 18 meses.
  * Salarios: Cotizaciones por hora reportadas en la región (Colombia, México, Argentina) arrancando desde los $10 USD/hora para profesionales que integran estas tecnologías.
  * Casos de éxito corporativo: La multinacional Bimbo cuenta con más de 650 agentes de IA activos en logística, atención a clientes y ventas.
  * Premisa de adaptabilidad laboral: *La inteligencia artificial no reemplazará al profesional de forma directa; el profesional que domine y aplique la tecnología desplazará a quien no lo haga.*

* **Comunidad e Interacción en Vivo:**
  * Participantes activos verificados en dinámicas del chat: Pablo, Nancy, Mary, Luis, Juan, entre otros bajo el hashtag `#ag hasta el final`.
  * Validación del desafío en Instagram (@DaxusLatam): Lectura de comentarios y retroalimentación de alumnos (Dagne Valén, Alfonso, Mati Vortex, Miguel desde Caracas, Diego Fernando Trejos, Brian, entre otros).

---

## 7. Acciones Pendientes y Próximos Pasos (Action Items)

### Tareas de los Asistentes / Audiencia
* [ ] **Unirse al canal de comunicación:** Ingresar a los grupos oficiales de WhatsApp a través del enlace fijado en la descripción de YouTube si aún no son miembros.
* [ ] **Descargar el recurso exclusivo de la Clase 1:** Descargar la guía/workbook del mapa de carrera con agentes de IA desde el enlace temporal provisto en el chat y en la descripción del video en vivo.
* [ ] **Anotar la frase del día:** Registrar internamente la consigna comunicada en la sesión para completar el formulario del certificado el día sábado.
* [ ] **Participar en el reto de redes sociales:** Ingresar a la cuenta de Instagram `@DaxusLatam`, comentar la publicación de la clase señalando aprendizajes clave y etiquetar a colegas/amigos.
* [ ] **Conectarse a la Clase 2:** Asistir a la transmisión en vivo de mañana a las 7:30 p.m. (hora de Colombia) en el canal de YouTube de Daxus Latam para construir el primer agente con N8N.

### Compromisos del Equipo Organizador (Daxus)
* [ ] **Distribución de material de estudio:** Enviar por los grupos de WhatsApp las plantillas, documentos del ejercicio práctico de Tierracafé y las instrucciones IDEAL al concluir la transmisión.
* [ ] **Lanzamiento de inscripciones:** Habilitar al término de la sesión de mañana la apertura de inscripciones para la nueva cohorte del *Máster en Inteligencia Artificial* bajo la promoción anticipada de Black Friday.
* [ ] **Proceso de certificación:** Compartir el formulario de validación el día sábado a través de WhatsApp para los participantes que cuenten con las 4 frases del evento.