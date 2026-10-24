# Resumen detallado — Clase 3 de Inmersión en Agentes de Inteligencia Artificial

## Índice / Temas clave

- Testimonios de impacto profesional y económico.
- Bienvenida y objetivos de la tercera clase.
- Reglas de participación y certificación de la inmersión.
- Proyecto práctico: automatización de reclutamiento para Luma Marketing.
- Construcción del flujo en **N8N**:
  1. Formulario de candidatos.
  2. Recepción de nombre, correo y hoja de vida en PDF.
  3. Extracción del contenido del PDF.
  4. Procesamiento de la información.
  5. Evaluación mediante un agente de inteligencia artificial.
  6. Registro en Google Sheets.
- Uso de modelos de IA, especialmente **Anthropic**.
- Método **IDEAL**, mensajes del sistema y Markdown.
- Conectores, artefactos y paneles interactivos en **Claude**.
- Posibilidades avanzadas: páginas web, dashboards y soluciones personalizadas.
- Oferta de Black Friday de Daxus.
- Preguntas frecuentes sobre precios, cuotas, certificados, acceso y soporte.
- Próxima clase y acciones pendientes.

---

## 1. Testimonios sobre el impacto de la formación

Al inicio se presentaron varios testimonios de estudiantes que atribuyen a la formación en inteligencia artificial mejoras importantes en sus carreras:

- **Sócrates Cabral**
  - Es ingeniero industrial.
  - Conoció **N89N/N8N** mediante los cursos y comenzó a automatizar gradualmente procesos manuales de su compañía.
  - Describe el cambio como “totalmente brutal” y un “salto exponencial”.
  - Reporta:
    - Ascenso de cargo.
    - Mejores bonos.
    - Obtención de un trabajo con un aumento del **25% de su salario**.
    - Trabajo híbrido, asistiendo únicamente **tres veces a la semana** a la oficina.
    - Un año después, recibió otro aumento del **10% de su salario**.
  - Se inscribió al máster y destacó especialmente el método **IDEAL**, usado para comunicarse con la IA de forma precisa.
  - Afirma que aprendió a reducir alucinaciones y errores hasta obtener exactamente lo que necesitaba.
  - Actualmente:
    - Entrega reportes en menos tiempo.
    - Revisa muestras de auditoría más grandes.
    - Es jefe de auditoría.
    - Recibió un aumento adicional de **$500 mensuales**.

- Otros testimonios mencionados:
  - Personas que triplicaron su salario.
  - Una persona que pasó de llenar tablas a desempeñarse como analista de **Business Intelligence** con alto valor estratégico.
  - Una persona que duplicó su salario y ahora participa en la toma de decisiones de su sector.
  - Una persona que obtuvo un cargo como director de operaciones para una empresa en Estados Unidos, con un salario casi doble al anterior.
  - Una consultora que pasó de ganar un salario mínimo a ganar tres veces esa cantidad y de dirigir **20 asesores** a dirigir **200**.
  - Un jefe de operaciones que innova con inteligencia artificial y fue cocreador de un bot propio.
  - Una promoción conseguida en **6 meses**, con un incremento de ingresos del **30%**.

---

## 2. Bienvenida y contexto de la clase

- La sesión corresponde a la **clase número tres** de la inmersión en agentes de inteligencia artificial.
- La duración estimada de la clase era de aproximadamente **1 hora y 45 minutos**.
- La instructora explicó que esta sería una clase nueva, exclusiva y transmitida por primera vez en vivo y de forma gratuita.
- El objetivo era pasar de automatizaciones básicas a una automatización con un nivel “profesional”, descrita como:
  - “Nivel pro”.
  - “Nivel pro max”.
  - “10 de 10”.
- Se indicó que:
  - El lunes se realizó la primera clase.
  - En la primera clase se aprendió a comunicarse con la inteligencia artificial y se conocieron los asistentes.
  - El día anterior se construyó la primera automatización con **N8N** y el primer agente.
  - En esta tercera clase se construiría un nuevo proyecto desde cero.
  - En la clase siguiente se revisarían **tres pasos para transformar los agentes de inteligencia artificial en ingresos extra**.

### Alumnos mencionados en el chat

Se saludó a varios estudiantes de la comunidad, entre ellos:

- Eric
- Berito
- María José
- Cristian
- Héctor
- Carmen
- Daniel
- Joel
- Paul
- Emy
- Ariel

---

## 3. Reglas para obtener el certificado de la inmersión

Se recordaron las condiciones para obtener el certificado de participación:

1. Participar en vivo todos los días.
2. Anotar las frases que la instructora menciona durante las clases.
3. Estar en uno de los grupos de **WhatsApp**, ya que el formulario sería enviado el sábado.
4. Acertar las cuatro frases mencionadas a lo largo de las clases.
5. Permanecer hasta el final de las sesiones, bajo el compromiso **“hashtag hasta el final”**.

También se indicó que:

- Los materiales y prompts utilizados en la clase serían enviados al finalizar.
- Las clases podrían repetirse posteriormente para pausarlas y seguirlas paso a paso.
- La frase del día fue:

> “Quiero ser un profesional del futuro con inteligencia artificial”.

---

## 4. Repaso de la clase anterior

En la clase anterior se había construido un agente que:

- Leía correos de soporte.
- Comprendía las solicitudes.
- Respondía automáticamente.
- Quedó funcionando y fue probado por varios participantes.

La nueva clase buscaba explorar otras posibilidades combinando:

- Formularios.
- Procesamiento de documentos.
- Modelos de inteligencia artificial.
- Bases de datos.
- Conectores.
- Paneles interactivos.

---

# 5. Proyecto práctico: automatización de reclutamiento para Luma Marketing

## 5.1. Contexto empresarial

El proyecto se construyó para **Luma Marketing**, una agencia que está creciendo y abrió nuevas vacantes.

El problema planteado fue:

- Cada vacante recibe decenas de hojas de vida en formato PDF.
- El equipo de recursos humanos debe evaluar todos los perfiles bajo los mismos criterios.
- Leer cada documento manualmente puede tomar días.
- Si el proceso se terceriza:
  - Aumentan los costos.
  - La agencia externa puede no conocer bien la empresa.
  - Pueden generarse conflictos y solicitudes de información adicional.
  - La empresa puede perder el control de los datos de los candidatos.
  - Si se abre otra vacante después, la información puede quedar en manos del tercero.
- También pueden llegar muchas postulaciones que:
  - No cumplen los requisitos.
  - Son demasiado genéricas.
  - No corresponden al perfil requerido.

La conclusión fue que se trata de un problema real de las organizaciones y que puede resolverse con agentes y automatizaciones.

## 5.2. Principio fundamental: entender el proceso antes de automatizar

Se enfatizó que:

> “Ninguna automatización empieza en la herramienta.”

Antes de abrir N8N se debe conocer el proceso de principio a fin, incluyendo cada actividad y responsable.

### Flujo manual del proceso de selección

El proceso identificado fue:

1. El candidato envía su hoja de vida o currículum.
2. Recursos humanos descarga el PDF o archivo y lo lee.
3. Se compara el perfil con los requisitos de la vacante.
4. Se asigna una nota y se escribe una evaluación:
   - Aplica.
   - No aplica.
   - Es un posible candidato.
   - El perfil no encaja.
5. Se registra la información en una hoja de cálculo.
6. Se decide a quién llamar a entrevista.

### Diferencia entre un asistente y un agente

- Con un asistente:
  - Recursos humanos sigue realizando manualmente la mayor parte del proceso.
  - El asistente únicamente apoya o consulta.
- Con un agente:
  - Se puede delegar el flujo operativo completo.
  - El agente recibe, extrae, procesa, compara y registra la información.
  - La decisión final continúa en manos del profesional de recursos humanos.

Se subrayó que las decisiones críticas, inversiones y determinaciones importantes deben seguir siendo responsabilidad humana.

---

# 6. Construcción del flujo en N8N

## 6.1. Crear un nuevo flujo de trabajo

Los pasos iniciales fueron:

1. Abrir la cuenta de **N8N**.
2. Seleccionar **Crear nuevo flujo de trabajo**.
3. Trabajar sobre un lienzo en blanco.
4. Diseñar el flujo a partir del mapa del proceso previamente identificado.

Se aclaró que quienes ya habían trabajado el día anterior verían su flujo anterior, pero debían crear uno nuevo para esta actividad.

---

## 6.2. Crear el formulario de candidatos

Se utilizó el formulario integrado de **N8N**.

### Pasos

1. Hacer clic en el botón de agregar nodo.
2. Buscar `forms`.
3. Seleccionar **N8N Form**.
4. Elegir el evento de nuevo formulario.
5. Cambiar el nombre del nodo a **Formulario**.

Se recordó la estructura de los nodos de N8N:

- Entrada.
- Parámetros.
- Salida.

Para facilitar la memorización se utilizó la sigla:

> **EPS: Entrada, Parámetros y Salida.**

### Configuración del formulario

- Título utilizado:
  - **Vacante analista de datos junior**.
- Descripción:
  - “Envía tu hoja de vida en PDF. Nos contactaremos contigo.”

### Campos agregados

Se agregaron los siguientes elementos:

1. **Nombre completo**
   - Campo para registrar el nombre del candidato.
2. **Email**
   - Campo de correo electrónico.
   - N8N valida que tenga una estructura válida.
   - Ejemplo utilizado: `andres@ejemplo.com`.
3. **Hoja de vida**
   - Campo tipo `file`.
   - Permite adjuntar el currículum en PDF.
   - El nombre podía ser:
     - “Adjunta hoja de vida”.
     - “Hoja de vida”.

También se explicó que:

- Se pueden añadir tantos campos como sean necesarios.
- Los campos pueden marcarse como obligatorios.
- Se podrían utilizar formularios externos como **Tally** o **Forms**, siempre que exista integración con N8N.

### Prueba del formulario

Se ejecutó el formulario en modo de prueba con datos de ejemplo:

- Nombre: Andrés Felipe.
- Correo de ejemplo.
- Una hoja de vida en PDF.

Al enviarlo, N8N mostró:

- Nombre completo.
- Correo electrónico.
- Archivo adjunto.
- La extensión del documento, por ejemplo `.PDF`.

---

## 6.3. Extraer la información del PDF

El archivo recibido todavía no contenía el texto visible directamente. Para leer su contenido se agregó el nodo de extracción.

### Pasos

1. Agregar un nuevo nodo.
2. Buscar **Extract from File**.
3. Seleccionar la acción **Extract PDF**.
4. Cambiar el nombre del nodo a **Extrae hoja de vida**.
5. Configurar como entrada el nombre exacto del archivo recibido.

Se explicó que el nodo permite extraer distintos tipos de archivos, entre ellos:

- PDF.
- Excel.
- JSON.
- Otros formatos.

El archivo recibido inicialmente aparece como un dato binario. La instructora indicó que no era necesario profundizar en la parte técnica en ese momento, sino seguir el procedimiento:

- El nombre del campo de entrada debe coincidir exactamente con el nombre del archivo.
- Al ejecutar el nodo, N8N extrae el texto contenido en el PDF.

---

## 6.4. Procesar y organizar la información

Después de extraer el documento, se añadió un nodo de edición para organizar los datos.

### Pasos

1. Agregar otro nodo.
2. Buscar y seleccionar **Edit Fields**.
3. Cambiar el nombre del nodo a **Procesamiento**.
4. Tomar la información de los nodos anteriores.
5. Crear campos claros y útiles.

### Información seleccionada

Desde el nodo **Formulario** se tomaron:

- Nombre completo.
- Email.

Desde el nodo **Extrae hoja de vida** se tomó:

- El texto completo de la hoja de vida.

El campo `text` se renombró como:

- **Hoja de vida**.

### Recomendación sobre los nombres de los nodos

Se insistió en usar nombres descriptivos, también llamados “dicientes”, para que el flujo sea fácil de entender:

- Formulario.
- Extrae hoja de vida.
- Procesamiento.
- Registro hojas de vida.

Esto facilita:

- Entender qué hace cada etapa.
- Cambiar nodos posteriormente.
- Sustituir una fuente de entrada, por ejemplo, cambiar un correo de Outlook sin modificar todo el flujo.

### Importancia del procesamiento

Se definió el orden recomendado:

1. Recibir la información.
2. Extraer la información.
3. Procesar y organizar los datos.
4. Utilizar la información en el agente.

---

## 6.5. Pinear la información

Se utilizó la función de pin o anclaje de datos.

### Propósito

Pinear la información permite:

- Fijar los datos recibidos.
- Evitar ejecutar repetidamente el formulario.
- Probar los nodos siguientes sin volver a llenar todos los campos.
- Trabajar con los mismos datos durante la etapa de pruebas.

La información pineada aparece en color morado.

Se aclaró que el pin es especialmente útil mientras se prueba la automatización.

---

# 7. Incorporar el agente de inteligencia artificial

## 7.1. Agregar el nodo de agente

### Pasos

1. Hacer clic en el botón de agregar nodo.
2. Buscar la categoría de agentes de inteligencia artificial.
3. Seleccionar el nodo de agente.
4. Cambiar la fuente de entrada para definir manualmente la información.
5. Completar el prompt con los datos procesados.

### Información enviada al agente

Se agregaron los siguientes campos:

- Nombre del candidato.
- Email.
- Hoja de vida.

La información se arrastró desde los nodos anteriores hacia el prompt del agente.

---

## 7.2. Seleccionar el modelo de IA

N8N permite seleccionar diferentes modelos según las necesidades del caso.

Se mencionaron opciones como:

- **Anthropic**.
- OpenAI.
- Otros modelos disponibles en N8N.

Para este ejercicio se eligió **Anthropic**.

También se mencionaron modelos de Anthropic, aunque algunos nombres fueron pronunciados de forma poco clara en la sesión:

- Haiku.
- Sonnet.
- Opus.
- Otros modelos disponibles.

### Recomendación sobre el modelo

Si el agente está correctamente calibrado y recibe suficiente información:

- No siempre es necesario usar el modelo más avanzado.
- Para tareas de revisión y procesamiento de información puede bastar un modelo menos costoso.
- La selección debe depender de la aplicación específica.

### Créditos de N8N

Se indicó que:

- N8N ofrece **14 días de prueba gratuita**.
- También ofrece créditos para probar modelos de inteligencia artificial.
- Se mencionó una disponibilidad aproximada de **$2 en APIs o modelos de inteligencia artificial**.
- En otro momento se mostró una cuenta con aproximadamente **$0.82** restantes.
- Estos créditos están pensados para estudiar y probar.
- Para usos empresariales y mayor productividad, se debe considerar pagar e invertir en las herramientas.

La instructora comparó la inversión con la de un fotógrafo que necesita comprar una cámara profesional para ofrecer un servicio de calidad.

---

# 8. Entrenar el agente con el método IDEAL

## 8.1. Problema de una instrucción insuficiente

Al ejecutar el agente por primera vez, este generó una evaluación general y genérica porque no se le había indicado exactamente qué debía analizar.

Se recordó que las herramientas de IA normalmente siempre intentan dar una respuesta, incluso cuando la instrucción es insuficiente.

Por eso es necesario entrenar y calibrar el agente.

## 8.2. Método IDEAL

El método recordado fue:

> **IDEAL**

Se utilizó para estructurar el mensaje del sistema y lograr respuestas de mayor calidad.

### Pasos para agregar la calibración

1. Entrar al nodo del agente.
2. Seleccionar **Agregar opciones**.
3. Elegir **Mensaje del sistema**.
4. Pegar el prompt completo.
5. Definir claramente:
   - Quién es el agente.
   - Qué intención tiene.
   - Qué información debe revisar.
   - Qué formato de respuesta debe entregar.
   - Cuáles son sus límites.
   - Qué criterios debe utilizar para calificar.

### Rol definido para el agente

El agente fue configurado como un asistente del reclutador.

Su función era:

- Evaluar el grado de ajuste de cada candidato.
- Comparar la hoja de vida con la vacante.
- Generar un resultado.
- Registrar posteriormente la información en un documento.

### Vacante utilizada

- Cargo: **Analista de datos junior**.
- Empresa: **Luma Marketing**.

### Requisitos obligatorios mencionados

- Excel intermedio.
- Nociones de SQL.
- Experiencia relacionada.

También se incluyeron requisitos diferenciales y ejemplos de perfiles.

### Escala de calificación

Se configuró una escala de evaluación:

- **8 a 10**
  - El candidato cumple los requisitos obligatorios.
- **5 a 7**
  - El candidato cumple parcialmente.
- **1 a 4**
  - El candidato cumple muy poco o no cumple.

Se aclaró que estos criterios son configurables y pueden variar según:

- El área.
- La organización.
- El tipo de vacante.
- El nivel de confianza o evaluación requerido.

---

## 8.3. Uso de Markdown en los prompts

Se explicó que los asteriscos y la estructura del prompt corresponden a **Markdown**.

Markdown permite indicar:

- Títulos.
- Párrafos.
- Listas.
- Sublistas.
- Ejemplos.
- Prioridades.
- Estructura de la información.

La instructora recomendó utilizar Markdown como una forma clara de comunicarse con el agente y organizar el mensaje del sistema.

---

# 9. Almacenar los resultados en Google Sheets

## 9.1. Objetivo

Después de evaluar el candidato, la información debía guardarse en una hoja de cálculo para:

- Mantener una base de datos propia.
- Consultar candidatos posteriormente.
- Evitar depender de una agencia externa de reclutamiento.
- Conservar la información para futuras vacantes.
- Facilitar nuevos análisis y automatizaciones.

## 9.2. Configuración del nodo

### Pasos

1. Agregar un nuevo nodo.
2. Buscar **Google Sheets**.
3. Seleccionar la opción que aparezca como **Tool**.
4. Conectar la cuenta de Google si aún no estaba conectada.
5. Cambiar la operación a **Append Row**.
6. Seleccionar el archivo de Google Sheets.
7. Seleccionar la hoja correspondiente.

Se utilizó una hoja llamada:

- **Evaluación CB**.

Y se seleccionó:

- **Hoja 1**.

Se recomendó no utilizar el mismo nombre para todos los ejercicios, porque puede generar confusión.

## 9.3. Campos almacenados

La hoja debía recibir información como:

- Fecha.
- Nombre.
- Contacto.
- Resumen de la hoja de vida.
- Calificación.
- Mensaje de contacto.
- Registro de hojas de vida.

También se mostró cómo seleccionar los campos que el modelo debía enviar:

- Nombre.
- Contacto.
- Resumen de la hoja de vida.
- Calificación.
- Mensaje de contacto.

## 9.4. Resultado de la prueba

En el ejemplo de Andrés se registró:

- La fecha.
- El correo.
- El resumen de la hoja de vida.
- Una descripción del perfil:
  - Administrador de empresas.
  - **3 años** de experiencia.
- Una calificación de **6**.

Después se probó con el perfil de **Camila**, utilizando:

- Nombre: Camila.
- Correo: `camila@ejemplo.com`.
- Su hoja de vida adjunta.

El flujo volvió a:

1. Procesar la hoja de vida.
2. Consultar el modelo de IA.
3. Generar una calificación.
4. Guardar el resultado en el registro.

---

# 10. Conectores y artefactos en Claude

## 10.1. Conectores

Se explicó que los conectores permiten que una herramienta lea datos desde otras plataformas sin necesidad de copiar y pegar manualmente.

### Configuración de conectores

1. Abrir **Claude** desde el escritorio.
2. Entrar a la sección **Personalización**.
3. Seleccionar **Conectores**.
4. Buscar la herramienta que se desea conectar.
5. Seleccionar, por ejemplo, **Google Drive**.
6. Si no está conectado, hacer clic en el botón de agregar.
7. Completar el inicio de sesión.
8. Autorizar la conexión.

Se indicó que existen aproximadamente **5,862 herramientas** disponibles para conectar.

## 10.2. Artefactos

Los artefactos de Claude fueron definidos como visualizaciones o interfaces interactivas que permiten:

- Mostrar gráficas.
- Consultar información.
- Aplicar filtros.
- Crear interfaces.
- Interactuar con datos conectados.
- Construir paneles a partir de un prompt.

### Construcción del panel

Claude leyó la información almacenada en:

- Google Drive.
- Google Sheets.
- Los conectores configurados.

Se volvió a utilizar una estructura tipo IDEAL:

- Intención.
- Detalle.
- Ejemplo.
- Acción.
- Límite.

El prompt también definió:

- Colores.
- Identidad visual.
- Tipo de visualización.
- Forma de interactuar con los datos.

### Funciones del panel mostrado

El panel interactivo permitía:

- Moverse entre puestos y postulantes.
- Actualizar el banco de datos.
- Ver el total de candidatos.
- Ver la distribución de calificaciones.
- Identificar quién:
  - Cumple.
  - Cumple parcialmente.
  - No cumple.
- Analizar la información de forma visual.

La propuesta era entregar a recursos humanos no solo una automatización, sino también un panel de gestión para:

- Ver cuántas personas se postularon.
- Identificar quiénes pasan los filtros.
- Revisar perfiles.
- Tomar mejores decisiones.

---

# 11. Soluciones avanzadas con Claude y Code

Se mostró que, con conocimientos más avanzados, es posible crear:

- Paneles de recursos humanos.
- Páginas web completas.
- Portales de empleo.
- Formularios personalizados.
- Dashboards protegidos con contraseña.
- Interfaces para uso exclusivo de recursos humanos.

## 11.1. Página web de Luma

Se mostró una página de Luma con:

- Información de servicios.
- Forma de trabajo.
- Cultura empresarial.
- Modo claro y modo oscuro.
- Sección “Trabaja con nosotros”.
- Vacantes abiertas.
- Área de trabajo.
- Modalidad remota.
- Botón para aplicar.

## 11.2. Formulario personalizado

El formulario incluía:

- Nombre completo.
- Correo.
- País.
- Experiencia en redes sociales.
- Redes administradas.
- Herramientas utilizadas.
- Perfil de LinkedIn opcional.
- Información adicional.
- Hoja de vida adjunta.

Toda la información podía almacenarse en un dashboard para recursos humanos.

## 11.3. Dashboard protegido

El dashboard podía incluir:

- Contraseña.
- Acceso segmentado para recursos humanos.
- Gráficas.
- Filtros.
- Estados.
- Vacantes.
- Ocultamiento de datos sensibles.
- Gestión de diferentes perfiles.

También se mostró un panel personalizado de Daxus con:

- Contratos.
- Valoraciones.
- Valores.
- Cursos.
- Aprendizaje.
- Proyectos.
- Pausas activas.
- Calendario.

---

# 12. Mensaje central sobre el futuro laboral

La instructora insistió en que:

- La inteligencia artificial no necesariamente reemplaza a las personas.
- Las personas que no aprendan a manejar estas herramientas pueden ser reemplazadas por quienes sí sepan utilizarlas.
- La automatización permite liberar tiempo para:
  - Análisis.
  - Creatividad.
  - Toma de decisiones.
  - Estrategia.
  - Construcción de mejores soluciones.
- El límite principal es la imaginación y la capacidad de aprender.
- La IA debe utilizarse para resolver problemas reales de las organizaciones.
- Las habilidades en IA pueden convertirse en un diferencial profesional y laboral.

---

# 13. Oferta de Black Friday de Daxus

## 13.1. Precio y condiciones principales

Se comunicó una oferta especial para el máster y otros productos de Daxus.

### Precios mencionados

- Precio regular del máster en inteligencia artificial:
  - **$500 al año**.
- Precio promocional de inmersión:
  - **$247 al año**.
- Oferta VIP presentada durante la clase:
  - **$137 al año**.
- También se mencionó que el precio normal de los productos incluidos ascendería a:
  - **$1,000**.
- Con promociones, se mencionó un total de:
  - **$494**.
- Se indicó una opción de tres cuotas de aproximadamente **$55 mensuales**, aunque en una parte de la sesión se transcribió “$5”; el contexto posterior confirma que la cuota comunicada era de **$55**.
- Las tres cuotas equivaldrían a aproximadamente **$165** en total.
- La oferta de **$137** correspondía al pago anual de la etapa VIP.

## 13.2. Vigencia

- La promoción general estaría disponible hasta el **domingo**.
- El precio de etapa VIP de **$137** estaría disponible únicamente hasta esa noche, mientras la transmisión permaneciera en vivo.
- Los cupos de la etapa VIP eran limitados.
- El financiamiento de tres cuotas de **$55** también se presentó como una facilidad disponible únicamente durante esa noche.

## 13.3. Beneficios incluidos

La oferta incluía:

1. Máster en inteligencia artificial.
2. Ruta desde cero hasta avanzado.
3. Curso de especialización.
4. Curso de proyectos de **Lovable**.
5. Curso de proyectos de **Codex**.
6. Curso **Dominando Claude**.
7. Curso de automatizaciones con **N8N**.
8. Ruta de **Daxus Inglés**.
9. Material premium.
10. Guías completas.
11. Casos prácticos.
12. Material para construir proyectos.
13. Certificados de finalización.
14. Certificado especial tipo diplomado del máster.
15. Soporte con especialistas.
16. Comunidad de alumnos.
17. **12 meses** de acceso.
18. Renovación al precio de etapa VIP.
19. Pase al desafío de ingresos extra con inteligencia artificial.

Se confirmó que la plataforma mostraba **12 cursos** y que el estudiante tendría acceso a todos ellos.

## 13.4. Tres sorpresas de Black Friday

### Primera sorpresa

- Acceso a **Daxus English**.
- Ruta completa en inglés, desde cero hasta avanzado.
- Valor mencionado en el mercado:
  - **$500 al año**.

### Segunda sorpresa

- Pase para el desafío **Ingresos Extra con IA**.
- Se realizaría en **enero**.
- Sería exclusivo para estudiantes de Daxus Latam.
- Incluiría:
  - Retos.
  - Clases en vivo.
  - Premios.

### Tercera sorpresa

- Descuento adicional para los primeros alumnos.
- Etapa VIP con cupos limitados.
- La etapa VIP ofrecía el precio más bajo.

---

# 14. Certificados

## 14.1. Certificados de los cursos

- Los cursos incluyen certificado de finalización.
- El curso de inglés también incluye certificado de finalización.

## 14.2. Certificado del máster

El certificado del máster:

- Es de tipo diplomado o extensión.
- Es emitido en alianza con **UNIFATEC**, universidad brasileña.
- Se describió como válido internacionalmente.
- Está relacionado con el **MEC**, Ministerio de Educación de Brasil.
- No tiene un costo adicional dentro de la oferta.
- Requiere:
  1. Completar toda la formación del máster.
  2. Solicitar o agendar el examen.
  3. Aprobar el examen correspondiente.

## 14.3. Examen y oportunidades

- El examen puede presentarse varias veces mientras la membresía esté activa.
- Si se pierde una vez, se puede volver a solicitar.
- La condición es:
  - Tener la membresía activa.
  - Haber culminado el máster.
- Se afirmó que la mayoría de los estudiantes aprueba el examen en el primer intento.

## 14.4. Certificado de la inmersión gratuita

- La inmersión gratuita también entregaría un certificado de participación.
- El material sería enviado a través de los grupos de WhatsApp.

---

# 15. Garantía y acceso

## 15.1. Garantía

- Se ofreció una garantía de **15 días calendario**.
- Durante ese periodo se puede solicitar reembolso si la persona decide no continuar.
- Se aclaró que no deben confundirse:
  - **15 días calendario**.
  - 15 días hábiles.
- La solicitud debe hacerse dentro de los 15 días calendario.

## 15.2. Inicio del acceso

- El acceso comienza inmediatamente después de realizar la suscripción.
- No es necesario esperar hasta enero.
- Lo que comienza en enero es el desafío de ingresos extra.
- Los cursos pueden avanzar al ritmo del estudiante.

## 15.3. Duración y carga académica

- La membresía tiene una duración de **12 meses**.
- El máster tiene actualmente más de **40 horas de formación**.
- Se mencionó como referencia que, estudiando aproximadamente **2 horas diarias**, podría completarse en alrededor de **2 o 3 meses**, dependiendo de la disponibilidad.
- Las horas pueden aumentar porque los cursos se actualizan constantemente.

---

# 16. Formas de pago y soporte

## 16.1. Pago mediante Hotmart

- La pasarela de pago utilizada es **Hotmart**.
- Se puede pagar:
  - De contado.
  - En cuotas con tarjeta de crédito.
  - En las tres cuotas ofrecidas directamente.
  - Mediante transferencia bancaria, según el país.
  - Con criptomonedas, según la disponibilidad regional.

## 16.2. Pago en Argentina

Para alumnos de Argentina:

1. Entrar al enlace de inscripción.
2. Seleccionar el país **Argentina**.
3. Elegir el método de pago.
4. Utilizar las opciones disponibles para evitar impuestos de compras internacionales, según lo explicado en la clase.

## 16.3. Pago desde Venezuela

- Seleccionar Venezuela en la pasarela.
- Se mostraban opciones en dólares.
- También se podía pagar con criptomonedas.
- Si aparecían inconvenientes, se recomendó contactar a soporte.

## 16.4. Otros países

También se mencionaron instrucciones para:

- Guatemala.
- México.
- Colombia.
- Perú.
- Estados Unidos.
- Otros países de Latinoamérica.

La recomendación general fue:

1. Entrar al enlace de inscripción.
2. Seleccionar el país.
3. Elegir pago de contado o financiado.
4. Contactar a soporte si la moneda o el método no aparece correctamente.

## 16.5. Acceso a la plataforma

Después del pago:

1. Revisar el correo utilizado en la inscripción.
2. Buscar un mensaje con el asunto o indicación **“Acceso liberado”**.
3. Revisar spam o mensajes no deseados.
4. Entrar a `daxus.com`.
5. Seleccionar **Área del estudiante**.
6. Ingresar con el correo y la contraseña recibidos.

---

# 17. Membresía individual e intransferible

Se aclaró que:

- La membresía es única e intransferible.
- No se puede comprar una membresía para compartirla entre cinco personas.
- Los certificados se emiten para una sola persona.
- Las clases en vivo, el soporte y el acceso también corresponden a una sola persona.
- Si una persona compra el curso para su pareja o hijo:
  - Debe contactar a soporte para cambiar los datos del estudiante.
  - El certificado se emitirá a nombre del titular registrado.
- Si se desea que los certificados salgan a nombre de otra persona, debe adquirirse otra membresía.

---

# 18. Actualizaciones y herramientas adicionales

Se indicó que:

- Las clases se actualizan cuando las herramientas de IA cambian.
- Si una actualización modifica el funcionamiento de una herramienta, Daxus se compromete a actualizar la clase.
- No es obligatorio pagar todas las herramientas de inteligencia artificial.
- Muchas cuentan con créditos o versiones gratuitas.
- Las versiones gratuitas pueden tener límites de créditos y velocidad.
- Para practicar los contenidos, se puede comenzar con las versiones gratuitas.

También se mencionaron otras herramientas y temas:

- Claude.
- N8N.
- Lovable.
- Codex.
- Copilot.
- Power BI.
- Herramientas para imágenes y video.
- Posibles contenidos futuros de marketing digital y diseño gráfico.

Se aclaró que todavía no existía una formación específica completa de diseño gráfico, aunque se estaba considerando para **febrero**.

---

# 19. Orden recomendado para estudiar

Se recomendó avanzar en este orden:

1. Nivel 1.
2. Nivel 2.
3. Nivel 3.
4. Nivel 4.

La idea es seguir una ruta progresiva desde los fundamentos hasta los conocimientos avanzados.

Para N8N se recomendó revisar:

- El nivel avanzado de agentes de inteligencia artificial.
- El curso **Dominando automatizaciones con N8N**.
- El módulo 4 del máster, donde se profundiza en N8N.

---

# 20. Próximos pasos

- Participar en la **clase número cuatro**, anunciada como la última clase de la inmersión.
- Conectarse por el mismo canal y aproximadamente a la misma hora.
- Permanecer hasta el final para completar el compromiso de la inmersión.
- Revisar los grupos de WhatsApp para recibir:
  - Materiales.
  - Prompts.
  - Formulario de certificación.
- Quienes estén interesados en la oferta deben:
  1. Entrar al enlace compartido en el chat.
  2. Revisar la etapa VIP.
  3. Seleccionar el país.
  4. Elegir pago de contado o financiado.
  5. Contactar a soporte si tienen dudas.
- Quienes ya pagaron deben:
  1. Revisar su correo.
  2. Revisar spam.
  3. Buscar el mensaje **“Acceso liberado”**.
  4. Entrar a `daxus.com`.
  5. Seleccionar **Área del estudiante**.
- Para solicitar el certificado MEC:
  1. Completar toda la formación del máster.
  2. Entrar al módulo correspondiente al certificado.
  3. Seguir las instrucciones.
  4. Agendar y presentar el examen.
- Los alumnos con dudas sobre pagos, acceso, cambios de titularidad o certificación deben comunicarse con el canal de soporte de Daxus.
