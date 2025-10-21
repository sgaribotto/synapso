Perfecto, con estas clarificaciones puedo armar una especificación técnica mucho más precisa. Me encanta la dirección que está tomando.

## **📋 ESPECIFICACIÓN TÉCNICA COMPLETA**

---

## **1\. ARQUITECTURA DEL SISTEMA**

### **Stack Tecnológico**

* **Backend**: Python 3.10+  
* **Web Framework**: Flask  
* **Frontend**: HTML5 \+ Bootstrap 5 \+ JavaScript vanilla  
* **Base de Datos**: SQLite3  
* **LLM**: Google Gemini API  
* **Librerías clave**:  
  * `google-generativeai`: Integración con Gemini  
  * `flask`: Web framework  
  * `sqlite3`: DB (built-in Python)  
  * `PyPDF2` o `pdfplumber`: Procesamiento PDFs  
  * `yt-dlp`: Transcripciones de YouTube  
  * `beautifulsoup4`: Web scraping  
  * `markdown2`: Generación de cuadernos digitales  
  * `apscheduler`: Scheduling de spaced repetition

synapso/  
├── app.py                      \# Flask app principal  
├── config.py                   \# Configuraciones, API keys  
├── requirements.txt  
├── models/  
│   ├── database.py            \# Schema y queries SQLite  
│   └── llm\_interface.py       \# Wrapper de Gemini API  
├── services/  
│   ├── content\_processor.py   \# Ingesta de material  
│   ├── session\_planner.py     \# Generación de sesiones  
│   ├── evaluation\_generator.py \# Generación de evaluaciones  
│   └── analytics.py           \# Métricas y tracking  
├── templates/  
│   ├── base.html              \# Template base  
│   ├── upload\_material.html  
│   ├── disciplines.html       \# Lista de disciplinas  
│   ├── start\_session.html     \# Config pre-sesión  
│   ├── session\_active.html    \# Sesión en curso  
│   ├── evaluation.html        \# Quiz/evaluaciones  
│   ├── session\_review.html    \# Post-sesión rating  
│   ├── roadmap.html           \# Planificación largo plazo  
│   └── dashboard.html         \# Analytics  
├── static/  
│   ├── css/  
│   │   └── custom.css  
│   ├── js/  
│   │   ├── timer.js           \# Lógica del timer con fases  
│   │   └── session.js         \# Interactividad sesión  
│   └── audio/  
│       └── phase\_alert.mp3    \# Sonido alarmas  
└── exports/  
    └── session\_logs/          \# Cuadernos MD generados

---

## **2\. FUNCIONALIDADES DETALLADAS**

### **2.1 INGESTA DE MATERIAL (tipo NotebookLM)**

#### **Inputs Soportados:**

1. **PDFs**: Libros, papers, manuales  
2. **URLs**: Páginas web, artículos  
3. **YouTube**: Videos educativos (extrae transcripción)  
4. **Texto directo**: Copy-paste manual

#### **Flujo de Procesamiento:**

Usuario sube material → Backend extrae texto → Gemini analiza:  
  \- Identifica conceptos clave (máx 50 por documento)  
  \- Asigna nivel de dificultad (1-5)  
  \- Detecta prerequisitos  
  \- Genera resumen estructurado  
  \- Categoriza en disciplina

→ Se almacena en DB con metadata

#### **Pantalla: `upload_material.html`**

* Drag & drop de PDFs  
* Input de URL (web o YouTube)  
* Textarea para texto manual  
* Selector de disciplina (o auto-detect por Gemini)  
* Vista previa del análisis de Gemini antes de confirmar

#### **DB Table: `materials`**

CREATE TABLE materials (  
    id INTEGER PRIMARY KEY,  
    user\_id INTEGER,  
    discipline\_id INTEGER,  
    title TEXT,  
    source\_type TEXT, \-- 'pdf', 'url', 'youtube', 'text'  
    source\_reference TEXT, \-- path, URL, video\_id  
    upload\_date TIMESTAMP,  
    content\_text TEXT, \-- Texto extraído completo  
    gemini\_analysis JSON, \-- Output estructurado de Gemini  
    FOREIGN KEY (discipline\_id) REFERENCES disciplines(id)  
);

---

### **2.2 GESTIÓN DE DISCIPLINAS**

#### **Pantalla: `disciplines.html`**

Lista de disciplinas activas del usuario:

* Matemática (45 conceptos pendientes, última sesión: hace 2 días)  
* Python (23 conceptos, última sesión: hace 1 día)  
* Clarinete (12 conceptos, última sesión: hoy)

**Acciones:**

* \[+ Nueva Disciplina\]  
* \[Ver Roadmap\] → Genera vista de progreso y planificación  
* \[Buscar Conexiones\] → Trigger para interleaving interdisciplinario

#### **DB Table: `disciplines`**

CREATE TABLE disciplines (  
    id INTEGER PRIMARY KEY,  
    user\_id INTEGER,  
    name TEXT,  
    description TEXT,  
    created\_date TIMESTAMP,  
    active BOOLEAN DEFAULT 1  
);

---

### **2.3 INICIO DE SESIÓN**

#### **Pantalla: `start_session.html`**

**Inputs del usuario:**

1. **Disciplina**: Dropdown con disciplinas activas  
2. **Duración** (minutos): Input numérico (default: 90\)  
3. **Contexto opcional** (toggle):  
   * ¿Dónde vas a estudiar? (casa/biblioteca/café/otro)  
   * ¿Cómo te sentís? (1-5: agotado → energizado)

**Botón \[Generar Sesión\]** → Backend llama a Gemini:

#### **Prompt a Gemini (session\_planner.py):**

Eres un neurocientífico especializado en diseño de sesiones de aprendizaje.

CONTEXTO:  
\- Disciplina: {discipline\_name}  
\- Duración disponible: {duration\_minutes} minutos  
\- Materiales disponibles: {list\_of\_materials}  
\- Conceptos ya cubiertos: {covered\_concepts}  
\- Evaluaciones previas: {recent\_scores}  
\- Conceptos pendientes de repaso (spaced repetition): {due\_reviews}

PRINCIPIOS NEUROCIENTÍFICOS:  
\- Working memory: Máx 3-4 conceptos nuevos por sesión  
\- Active recall: Incluir evaluación después de adquisición  
\- Interleaving: Si hay repasos, mezclar conceptos de sesiones anteriores  
\- Desirable difficulty: Balance entre desafío y frustración

ESTRUCTURA REQUERIDA:  
{duration\_structure} // Fases automáticas según duración

TAREA:  
Genera una sesión de estudio estructurada en formato JSON con:  
1\. Conceptos nuevos a cubrir (máx 4\)  
2\. Conceptos a repasar (de sesiones anteriores)  
3\. Actividades específicas por fase  
4\. Material de referencia (páginas, secciones, timestamps)  
5\. Tipo de evaluación a realizar

#### **Output de Gemini (estructura JSON):**

{  
  "session\_plan": {  
    "new\_concepts": \[  
      {"id": 1, "name": "Recursión", "difficulty": 4, "material\_ref": "video\_python\_basics, 15:30-22:00"},  
      {"id": 2, "name": "Casos base", "difficulty": 3, "material\_ref": "manual\_python.pdf, p.45-48"}  
    \],  
    "review\_concepts": \[  
      {"id": 15, "name": "Listas por comprensión", "last\_seen": "2025-10-05", "score": 0.75}  
    \],  
    "phases": \[  
      {  
        "name": "Adquisición",  
        "duration": 25,  
        "activities": \[  
          "Ver video sobre recursión (timestamp 15:30-22:00)",  
          "Leer páginas 45-48 del manual sobre casos base",  
          "Anotar 3 ejemplos de recursión de la vida real"  
        \]  
      },  
      {  
        "name": "Pausa",  
        "duration": 5,  
        "activities": \["Caminar, estirar, no pantallas"\]  
      },  
      {  
        "name": "Elaboración",  
        "duration": 20,  
        "activities": \[  
          "Dibujar diagrama de flujo de una función recursiva",  
          "Explicar en voz alta cómo funciona la recursión",  
          "Relacionar con concepto previo: loops vs recursión"  
        \]  
      },  
      {  
        "name": "Active Recall",  
        "duration": 15,  
        "activities": \[  
          "Quiz de 5 preguntas (generado automáticamente)",  
          "Escribir de memoria: ¿Qué es un caso base y por qué es necesario?"  
        \]  
      },  
      {  
        "name": "Pausa Consolidativa",  
        "duration": 10,  
        "activities": \["Ejercicio físico ligero sugerido"\]  
      },  
      {  
        "name": "Interleaving",  
        "duration": 15,  
        "activities": \[  
          "Ejercicio: Reimplementar búsqueda binaria (concepto previo) usando recursión",  
          "Comparar soluciones iterativas vs recursivas"  
        \]  
      }  
    \],  
    "evaluation": {  
      "type": "mixed",  
      "components": \[  
        {"type": "multiple\_choice", "count": 3},  
        {"type": "code\_writing", "count": 2},  
        {"type": "explain\_concept", "count": 1}  
      \]  
    },  
    "interdisciplinary\_opportunity": null // o sugerencia si detecta conexión  
  }  
}

#### **Pantalla: Usuario revisa y edita**

* Muestra el plan generado en formato legible  
* Cada fase es editable:  
  * Puede reordenar actividades  
  * Agregar/quitar conceptos  
  * Modificar duración de fases (el timer se ajusta)  
* **\[Guardar Cambios\]** → Actualiza en DB  
* **\[Iniciar Sesión\]** → Redirige a `session_active.html`

---

### **2.4 SESIÓN ACTIVA**

#### **Pantalla: `session_active.html`**

**Layout:**

┌─────────────────────────────────────────┐  
│  TIMER: \[25:00\] ⏸️ ⏹️  🔔 Alarma: ON     │  
│  Fase actual: ADQUISICIÓN (1/6)          │  
├─────────────────────────────────────────┤  
│  📚 Conceptos de esta sesión:            │  
│  • Recursión (nuevo) ⭐                  │  
│  • Casos base (nuevo) ⭐                 │  
│  • Listas por comprensión (repaso) 🔄   │  
├─────────────────────────────────────────┤  
│  ✅ FASE: ADQUISICIÓN (25 min)           │  
│                                          │  
│  Actividades:                            │  
│  ☐ Ver video sobre recursión            │  
│     📹 \[Abrir enlace: youtube.com/...\]   │  
│  ☐ Leer páginas 45-48 del manual        │  
│     📄 \[Ver PDF: sección marcada\]        │  
│  ☐ Anotar 3 ejemplos de recursión       │  
│                                          │  
│  📝 Notas de esta fase:                  │  
│  \[Textarea para notas libres\]            │  
│                                          │  
│  \[Marcar fase completa y continuar\] ➡️   │  
└─────────────────────────────────────────┘

**Funcionalidad del Timer (timer.js):**

// Timer con fases automáticas  
let phases \= \[  
  {name: "Adquisición", duration: 25\*60},  
  {name: "Pausa", duration: 5\*60},  
  {name: "Elaboración", duration: 20\*60},  
  // ... etc  
\];

// Cuenta regresiva  
// Al llegar a 0 → Suena alarma \+ Modal: "¿Iniciar siguiente fase?"  
// Usuario puede:  
//   \- \[Continuar\] → Resetea timer a siguiente fase  
//   \- \[Pausa\] → Pausa timer, registra pausa en DB  
//   \- \[Finalizar anticipadamente\] → Modal confirmación → registra sesión incompleta

**Estados del Timer:**

* ▶️ **Running**: Cuenta regresiva activa  
* ⏸️ **Paused**: Usuario pausó manualmente  
* 🔔 **Alert**: Fase completada, esperando confirmación  
* ⏹️ **Stopped**: Sesión finalizada (completa o interrumpida)

**Al finalizar última fase** → Redirige automáticamente a **Evaluación**

---

### **2.5 EVALUACIÓN**

#### **Pantalla: `evaluation.html`**

**Gemini genera evaluación ON-THE-FLY** basada en conceptos de la sesión:

**Prompt a Gemini:**

Genera una evaluación de active recall para los siguientes conceptos:  
\- Recursión (dificultad: 4\)  
\- Casos base (dificultad: 3\)

Formato requerido:  
1\. 3 preguntas multiple choice con 4 opciones (1 correcta, 3 distractores plausibles)  
2\. 2 ejercicios de código (descripción del problema)  
3\. 1 pregunta de explicación conceptual

CRÍTICO: Las preguntas deben forzar RECUPERACIÓN, no reconocimiento simple.  
Ejemplo bueno: "¿Qué sucede si omites el caso base en una función recursiva?"  
Ejemplo malo: "¿Qué es recursión?"

**Layout de Evaluación:**

Evaluación \- Sesión de Python (12 Oct 2025\)

\[Progreso: 2/6 preguntas completadas\]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

PREGUNTA 1 (Multiple Choice)

¿Cuál de las siguientes funciones tiene un problema   
que causará un error de recursión infinita?

○ A) def factorial(n):   
       if n \== 0: return 1  
       return n \* factorial(n-1)

○ B) def countdown(n):  
       print(n)  
       countdown(n-1)  

○ C) def suma(lista, i=0):  
       if i \>= len(lista): return 0  
       return lista\[i\] \+ suma(lista, i+1)

○ D) Ninguna de las anteriores

\[Siguiente\]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

\[Al final\]  
\[Enviar Evaluación\] → Backend calcula score → DB

**Scoring:**

* Cada respuesta correcta: \+1 punto  
* Score final: % de aciertos  
* Se registra tiempo de respuesta (detecta si está adivinando)

#### **DB Table: `evaluations`**

CREATE TABLE evaluations (  
    id INTEGER PRIMARY KEY,  
    session\_id INTEGER,  
    concept\_id INTEGER,  
    question\_type TEXT,  
    question\_text TEXT,  
    correct\_answer TEXT,  
    user\_answer TEXT,  
    is\_correct BOOLEAN,  
    response\_time\_seconds INTEGER,  
    timestamp TIMESTAMP,  
    FOREIGN KEY (session\_id) REFERENCES sessions(id)  
);

---

### **2.6 POST-SESIÓN: RATING**

#### **Pantalla: `session_review.html`**

¡Sesión completada\! 🎉

Evaluación: 4/6 correctas (67%)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Ahora calificá tu experiencia:

1\. Dificultad percibida  
   1️⃣ ━━━━━ 2️⃣ ━━━━━ 3️⃣ ━━━━━ 4️⃣ ━━━━━ 5️⃣  
   Muy fácil              Equilibrado            Abrumador

2\. Confianza en lo aprendido  
   1️⃣ ━━━━━ 2️⃣ ━━━━━ 3️⃣ ━━━━━ 4️⃣ ━━━━━ 5️⃣  
   No entendí             Entendí bastante       Lo domino

3\. Carga cognitiva  
   1️⃣ ━━━━━ 2️⃣ ━━━━━ 3️⃣ ━━━━━ 4️⃣ ━━━━━ 5️⃣  
   Relajado               Normal                 Exhausto

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📝 Notas adicionales (opcional):  
\[Textarea\]

\[Guardar y Finalizar\]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💡 ¿Querés explorar conexiones con otras disciplinas?  
\[Generar Sugerencias de Interleaving\] 🔗

**Análisis de Metacognición:**

SI confianza \= 5 PERO score \= 67%  
  → ALERTA: "Overconfidence detectado"  
  → Sugerencia: "Podrías beneficiarte de más práctica   
                 antes de pasar a nuevos temas"

SI confianza \= 2 PERO score \= 83%  
  → ALERTA: "Underconfidence detectado"    
  → Sugerencia: "¡Lo estás haciendo mejor de lo que pensás\!"

SI dificultad \= 5 Y carga\_cognitiva \= 5  
  → Sugerencia: "Próxima sesión, reducí conceptos nuevos   
                 o aumentá tiempo de elaboración"

---

### **2.7 SPACED REPETITION AUTOMATIZADO**

#### **Sistema de Repasos:**

Cuando una sesión termina, el sistema agenda automáticamente:

\# En session\_planner.py  
def schedule\_reviews(concepts, session\_date):  
    intervals \= \[1, 3, 7, 14, 30\]  \# días  
      
    for concept in concepts:  
        for interval in intervals:  
            review\_date \= session\_date \+ timedelta(days=interval)  
              
            db.insert\_review\_task({  
                'concept\_id': concept.id,  
                'due\_date': review\_date,  
                'duration\_minutes': 15,  \# Micro-sesión  
                'type': 'spaced\_repetition',  
                'status': 'pending'  
            })

#### **Notificación de Repasos Pendientes:**

En `dashboard.html` o en email/notificación:

🔔 Tenés 3 repasos pendientes para hoy:

• Recursión (Python) \- 15 min  
  \[Iniciar Repaso Rápido\]

• Serie de Fourier (Matemática) \- 15 min  
  \[Iniciar Repaso Rápido\]

**Repaso Rápido:**

* Sesión de 15 min auto-generada  
* Solo evaluación (flashcards \+ 2-3 preguntas)  
* Si score \< 70% → Agenda repaso extra antes del próximo intervalo

---

### **2.8 INTERLEAVING INTERDISCIPLINARIO**

#### **Trigger: Botón al final de sesión**

**Prompt a Gemini:**

El usuario acaba de completar una sesión sobre:  
\- Disciplina: Python  
\- Conceptos: Recursión, Casos base

Otras disciplinas activas del usuario:  
\- Matemática: Conceptos recientes \[Series, Inducción matemática\]  
\- Clarinete: Conceptos recientes \[Digitación, Escalas cromáticas\]

TAREA:  
Identifica 2-3 conexiones interdisciplinarias genuinas y genera:  
1\. Explicación de la conexión conceptual  
2\. Ejercicio práctico que integre ambas disciplinas  
3\. Beneficio cognitivo de hacer este ejercicio

**Output en pantalla:**

🔗 CONEXIONES INTERDISCIPLINARIAS DETECTADAS

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1\. Recursión (Python) ↔️ Inducción Matemática

   Conexión: Ambas se basan en el mismo principio:  
   \- Caso base \+ paso inductivo  
   \- Recursión \= inducción en código

   Ejercicio propuesto:  
   "Implementá una función recursiva que calcule   
   el término n-ésimo de Fibonacci, y luego demostrá  
   por inducción matemática que tu implementación   
   es correcta."

   📚 Material de referencia:  
   \- Python: video\_recursion.mp4  
   \- Matemática: induccion\_matematica.pdf (p.12-15)

   \[Agregar a Próxima Sesión\]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

2\. Recursión (Python) ↔️ Escalas Cromáticas (Clarinete)

   Conexión: Las escalas tienen estructura recursiva:  
   \- Patrón de intervalos que se repite  
   \- Puedes generar escalas algorítmicamente

   Ejercicio propuesto:  
   "Escribí un programa que genere la digitación   
   completa de una escala cromática, usando recursión  
   para transitar por los semitonos."

   \[Agregar a Próxima Sesión\]

**Usuario puede:**

* Agregar ejercicio a una sesión futura manual  
* Ignorar  
* Guardarlo como "idea para explorar"

---

### **2.9 ROADMAP Y PLANIFICACIÓN**

#### **Pantalla: `roadmap.html`**

**Generación conversacional con Gemini:**

Usuario inicia chat con Gemini:

Usuario: "Quiero armarme un roadmap para los próximos 3 meses   
         en Python. Mi objetivo es poder hacer análisis de datos."

Gemini: "Perfecto. Algunas preguntas para personalizar tu roadmap:  
          
        1\. ¿Cuántas sesiones por semana podés dedicarle a Python?  
        2\. ¿Tenés experiencia previa en programación?  
        3\. ¿Qué conceptos de Python ya manejás? (veo que ya cubriste:   
           loops, listas, funciones básicas)  
        4\. ¿Qué herramientas específicas te interesan? (pandas, numpy,   
           matplotlib, etc.)"

Usuario: \[Responde...\]

Gemini: \[Genera roadmap estructurado\]:

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━  
ROADMAP: Python para Análisis de Datos  
Duración: 12 semanas | 3 sesiones/semana | 90 min/sesión  
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📍 FASE 1: Fundamentos Avanzados (Semanas 1-3)  
   Objetivos:  
   \- Dominar estructuras de datos complejas  
   \- Comprensión de archivos y excepciones  
     
   Temas:  
   □ Diccionarios y sets (2 sesiones)  
   □ List comprehensions avanzadas (1 sesión)  
   □ Manejo de archivos CSV (2 sesiones)  
   □ Try/except y debugging (2 sesiones)  
     
   Materiales sugeridos: \[Links a recursos\]

📍 FASE 2: NumPy y Arrays (Semanas 4-6)  
   ...

\[Botón: Confirmar Roadmap\]  
\[Botón: Modificar\]  
\[Botón: Agregar objetivos personalizados\]

**Una vez confirmado:**

* Se generan sesiones pre-planeadas en el calendario  
* El usuario puede iniciar cualquier sesión cuando quiera  
* El sistema ajusta automáticamente si se salta sesiones o cambia orden

---

### **2.10 CUADERNO DIGITAL (Export MD)**

#### **Generado automáticamente post-sesión:**

**Archivo: `exports/session_logs/2025-10-12_python_recursion.md`**

\# Sesión de Python \- 12 de Octubre 2025

\#\# 📋 Metadata  
\- \*\*Disciplina\*\*: Python  
\- \*\*Duración\*\*: 90 minutos (completa)  
\- \*\*Conceptos cubiertos\*\*: Recursión, Casos base  
\- \*\*Materiales usados\*\*:   
  \- Video: "Python Recursion Explained" (15:30-22:00)  
  \- Manual Python, páginas 45-48

\---

\#\# 🎯 Objetivos de la Sesión  
\- \[x\] Comprender qué es recursión y cuándo usarla  
\- \[x\] Identificar componentes de una función recursiva  
\- \[x\] Implementar soluciones recursivas simples

\---

\#\# 📚 Contenido Estudiado

\#\#\# Recursión  
\*\*Definición\*\*: Una función que se llama a sí misma para resolver subproblemas más pequeños.

\*\*Componentes esenciales\*\*:  
1\. Caso base: Condición de parada  
2\. Caso recursivo: Llamada a sí misma con input reducido

\*\*Ejemplo clásico\*\*:  
\`\`\`python  
def factorial(n):  
    if n \== 0:  \# Caso base  
        return 1  
    return n \* factorial(n-1)  \# Caso recursivo

### **Casos Base**

\[Contenido...\]

---

## **📝 Mis Notas Durante la Sesión**

**Fase Adquisición**:

* La recursión es como muñecas rusas, cada nivel resuelve una versión más chica  
* IMPORTANTE: Sin caso base \= loop infinito

**Fase Elaboración**:

* Dibujé el call stack del factorial(4)  
* Comparé con versión iterativa: recursión más elegante pero usa más memoria

---

## **✅ Evaluación**

**Resultado**: 4/6 correctas (67%)

**Preguntas falladas**:

1. Pregunta sobre recursión de cola (tail recursion) → Tema para repasar  
2. Ejercicio de depuración de recursión infinita → Necesito más práctica

**Fortalezas**:

* Identifiqué correctamente casos base  
* Implementé factorial sin problemas

**Áreas de mejora**:

* Optimización de recursión  
* Debugging de errores recursivos

---

## **📊 Autoevaluación**

* **Dificultad percibida**: 4/5 (Desafiante)  
* **Confianza**: 3/5 (Entendí bastante)  
* **Carga cognitiva**: 4/5 (Alta pero manejable)

**Análisis de metacognición**:  
 ⚠️ Tu confianza (3/5) está alineada con tu performance (67%). Recomendación: Practicá más ejercicios antes de avanzar a recursión avanzada.

---

## **🔄 Próximos Repasos Programados**

* **13 Oct**: Repaso rápido (15 min)  
* **15 Oct**: Repaso espaciado (15 min)  
* **19 Oct**: Repaso espaciado (15 min)  
* **26 Oct**: Repaso espaciado (15 min)

---

## **🔗 Conexiones Interdisciplinarias Sugeridas**

1. **Recursión ↔️ Inducción Matemática**  
    Ejercicio: Demostrar corrección de Fibonacci recursivo

---

**Sesión completada el 12/10/2025 a las 18:45**

\---

\#\# 3\. DATABASE SCHEMA COMPLETO

\`\`\`sql  
\-- USUARIOS  
CREATE TABLE users (  
    id INTEGER PRIMARY KEY AUTOINCREMENT,  
    username TEXT UNIQUE NOT NULL,  
    email TEXT,  
    created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP  
);

\-- DISCIPLINAS  
CREATE TABLE disciplines (  
    id INTEGER PRIMARY KEY AUTOINCREMENT,  
    user\_id INTEGER NOT NULL,  
    name TEXT NOT NULL,  
    description TEXT,  
    created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,  
    active BOOLEAN DEFAULT 1,  
    FOREIGN KEY (user\_id) REFERENCES users(id)  
);

\-- MATERIALES  
CREATE TABLE materials (  
    id INTEGER PRIMARY KEY AUTOINCREMENT,  
    user\_id INTEGER NOT NULL,  
    discipline\_id INTEGER NOT NULL,  
    title TEXT NOT NULL,  
    source\_type TEXT NOT NULL, \-- 'pdf', 'url', 'youtube', 'text'  
    source\_reference TEXT, \-- file path, URL, video ID  
    upload\_date TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,  
    content\_text TEXT, \-- Extracted full text  
    gemini\_analysis TEXT, \-- JSON string  
    FOREIGN KEY (user\_id) REFERENCES users(id),  
    FOREIGN KEY (discipline\_id) REFERENCES disciplines(id)  
);

\-- CONCEPTOS  
CREATE TABLE concepts (  
    id INTEGER PRIMARY KEY AUTOINCREMENT,  
    material\_id INTEGER,  
    discipline\_id INTEGER NOT NULL,  
    name TEXT NOT NULL,  
    description TEXT,  
    difficulty INTEGER, \-- 1-5  
    prerequisites TEXT, \-- JSON array of concept IDs  
    created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,  
    FOREIGN KEY (material\_id) REFERENCES materials(id),  
    FOREIGN KEY (discipline\_id) REFERENCES disciplines(id)  
);

\-- SESIONES  
CREATE TABLE sessions (  
    id INTEGER PRIMARY KEY AUTOINCREMENT,  
    user\_id INTEGER NOT NULL,  
    discipline\_id INTEGER NOT NULL,  
    planned\_duration INTEGER, \-- minutos  
    actual\_duration INTEGER, \-- minutos reales  
    session\_plan TEXT, \-- JSON del plan generado por Gemini  
    session\_type TEXT DEFAULT 'regular', \-- 'regular', 'spaced\_repetition', 'interdisciplinary'  
    status TEXT DEFAULT 'planned', \-- 'planned', 'in\_progress', 'completed', 'interrupted'  
    start\_time TIMESTAMP,  
    end\_time TIMESTAMP,  
    context\_location TEXT, \-- opcional  
    context\_energy\_level INTEGER, \-- 1-5, opcional  
    notes TEXT, \-- Notas libres durante sesión  
    FOREIGN KEY (user\_id) REFERENCES users(id),  
    FOREIGN KEY (discipline\_id) REFERENCES disciplines(id)  
);

\-- RELACIÓN SESIÓN-CONCEPTOS  
CREATE TABLE session\_concepts (  
    id INTEGER PRIMARY KEY AUTOINCREMENT,  
    session\_id INTEGER NOT NULL,  
    concept\_id INTEGER NOT NULL,  
    is\_new BOOLEAN, \-- True si es primera vez, False si es repaso  
    phase TEXT, \-- 'acquisition', 'elaboration', 'review', etc.  
    FOREIGN KEY (session\_id) REFERENCES sessions  
   FOREIGN KEY (concept\_id) REFERENCES concepts(id)  
);

\-- EVALUACIONES  
CREATE TABLE evaluations (  
    id INTEGER PRIMARY KEY AUTOINCREMENT,  
    session\_id INTEGER NOT NULL,  
    concept\_id INTEGER NOT NULL,  
    question\_type TEXT, \-- 'multiple\_choice', 'code\_writing', 'explain\_concept'  
    question\_text TEXT NOT NULL,  
    correct\_answer TEXT,  
    user\_answer TEXT,  
    is\_correct BOOLEAN,  
    response\_time\_seconds INTEGER,  
    created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,  
    FOREIGN KEY (session\_id) REFERENCES sessions(id),  
    FOREIGN KEY (concept\_id) REFERENCES concepts(id)  
);

\-- RATINGS POST-SESIÓN  
CREATE TABLE session\_ratings (  
    id INTEGER PRIMARY KEY AUTOINCREMENT,  
    session\_id INTEGER NOT NULL UNIQUE,  
    difficulty\_rating INTEGER, \-- 1-5  
    confidence\_rating INTEGER, \-- 1-5  
    cognitive\_load\_rating INTEGER, \-- 1-5  
    free\_notes TEXT,  
    created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,  
    FOREIGN KEY (session\_id) REFERENCES sessions(id)  
);

\-- TAREAS DE REPASO (Spaced Repetition)  
CREATE TABLE review\_tasks (  
    id INTEGER PRIMARY KEY AUTOINCREMENT,  
    concept\_id INTEGER NOT NULL,  
    due\_date DATE NOT NULL,  
    duration\_minutes INTEGER DEFAULT 15,  
    review\_type TEXT DEFAULT 'spaced\_repetition',  
    status TEXT DEFAULT 'pending', \-- 'pending', 'completed', 'skipped'  
    completed\_session\_id INTEGER, \-- ID de sesión donde se completó  
    created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,  
    FOREIGN KEY (concept\_id) REFERENCES concepts(id),  
    FOREIGN KEY (completed\_session\_id) REFERENCES sessions(id)  
);

\-- LOG DE PAUSAS Y EVENTOS  
CREATE TABLE session\_events (  
    id INTEGER PRIMARY KEY AUTOINCREMENT,  
    session\_id INTEGER NOT NULL,  
    event\_type TEXT, \-- 'pause', 'resume', 'phase\_completed', 'interrupted'  
    phase\_name TEXT,  
    timestamp TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,  
    notes TEXT,  
    FOREIGN KEY (session\_id) REFERENCES sessions(id)  
);

\-- ROADMAPS  
CREATE TABLE roadmaps (  
    id INTEGER PRIMARY KEY AUTOINCREMENT,  
    user\_id INTEGER NOT NULL,  
    discipline\_id INTEGER NOT NULL,  
    title TEXT NOT NULL,  
    description TEXT,  
    duration\_weeks INTEGER,  
    sessions\_per\_week INTEGER,  
    roadmap\_data TEXT, \-- JSON con estructura completa del roadmap  
    status TEXT DEFAULT 'active', \-- 'active', 'completed', 'paused'  
    created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,  
    FOREIGN KEY (user\_id) REFERENCES users(id),  
    FOREIGN KEY (discipline\_id) REFERENCES disciplines(id)  
);

\-- SUGERENCIAS DE INTERLEAVING INTERDISCIPLINARIO  
CREATE TABLE interdisciplinary\_suggestions (  
    id INTEGER PRIMARY KEY AUTOINCREMENT,  
    user\_id INTEGER NOT NULL,  
    discipline\_a\_id INTEGER NOT NULL,  
    discipline\_b\_id INTEGER NOT NULL,  
    concept\_a\_id INTEGER NOT NULL,  
    concept\_b\_id INTEGER NOT NULL,  
    connection\_explanation TEXT,  
    exercise\_description TEXT,  
    suggested\_materials TEXT, \-- JSON  
    status TEXT DEFAULT 'pending', \-- 'pending', 'added\_to\_session', 'completed', 'dismissed'  
    created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,  
    FOREIGN KEY (user\_id) REFERENCES users(id),  
    FOREIGN KEY (discipline\_a\_id) REFERENCES disciplines(id),  
    FOREIGN KEY (discipline\_b\_id) REFERENCES disciplines(id),  
    FOREIGN KEY (concept\_a\_id) REFERENCES concepts(id),  
    FOREIGN KEY (concept\_b\_id) REFERENCES concepts(id)  
);

\-- ÍNDICES para optimizar queries frecuentes  
CREATE INDEX idx\_sessions\_user\_id ON sessions(user\_id);  
CREATE INDEX idx\_sessions\_discipline\_id ON sessions(discipline\_id);  
CREATE INDEX idx\_sessions\_status ON sessions(status);  
CREATE INDEX idx\_review\_tasks\_due\_date ON review\_tasks(due\_date);  
CREATE INDEX idx\_review\_tasks\_status ON review\_tasks(status);  
CREATE INDEX idx\_concepts\_discipline\_id ON concepts(discipline\_id);  
CREATE INDEX idx\_evaluations\_session\_id ON evaluations(session\_id);  
CREATE INDEX idx\_evaluations\_concept\_id ON evaluations(concept\_id);

---

## **4\. FLUJOS DE USUARIO PRINCIPALES**

### **FLUJO 1: Primera Vez \- Setup Inicial**

1\. Usuario accede a la app → Registro/Login  
2\. Dashboard vacío con mensaje: "¡Empecemos\! Agregá tu primera disciplina"  
3\. \[+ Nueva Disciplina\] → Modal:  
   \- Nombre: "Python"  
   \- Descripción opcional  
   \- \[Guardar\]  
4\. Redirige a: "Ahora agregá material de estudio"  
5\. Upload de primer material (PDF/URL/YouTube)  
6\. Gemini analiza → Muestra conceptos detectados  
7\. Usuario confirma → Material guardado  
8\. Dashboard actualizado: "Python \- 15 conceptos disponibles"  
9\. \[Iniciar Primera Sesión\] →

### **FLUJO 2: Sesión de Estudio Típica**

1\. Usuario en Dashboard  
2\. Ve disciplinas con status:  
   \- Python: 3 repasos pendientes hoy  
   \- Matemática: Última sesión hace 5 días  
   \- Clarinete: Al día  
3\. Click en "Python" →   
4\. Pantalla: "Iniciar Sesión de Python"  
   \- Duración: \[90\] minutos  
   \- Contexto (opcional): Biblioteca, Energía: 4/5  
   \- \[Generar Sesión\]  
5\. Gemini procesa (loading 5-10 seg)  
6\. Muestra plan sugerido:  
   \- 2 conceptos nuevos  
   \- 3 repasos programados  
   \- Estructura de fases  
7\. Usuario revisa, ajusta si necesario  
8\. \[Iniciar Sesión\] →  
9\. Timer arranca en Fase 1: Adquisición  
   \- Muestra actividades  
   \- Usuario hace checkboxes mientras estudia  
   \- Toma notas en textarea  
10\. Alarma suena al terminar fase  
    \- Modal: "Fase Adquisición completada. ¿Iniciar Pausa?"  
    \- \[Sí\] → Timer resetea a 5 min  
11\. ... repite para todas las fases  
12\. Al llegar a fase "Active Recall" → Evaluación automática  
13\. Usuario responde quiz (5-6 preguntas)  
14\. Resultados: 5/6 correctas (83%)  
15\. Rating post-sesión:  
    \- Dificultad: 3/5  
    \- Confianza: 4/5  
    \- Carga: 3/5  
    \- Notas: "Me costó el ejercicio 4 pero lo entendí después"  
16\. \[Guardar y Finalizar\]  
17\. Pantalla de cierre:  
    \- "¡Excelente trabajo\!"  
    \- "Próximo repaso programado: mañana a las 10am"  
    \- \[Ver Cuaderno Digital\] → Descarga MD  
    \- \[🔗 Buscar Conexiones Interdisciplinarias\]  
18\. Si click en buscar conexiones:  
    \- Gemini genera 2 sugerencias  
    \- Usuario puede agregarlas a roadmap o ignorar  
19\. Vuelve a Dashboard

### **FLUJO 3: Repaso Espaciado (Micro-sesión)**

1\. Dashboard muestra notificación: "🔔 1 repaso pendiente hoy"  
2\. Click en notificación →  
3\. Pantalla simplificada:  
   "Repaso de: Recursión (Python)  
   Última vez visto: Hace 7 días  
   Score anterior: 67%  
   Duración: 15 minutos"  
4\. \[Iniciar Repaso Rápido\]  
5\. Solo evaluación:  
   \- 5 flashcards (swipe para girar)  
   \- 2 preguntas de aplicación  
6\. Resultados: 6/7 correctas (86%)  
7\. Sistema evalúa:  
   \- Mejora vs sesión anterior ✓  
   \- Próximo repaso: en 14 días  
8\. Mensaje: "¡Mejoraste\! La consolidación está funcionando"  
9\. \[Finalizar\] → Vuelve a dashboard

### **FLUJO 4: Construcción de Roadmap**

1\. Usuario en Dashboard  
2\. Click en disciplina "Python"  
3\. \[Ver Roadmap\]  
4\. Si no existe roadmap:  
   "No tenés un roadmap definido aún. ¿Querés crear uno?"  
   \[Crear Roadmap con IA\]  
5\. Chat interface con Gemini:  
   User: "Quiero prepararme para análisis de datos en 3 meses"  
   Gemini: "¿Cuántas sesiones por semana...?" \[preguntas\]  
   User: \[responde\]  
   Gemini: \[Genera roadmap estructurado\]  
6\. Usuario revisa roadmap propuesto  
7\. Puede editar:  
   \- Agregar/quitar fases  
   \- Cambiar orden de temas  
   \- Ajustar duración  
8\. \[Confirmar Roadmap\]  
9\. Sistema crea sesiones "pre-planeadas" en calendario  
10\. Usuario puede iniciar cualquier sesión cuando quiera  
11\. Dashboard ahora muestra progreso:  
    "Python Roadmap: Fase 1/4 \- 40% completado"

### **FLUJO 5: Pausa/Interrupción de Sesión**

Escenario A: Pausa normal  
1\. Usuario en mitad de sesión  
2\. Click \[⏸️ Pausar\]  
3\. Timer se detiene  
4\. Registro en DB: session\_events → 'pause'  
5\. Cuando quiera: \[▶️ Continuar\]  
6\. Timer reanuda desde donde quedó

Escenario B: Interrupción definitiva  
1\. Usuario en mitad de sesión  
2\. Click \[⏹️ Finalizar Anticipadamente\]  
3\. Modal de confirmación:  
   "¿Estás seguro? La sesión quedará incompleta.  
   ¿Querés reagendar el contenido restante?"  
   \[Sí, reagendar\] \[No, solo guardar progreso\] \[Cancelar\]  
4\. Si elige "reagendar":  
   \- Conceptos no vistos → Pasan a próxima sesión  
   \- Evaluación pendiente → Se agenda como repaso  
5\. Se registra en DB: status='interrupted', actual\_duration=X  
6\. Analytics lo tiene en cuenta (no penaliza métricas)

---

## **5\. COMPONENTES TÉCNICOS DETALLADOS**

### **5.1 Content Processor (services/content\_processor.py)**

import PyPDF2  
import yt\_dlp  
import requests  
from bs4 import BeautifulSoup  
from models.llm\_interface import GeminiClient

class ContentProcessor:  
    def \_\_init\_\_(self):  
        self.gemini \= GeminiClient()  
      
    def process\_pdf(self, file\_path):  
        """Extrae texto de PDF"""  
        with open(file\_path, 'rb') as file:  
            reader \= PyPDF2.PdfReader(file)  
            text \= ""  
            for page in reader.pages:  
                text \+= page.extract\_text()  
        return text  
      
    def process\_youtube(self, video\_url):  
        """Extrae transcripción de YouTube"""  
        ydl\_opts \= {  
            'writesubtitles': True,  
            'writeautomaticsub': True,  
            'skip\_download': True,  
        }  
        with yt\_dlp.YoutubeDL(ydl\_opts) as ydl:  
            info \= ydl.extract\_info(video\_url, download=False)  
            \# Procesar subtítulos...  
            transcript \= self.\_extract\_transcript(info)  
        return transcript  
      
    def process\_webpage(self, url):  
        """Extrae contenido de página web"""  
        response \= requests.get(url)  
        soup \= BeautifulSoup(response.content, 'html.parser')  
          
        \# Remover scripts, styles, etc.  
        for script in soup(\["script", "style"\]):  
            script.decompose()  
          
        text \= soup.get\_text()  
        \# Limpiar texto...  
        return text  
      
    def analyze\_with\_gemini(self, text, discipline\_name):  
        """Envía a Gemini para análisis"""  
        prompt \= f"""  
        Analiza el siguiente material educativo de {discipline\_name}.  
          
        Texto:  
        {text\[:15000\]}  \# Limitar por tokens  
          
        Genera un análisis estructurado en JSON con:  
        1\. concepts: Lista de conceptos clave (máx 50), cada uno con:  
           \- name: nombre del concepto  
           \- description: breve descripción (1-2 líneas)  
           \- difficulty: nivel 1-5  
           \- prerequisites: lista de IDs de conceptos previos necesarios  
           \- reference: sección del material (página, timestamp, etc.)  
          
        2\. summary: resumen ejecutivo del material (200 palabras)  
          
        3\. suggested\_learning\_path: orden sugerido para estudiar los conceptos  
        """  
          
        response \= self.gemini.generate(prompt)  
        return response  \# JSON estructurado

### **5.2 Session Planner (services/session\_planner.py)**

from datetime import datetime, timedelta  
from models.database import Database  
from models.llm\_interface import GeminiClient

class SessionPlanner:  
    def \_\_init\_\_(self):  
        self.db \= Database()  
        self.gemini \= GeminiClient()  
      
    def generate\_session(self, user\_id, discipline\_id, duration\_minutes, context=None):  
        """Genera plan de sesión personalizado"""  
          
        \# 1\. Obtener contexto del usuario  
        discipline \= self.db.get\_discipline(discipline\_id)  
        available\_concepts \= self.db.get\_concepts\_by\_discipline(discipline\_id)  
        covered\_concepts \= self.db.get\_covered\_concepts(user\_id, discipline\_id)  
        recent\_scores \= self.db.get\_recent\_evaluation\_scores(user\_id, discipline\_id, limit=10)  
        due\_reviews \= self.db.get\_due\_reviews(user\_id, discipline\_id, date=datetime.now())  
          
        \# 2\. Calcular estructura de fases según duración  
        phase\_structure \= self.\_calculate\_phase\_structure(duration\_minutes)  
          
        \# 3\. Construir prompt para Gemini  
        prompt \= self.\_build\_session\_prompt(  
            discipline\_name=discipline\['name'\],  
            duration=duration\_minutes,  
            available\_concepts=available\_concepts,  
            covered\_concepts=covered\_concepts,  
            recent\_scores=recent\_scores,  
            due\_reviews=due\_reviews,  
            phase\_structure=phase\_structure,  
            context=context  
        )  
          
        \# 4\. Generar con Gemini  
        session\_plan \= self.gemini.generate\_structured(  
            prompt=prompt,  
            response\_schema={  
                "type": "object",  
                "properties": {  
                    "new\_concepts": {"type": "array"},  
                    "review\_concepts": {"type": "array"},  
                    "phases": {"type": "array"},  
                    "evaluation": {"type": "object"},  
                    "interdisciplinary\_opportunity": {"type": "object"}  
                }  
            }  
        )  
          
        \# 5\. Validar y ajustar  
        validated\_plan \= self.\_validate\_plan(session\_plan, duration\_minutes)  
          
        return validated\_plan  
      
    def \_calculate\_phase\_structure(self, duration\_minutes):  
        """Calcula duración de cada fase según total"""  
        if duration\_minutes \== 90:  
            return \[  
                {"name": "Adquisición", "duration": 25},  
                {"name": "Pausa", "duration": 5},  
                {"name": "Elaboración", "duration": 20},  
                {"name": "Pausa", "duration": 5},  
                {"name": "Active Recall", "duration": 15},  
                {"name": "Pausa Consolidativa", "duration": 10},  
                {"name": "Interleaving", "duration": 10}  
            \]  
        elif duration\_minutes \== 60:  
            return \[  
                {"name": "Adquisición", "duration": 20},  
                {"name": "Pausa", "duration": 5},  
                {"name": "Elaboración", "duration": 15},  
                {"name": "Active Recall", "duration": 15},  
                {"name": "Pausa Consolidativa", "duration": 5}  
            \]  
        elif duration\_minutes \== 30:  
            \# Micro-sesión: solo repaso  
            return \[  
                {"name": "Repaso Rápido", "duration": 15},  
                {"name": "Evaluación", "duration": 15}  
            \]  
        else:  
            \# Duración personalizada: calcular proporcionalmente  
            return self.\_calculate\_proportional\_phases(duration\_minutes)  
      
    def schedule\_spaced\_repetition(self, session\_id, concepts):  
        """Agenda repasos automáticos después de una sesión"""  
        session \= self.db.get\_session(session\_id)  
        base\_date \= session\['end\_time'\]  
          
        intervals \= \[1, 3, 7, 14, 30\]  \# días  
          
        for concept in concepts:  
            for interval in intervals:  
                review\_date \= base\_date \+ timedelta(days=interval)  
                  
                self.db.insert\_review\_task({  
                    'concept\_id': concept\['id'\],  
                    'due\_date': review\_date,  
                    'duration\_minutes': 15,  
                    'review\_type': 'spaced\_repetition',  
                    'status': 'pending'  
                })  
      
    def \_build\_session\_prompt(self, \*\*kwargs):  
        """Construye prompt detallado para Gemini"""  
        \# ... (implementación del prompt que vimos antes)  
        pass

### **5.3 Evaluation Generator (services/evaluation\_generator.py)**

from models.llm\_interface import GeminiClient

class EvaluationGenerator:  
    def \_\_init\_\_(self):  
        self.gemini \= GeminiClient()  
      
    def generate\_evaluation(self, concepts, difficulty\_target=None):  
        """Genera evaluación adaptada a los conceptos"""  
          
        prompt \= f"""  
        Genera una evaluación de active recall para los siguientes conceptos:  
          
        {self.\_format\_concepts\_for\_prompt(concepts)}  
          
        REQUISITOS CRÍTICOS:  
        1\. Las preguntas DEBEN forzar recuperación activa, no reconocimiento simple  
        2\. Usar distractores plausibles en multiple choice  
        3\. Incluir preguntas de aplicación, no solo definiciones  
        4\. Variar niveles de dificultad  
          
        FORMATO JSON:  
        {{  
            "questions": \[  
                {{  
                    "id": 1,  
                    "type": "multiple\_choice",  
                    "concept\_id": X,  
                    "question\_text": "...",  
                    "options": \["A", "B", "C", "D"\],  
                    "correct\_answer": "B",  
                    "difficulty": 3,  
                    "explanation": "Por qué B es correcta..."  
                }},  
                {{  
                    "id": 2,  
                    "type": "code\_writing",  
                    "concept\_id": Y,  
                    "question\_text": "...",  
                    "test\_cases": \[...\],  
                    "difficulty": 4  
                }},  
                {{  
                    "id": 3,  
                    "type": "explain\_concept",  
                    "concept\_id": Z,  
                    "question\_text": "Explicá con tus palabras...",  
                    "key\_points": \["punto1", "punto2"\],  
                    "difficulty": 2  
                }}  
            \]  
        }}  
          
        Genera 5-6 preguntas balanceadas.  
        """  
          
        evaluation \= self.gemini.generate\_structured(prompt, response\_schema={...})  
        return evaluation  
      
    def score\_evaluation(self, evaluation\_id, user\_answers):  
        """Calcula score y análisis de la evaluación"""  
        evaluation \= self.db.get\_evaluation(evaluation\_id)  
        questions \= evaluation\['questions'\]  
          
        results \= \[\]  
        for i, question in enumerate(questions):  
            user\_answer \= user\_answers\[i\]  
            is\_correct \= self.\_check\_answer(question, user\_answer)  
              
            results.append({  
                'question\_id': question\['id'\],  
                'is\_correct': is\_correct,  
                'user\_answer': user\_answer,  
                'correct\_answer': question\['correct\_answer'\]  
            })  
              
            \# Guardar en DB  
            self.db.insert\_evaluation\_result({  
                'session\_id': evaluation\['session\_id'\],  
                'concept\_id': question\['concept\_id'\],  
                'question\_type': question\['type'\],  
                'is\_correct': is\_correct,  
                ...  
            })  
          
        total\_score \= sum(1 for r in results if r\['is\_correct'\]) / len(results)  
          
        return {  
            'score': total\_score,  
            'results': results,  
            'analysis': self.\_generate\_score\_analysis(results, questions)  
        }

### **5.4 LLM Interface (models/llm\_interface.py)**

import google.generativeai as genai  
import json  
from config import GEMINI\_API\_KEY

class GeminiClient:  
    def \_\_init\_\_(self):  
        genai.configure(api\_key=GEMINI\_API\_KEY)  
        self.model \= genai.GenerativeModel('gemini-1.5-pro')  
      
    def generate(self, prompt, temperature=0.7):  
        """Generación de texto libre"""  
        response \= self.model.generate\_content(  
            prompt,  
            generation\_config=genai.types.GenerationConfig(  
                temperature=temperature,  
            )  
        )  
        return response.text  
      
    def generate\_structured(self, prompt, response\_schema):  
        """Generación con schema JSON estructurado"""  
        response \= self.model.generate\_content(  
            prompt,  
            generation\_config=genai.types.GenerationConfig(  
                response\_mime\_type="application/json",  
                response\_schema=response\_schema  
            )  
        )  
        return json.loads(response.text)  
      
    def chat(self, messages):  
        """Chat conversacional (para roadmap builder)"""  
        chat \= self.model.start\_chat(history=messages\[:-1\])  
        response \= chat.send\_message(messages\[-1\]\['content'\])  
        return response.text

---

## **6\. FRONTEND \- Estructura de Templates**

### **6.1 Base Template (templates/base.html)**

\<\!DOCTYPE html\>  
\<html lang="es"\>  
\<head\>  
    \<meta charset="UTF-8"\>  
    \<meta name="viewport" content="width=device-width, initial-scale=1.0"\>  
    <title>{% block title %}Synapso{% endblock %}</title>  
      
    \<\!-- Bootstrap 5 CSS \--\>  
    \<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet"\>  
      
    \<\!-- Custom CSS \--\>  
    \<link rel="stylesheet" href="{{ url\_for('static', filename='css/custom.css') }}"\>  
      
    {% block extra\_css %}{% endblock %}  
\</head\>  
\<body\>  
    \<\!-- Navbar \--\>  
    \<nav class="navbar navbar-expand-lg navbar-dark bg-primary"\>  
        \<div class="container-fluid"\>  
            \<a class="navbar-brand" href="/"\>🧠 Synapso\</a\>  
            \<button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="\#navbarNav"\>  
                \<span class="navbar-toggler-icon"\>\</span\>  
            \</button\>  
            \<div class="collapse navbar-collapse" id="navbarNav"\>  
                \<ul class="navbar-nav ms-auto"\>  
                    \<li class="nav-item"\>  
                        \<a class="nav-link" href="{{ url\_for('dashboard') }}"\>Dashboard\</a\>  
                    \</li\>  
                    \<li class="nav-item"\>  
                        \<a class="nav-link" href="{{ url\_for('disciplines') }}"\>Disciplinas\</a\>  
                    \</li\>  
                    \<li class="nav-item"\>  
                        \<a class="nav-link" href="{{ url\_for('upload\_material') }}"\>+ Material\</a\>  
                    \</li\>  
                    \<li class="nav-item"\>  
                        \<a class="nav-link" href="{{ url\_for('analytics') }}"\>Analytics\</a\>  
                    \</li\>  
                \</ul\>  
            \</div\>  
        \</div\>  
    \</nav\>

    \<\!-- Main Content \--\>  
    \<div class="container mt-4"\>  
        {% with messages \= get\_flashed\_messages(with\_categories=true) %}  
            {% if messages %}  
                {% for category, message in messages %}  
                    \<div class="alert alert-{{ category }} alert-dismissible fade show" role="alert"\>  
                        {{ message }}  
                        \<button type="button" class="btn-close" data-bs-dismiss="alert"\>\</button\>  
                    \</div\>  
                {% endfor %}  
            {% endif %}  
        {% endwith %}  
          
        {% block content %}{% endblock %}  
    \</div\>

    \<\!-- Footer \--\>  
    \<footer class="mt-5 py-3 bg-light text-center"\>  
        \<p class="text-muted mb-0"\>Synapso \- Aprendizaje basado en neurociencia\</p\>  
    \</footer\>

    \<\!-- Bootstrap JS \--\>  
    \<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"\>\</script\>  
      
    {% block extra\_js %}{% endblock %}  
\</body\>  
\</html\>

### **6.2 Session Active \- Timer JS (static/js/timer.js)**

class SessionTimer {  
    constructor(phases) {  
        this.phases \= phases;  
        this.currentPhaseIndex \= 0;  
        this.timeRemaining \= phases\[0\].duration \* 60; // segundos  
        this.isRunning \= false;  
        this.isPaused \= false;  
        this.interval \= null;  
          
        this.timerDisplay \= document.getElementById('timer-display');  
        this.phaseDisplay \= document.getElementById('phase-display');  
        this.playBtn \= document.getElementById('play-btn');  
        this.pauseBtn \= document.getElementById('pause-btn');  
        this.stopBtn \= document.getElementById('stop-btn');  
        this.alarmToggle \= document.getElementById('alarm-toggle');  
          
        this.alarmSound \= new Audio('/static/audio/phase\_alert.mp3');  
        this.alarmEnabled \= true;  
          
        this.initEventListeners();  
        this.updateDisplay();  
    }  
      
    initEventListeners() {  
        this.playBtn.addEventListener('click', () \=\> this.start());  
        this.pauseBtn.addEventListener('click', () \=\> this.pause());  
        this.stopBtn.addEventListener('click', () \=\> this.stop());  
        this.alarmToggle.addEventListener('change', (e) \=\> {  
            this.alarmEnabled \= e.target.checked;  
        });  
    }  
      
    start() {  
        if (\!this.isRunning) {  
            this.isRunning \= true;  
            this.isPaused \= false;  
            this.interval \= setInterval(() \=\> this.tick(), 1000);  
            this.playBtn.disabled \= true;  
            this.pauseBtn.disabled \= false;  
              
            // Registrar evento en backend  
            this.logEvent('resume');  
        }  
    }  
      
    pause() {  
        if (this.isRunning) {  
            this.isRunning \= false;  
            this.isPaused \= true;  
            clearInterval(this.interval);  
            this.playBtn.disabled \= false;  
            this.pauseBtn.disabled \= true;  
              
            // Registrar pausa en backend  
            this.logEvent('pause');  
        }  
    }  
      
    stop() {  
        if (confirm('¿Estás seguro que querés finalizar la sesión anticipadamente?')) {  
            this.isRunning \= false;  
            clearInterval(this.interval);  
              
            // Mostrar modal de confirmación con opciones  
            this.showStopModal();  
        }  
    }  
      
    tick() {  
        this.timeRemaining--;  
          
        if (this.timeRemaining \<= 0\) {  
            this.phaseCompleted();  
        }  
          
        this.updateDisplay();  
    }  
      
    phaseCompleted() {  
        clearInterval(this.interval);  
        this.isRunning \= false;  
          
        // Tocar alarma si está habilitada  
        if (this.alarmEnabled) {  
            this.alarmSound.play();  
        }  
          
        // Registrar fase completada  
        this.logEvent('phase\_completed', this.phases\[this.currentPhaseIndex\].name);  
          
        // Mostrar modal de confirmación  
        this.showPhaseCompletionModal();  
    }  
      
    nextPhase() {  
        this.currentPhaseIndex++;  
          
        if (this.currentPhaseIndex \>= this.phases.length) {  
            // Sesión completada  
            window.location.href \= '/evaluation/' \+ sessionId;  
        } else {  
            this.timeRemaining \= this.phases\[this.currentPhaseIndex\].duration \* 60;  
            this.updateDisplay();  
            this.start();  
        }  
    }  
      
    updateDisplay() {  
        const minutes \= Math.floor(this.timeRemaining / 60);  
        const seconds \= this.timeRemaining % 60;  
        this.timerDisplay.textContent \= \`${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}\`;  
          
        const currentPhase \= this.phases\[this.currentPhaseIndex\];  
        this.phaseDisplay.textContent \= \`Fase ${this.currentPhaseIndex \+ 1}/${this.phases.length}: ${currentPhase.name}\`;  
    }  
      
    showPhaseCompletionModal() {  
        const modal \= new bootstrap.Modal(document.getElementById('phase-complete-modal'));  
        const phaseName \= this.phases\[this.currentPhaseIndex\].name;  
        document.getElementById('completed-phase-name').textContent \= phaseName;  
        modal.show();  
          
        document.getElementById('next-phase-btn').onclick \= () \=\> {  
            modal.hide();  
            this.nextPhase();  
        };  
    }  
      
    showStopModal() {  
        const modal \= new bootstrap.Modal(document.getElementById('stop-session-modal'));  
        modal.show();  
          
        document.getElementById('reschedule-btn').onclick \= () \=\> {  
            this.stopSession(true);  
        };  
          
        document.getElementById('save-progress-btn').onclick \= () \=\> {  
            this.stopSession(false);  
        };  
    }  
      
    async logEvent(eventType, notes \= null) {  
        await fetch('/api/session/log\_event', {  
            method: 'POST',  
            headers: {'Content-Type': 'application/json'},  
            body: JSON.stringify({  
                session\_id: sessionId,  
                event\_type: eventType,  
                phase\_name: this.phases\[this.currentPhaseIndex\].name,  
                notes: notes  
            })  
        });  
    }  
      
    async stopSession(reschedule) {  
        await fetch('/api/session/stop', {  
            method: 'POST',  
            headers: {'Content-Type': 'application/json'},  
            body: JSON.stringify({  
                session\_id: sessionId,  
                reschedule: reschedule,  
                current\_phase: this.

               current\_phase: this.currentPhaseIndex,  
                time\_completed: this.calculateCompletedTime()  
            })  
        });  
          
        window.location.href \= '/dashboard';  
    }  
      
    calculateCompletedTime() {  
        let totalCompleted \= 0;  
        for (let i \= 0; i \< this.currentPhaseIndex; i++) {  
            totalCompleted \+= this.phases\[i\].duration;  
        }  
        return totalCompleted;  
    }  
}

// Inicializar cuando el DOM esté listo  
document.addEventListener('DOMContentLoaded', () \=\> {  
    // phases viene del template como variable global  
    const timer \= new SessionTimer(phases);  
});

---

## **7\. RUTAS FLASK PRINCIPALES (app.py)**

from flask import Flask, render\_template, request, jsonify, redirect, url\_for, flash, send\_file  
from werkzeug.utils import secure\_filename  
import os  
from datetime import datetime  
import json

from models.database import Database  
from services.content\_processor import ContentProcessor  
from services.session\_planner import SessionPlanner  
from services.evaluation\_generator import EvaluationGenerator  
from services.analytics import Analytics

app \= Flask(\_\_name\_\_)  
app.config\['SECRET\_KEY'\] \= 'your-secret-key-here'  
app.config\['UPLOAD\_FOLDER'\] \= 'uploads/'  
app.config\['MAX\_CONTENT\_LENGTH'\] \= 50 \* 1024 \* 1024  \# 50MB max

db \= Database()  
content\_processor \= ContentProcessor()  
session\_planner \= SessionPlanner()  
eval\_generator \= EvaluationGenerator()  
analytics \= Analytics()

\# \==================== RUTAS PRINCIPALES \====================

@app.route('/')  
def index():  
    """Landing page o redirect a dashboard si está autenticado"""  
    \# TODO: Implementar autenticación  
    user\_id \= 1  \# Hardcoded por ahora  
    return redirect(url\_for('dashboard'))

@app.route('/dashboard')  
def dashboard():  
    """Dashboard principal con resumen de todo"""  
    user\_id \= 1  
      
    \# Obtener datos para el dashboard  
    disciplines \= db.get\_user\_disciplines(user\_id)  
    pending\_reviews \= db.get\_pending\_reviews\_count(user\_id)  
    recent\_sessions \= db.get\_recent\_sessions(user\_id, limit=5)  
    weekly\_stats \= analytics.get\_weekly\_stats(user\_id)  
      
    return render\_template('dashboard.html',  
                         disciplines=disciplines,  
                         pending\_reviews=pending\_reviews,  
                         recent\_sessions=recent\_sessions,  
                         weekly\_stats=weekly\_stats)

@app.route('/disciplines')  
def disciplines():  
    """Lista de disciplinas del usuario"""  
    user\_id \= 1  
    disciplines \= db.get\_user\_disciplines(user\_id, include\_stats=True)  
    return render\_template('disciplines.html', disciplines=disciplines)

@app.route('/discipline/new', methods=\['GET', 'POST'\])  
def new\_discipline():  
    """Crear nueva disciplina"""  
    if request.method \== 'POST':  
        user\_id \= 1  
        name \= request.form.get('name')  
        description \= request.form.get('description', '')  
          
        discipline\_id \= db.create\_discipline(user\_id, name, description)  
        flash(f'Disciplina "{name}" creada exitosamente', 'success')  
        return redirect(url\_for('upload\_material', discipline\_id=discipline\_id))  
      
    return render\_template('new\_discipline.html')

\# \==================== UPLOAD DE MATERIAL \====================

@app.route('/upload', methods=\['GET', 'POST'\])  
def upload\_material():  
    """Upload y procesamiento de material"""  
    user\_id \= 1  
      
    if request.method \== 'GET':  
        disciplines \= db.get\_user\_disciplines(user\_id)  
        discipline\_id \= request.args.get('discipline\_id')  
        return render\_template('upload\_material.html',   
                             disciplines=disciplines,  
                             selected\_discipline=discipline\_id)  
      
    \# POST: Procesar upload  
    discipline\_id \= request.form.get('discipline\_id')  
    source\_type \= request.form.get('source\_type')  
      
    try:  
        if source\_type \== 'pdf':  
            file \= request.files\['file'\]  
            filename \= secure\_filename(file.filename)  
            filepath \= os.path.join(app.config\['UPLOAD\_FOLDER'\], filename)  
            file.save(filepath)  
              
            \# Extraer texto  
            text \= content\_processor.process\_pdf(filepath)  
            source\_reference \= filepath  
            title \= filename  
              
        elif source\_type \== 'youtube':  
            url \= request.form.get('url')  
            text \= content\_processor.process\_youtube(url)  
            source\_reference \= url  
            title \= content\_processor.get\_video\_title(url)  
              
        elif source\_type \== 'url':  
            url \= request.form.get('url')  
            text \= content\_processor.process\_webpage(url)  
            source\_reference \= url  
            title \= content\_processor.extract\_page\_title(url)  
              
        elif source\_type \== 'text':  
            text \= request.form.get('text\_content')  
            title \= request.form.get('title')  
            source\_reference \= None  
          
        \# Análisis con Gemini  
        discipline \= db.get\_discipline(discipline\_id)  
        analysis \= content\_processor.analyze\_with\_gemini(text, discipline\['name'\])  
          
        \# Mostrar preview para confirmación  
        return render\_template('material\_preview.html',  
                             title=title,  
                             source\_type=source\_type,  
                             source\_reference=source\_reference,  
                             text\_preview=text\[:500\],  
                             analysis=analysis,  
                             discipline\_id=discipline\_id)  
      
    except Exception as e:  
        flash(f'Error procesando material: {str(e)}', 'error')  
        return redirect(url\_for('upload\_material'))

@app.route('/material/confirm', methods=\['POST'\])  
def confirm\_material():  
    """Confirmar y guardar material analizado"""  
    user\_id \= 1  
      
    \# Recibir datos del preview  
    data \= request.json  
      
    \# Guardar material en DB  
    material\_id \= db.insert\_material({  
        'user\_id': user\_id,  
        'discipline\_id': data\['discipline\_id'\],  
        'title': data\['title'\],  
        'source\_type': data\['source\_type'\],  
        'source\_reference': data\['source\_reference'\],  
        'content\_text': data\['text'\],  
        'gemini\_analysis': json.dumps(data\['analysis'\])  
    })  
      
    \# Guardar conceptos extraídos  
    for concept in data\['analysis'\]\['concepts'\]:  
        db.insert\_concept({  
            'material\_id': material\_id,  
            'discipline\_id': data\['discipline\_id'\],  
            'name': concept\['name'\],  
            'description': concept\['description'\],  
            'difficulty': concept\['difficulty'\],  
            'prerequisites': json.dumps(concept.get('prerequisites', \[\]))  
        })  
      
    flash(f'Material "{data\["title"\]}" agregado exitosamente', 'success')  
    return jsonify({'success': True, 'redirect': url\_for('disciplines')})

\# \==================== SESIONES \====================

@app.route('/session/start/\<int:discipline\_id\>')  
def start\_session(discipline\_id):  
    """Configuración pre-sesión"""  
    user\_id \= 1  
    discipline \= db.get\_discipline(discipline\_id)  
    pending\_reviews \= db.get\_due\_reviews(user\_id, discipline\_id, datetime.now())  
      
    return render\_template('start\_session.html',  
                         discipline=discipline,  
                         pending\_reviews\_count=len(pending\_reviews),  
                         default\_duration=90)

@app.route('/session/generate', methods=\['POST'\])  
def generate\_session():  
    """Generar plan de sesión con Gemini"""  
    user\_id \= 1  
    data \= request.json  
      
    discipline\_id \= data\['discipline\_id'\]  
    duration \= data\['duration'\]  
    context \= data.get('context', {})  
      
    \# Generar plan  
    session\_plan \= session\_planner.generate\_session(  
        user\_id=user\_id,  
        discipline\_id=discipline\_id,  
        duration\_minutes=duration,  
        context=context  
    )  
      
    \# Guardar sesión como 'planned'  
    session\_id \= db.insert\_session({  
        'user\_id': user\_id,  
        'discipline\_id': discipline\_id,  
        'planned\_duration': duration,  
        'session\_plan': json.dumps(session\_plan),  
        'status': 'planned',  
        'context\_location': context.get('location'),  
        'context\_energy\_level': context.get('energy\_level')  
    })  
      
    return jsonify({  
        'success': True,  
        'session\_id': session\_id,  
        'session\_plan': session\_plan  
    })

@app.route('/session/edit/\<int:session\_id\>', methods=\['GET', 'POST'\])  
def edit\_session(session\_id):  
    """Editar plan de sesión antes de iniciar"""  
    user\_id \= 1  
      
    if request.method \== 'GET':  
        session \= db.get\_session(session\_id)  
        session\_plan \= json.loads(session\['session\_plan'\])  
          
        return render\_template('edit\_session.html',  
                             session=session,  
                             session\_plan=session\_plan)  
      
    \# POST: Guardar cambios  
    updated\_plan \= request.json\['session\_plan'\]  
    db.update\_session(session\_id, {  
        'session\_plan': json.dumps(updated\_plan)  
    })  
      
    return jsonify({'success': True})

@app.route('/session/active/\<int:session\_id\>')  
def session\_active(session\_id):  
    """Sesión en curso con timer"""  
    user\_id \= 1  
    session \= db.get\_session(session\_id)  
    session\_plan \= json.loads(session\['session\_plan'\])  
      
    \# Marcar como 'in\_progress' y registrar start\_time  
    db.update\_session(session\_id, {  
        'status': 'in\_progress',  
        'start\_time': datetime.now()  
    })  
      
    \# Obtener referencias a materiales  
    concepts \= session\_plan\['new\_concepts'\] \+ session\_plan\['review\_concepts'\]  
    materials \= db.get\_materials\_for\_concepts(\[c\['id'\] for c in concepts\])  
      
    return render\_template('session\_active.html',  
                         session=session,  
                         session\_plan=session\_plan,  
                         materials=materials)

@app.route('/api/session/log\_event', methods=\['POST'\])  
def log\_session\_event():  
    """Registrar evento de sesión (pausa, resume, etc)"""  
    data \= request.json  
      
    db.insert\_session\_event({  
        'session\_id': data\['session\_id'\],  
        'event\_type': data\['event\_type'\],  
        'phase\_name': data.get('phase\_name'),  
        'notes': data.get('notes')  
    })  
      
    return jsonify({'success': True})

@app.route('/api/session/stop', methods=\['POST'\])  
def stop\_session():  
    """Finalizar sesión anticipadamente"""  
    data \= request.json  
    session\_id \= data\['session\_id'\]  
    reschedule \= data\['reschedule'\]  
      
    \# Actualizar sesión  
    db.update\_session(session\_id, {  
        'status': 'interrupted',  
        'end\_time': datetime.now(),  
        'actual\_duration': data\['time\_completed'\]  
    })  
      
    \# Si hay que reagendar contenido  
    if reschedule:  
        session \= db.get\_session(session\_id)  
        session\_plan \= json.loads(session\['session\_plan'\])  
          
        \# Identificar conceptos no vistos  
        uncovered\_concepts \= session\_plan\['new\_concepts'\]\[data\['current\_phase'\]:\]  
          
        \# Crear tarea de repaso para próxima sesión  
        for concept in uncovered\_concepts:  
            db.insert\_review\_task({  
                'concept\_id': concept\['id'\],  
                'due\_date': datetime.now(),  
                'status': 'pending',  
                'duration\_minutes': 15  
            })  
      
    return jsonify({'success': True})

\# \==================== EVALUACIONES \====================

@app.route('/evaluation/\<int:session\_id\>')  
def evaluation(session\_id):  
    """Evaluación post-sesión"""  
    user\_id \= 1  
    session \= db.get\_session(session\_id)  
    session\_plan \= json.loads(session\['session\_plan'\])  
      
    \# Generar evaluación basada en conceptos de la sesión  
    concepts \= session\_plan\['new\_concepts'\] \+ session\_plan\['review\_concepts'\]  
    evaluation\_data \= eval\_generator.generate\_evaluation(concepts)  
      
    \# Guardar evaluación en DB  
    evaluation\_id \= db.insert\_evaluation\_session({  
        'session\_id': session\_id,  
        'questions': json.dumps(evaluation\_data\['questions'\])  
    })  
      
    return render\_template('evaluation.html',  
                         session=session,  
                         evaluation\_id=evaluation\_id,  
                         questions=evaluation\_data\['questions'\])

@app.route('/evaluation/submit/\<int:evaluation\_id\>', methods=\['POST'\])  
def submit\_evaluation(evaluation\_id):  
    """Procesar respuestas de evaluación"""  
    user\_id \= 1  
    user\_answers \= request.json\['answers'\]  
      
    \# Calcular scores  
    results \= eval\_generator.score\_evaluation(evaluation\_id, user\_answers)  
      
    \# Obtener sesión asociada  
    evaluation \= db.get\_evaluation\_session(evaluation\_id)  
    session\_id \= evaluation\['session\_id'\]  
      
    \# Guardar resultados individuales en DB (ya se hace en score\_evaluation)  
      
    return jsonify({  
        'success': True,  
        'score': results\['score'\],  
        'results': results\['results'\],  
        'redirect': url\_for('session\_review', session\_id=session\_id)  
    })

\# \==================== POST-SESIÓN \====================

@app.route('/session/review/\<int:session\_id\>', methods=\['GET', 'POST'\])  
def session\_review(session\_id):  
    """Rating post-sesión"""  
    user\_id \= 1  
    session \= db.get\_session(session\_id)  
      
    \# Obtener score de evaluación  
    evaluation\_score \= db.get\_session\_evaluation\_score(session\_id)  
      
    if request.method \== 'GET':  
        return render\_template('session\_review.html',  
                             session=session,  
                             evaluation\_score=evaluation\_score)  
      
    \# POST: Guardar rating  
    data \= request.json  
      
    db.insert\_session\_rating({  
        'session\_id': session\_id,  
        'difficulty\_rating': data\['difficulty'\],  
        'confidence\_rating': data\['confidence'\],  
        'cognitive\_load\_rating': data\['cognitive\_load'\],  
        'free\_notes': data.get('notes', '')  
    })  
      
    \# Actualizar sesión como completada  
    db.update\_session(session\_id, {  
        'status': 'completed',  
        'end\_time': datetime.now()  
    })  
      
    \# Programar spaced repetition  
    session\_plan \= json.loads(session\['session\_plan'\])  
    concepts \= session\_plan\['new\_concepts'\]  
    session\_planner.schedule\_spaced\_repetition(session\_id, concepts)  
      
    \# Generar cuaderno digital  
    notebook\_path \= analytics.generate\_session\_notebook(session\_id)  
      
    \# Análisis de metacognición  
    metacognition \= analytics.analyze\_metacognition(  
        confidence=data\['confidence'\],  
        score=evaluation\_score  
    )  
      
    return jsonify({  
        'success': True,  
        'metacognition': metacognition,  
        'notebook\_path': notebook\_path,  
        'redirect': url\_for('dashboard')  
    })

@app.route('/session/interdisciplinary/\<int:session\_id\>')  
def interdisciplinary\_suggestions(session\_id):  
    """Generar sugerencias de interleaving interdisciplinario"""  
    user\_id \= 1  
    session \= db.get\_session(session\_id)  
    session\_plan \= json.loads(session\['session\_plan'\])  
      
    \# Obtener otras disciplinas activas  
    other\_disciplines \= db.get\_user\_disciplines(user\_id, exclude=session\['discipline\_id'\])  
      
    \# Generar sugerencias con Gemini  
    suggestions \= session\_planner.generate\_interdisciplinary\_suggestions(  
        session\_id=session\_id,  
        concepts=session\_plan\['new\_concepts'\],  
        other\_disciplines=other\_disciplines  
    )  
      
    \# Guardar sugerencias en DB  
    for suggestion in suggestions:  
        db.insert\_interdisciplinary\_suggestion({  
            'user\_id': user\_id,  
            'discipline\_a\_id': session\['discipline\_id'\],  
            'discipline\_b\_id': suggestion\['discipline\_b\_id'\],  
            'concept\_a\_id': suggestion\['concept\_a\_id'\],  
            'concept\_b\_id': suggestion\['concept\_b\_id'\],  
            'connection\_explanation': suggestion\['explanation'\],  
            'exercise\_description': suggestion\['exercise'\],  
            'suggested\_materials': json.dumps(suggestion\['materials'\])  
        })  
      
    return render\_template('interdisciplinary\_suggestions.html',  
                         session=session,  
                         suggestions=suggestions)

@app.route('/api/interdisciplinary/add\_to\_session', methods=\['POST'\])  
def add\_interdisciplinary\_to\_session():  
    """Agregar ejercicio interdisciplinario a roadmap/sesión futura"""  
    data \= request.json  
      
    \# Crear concepto "virtual" que integra ambas disciplinas  
    concept\_id \= db.insert\_concept({  
        'discipline\_id': None,  \# Es interdisciplinario  
        'name': f"Integración: {data\['concept\_a\_name'\]} ↔ {data\['concept\_b\_name'\]}",  
        'description': data\['exercise\_description'\],  
        'difficulty': 5,  \# Integraciones son siempre de alta dificultad  
        'prerequisites': json.dumps(\[data\['concept\_a\_id'\], data\['concept\_b\_id'\]\])  
    })  
      
    \# Actualizar sugerencia como "added"  
    db.update\_interdisciplinary\_suggestion(data\['suggestion\_id'\], {  
        'status': 'added\_to\_session'  
    })  
      
    flash('Ejercicio interdisciplinario agregado a tu backlog', 'success')  
    return jsonify({'success': True})

\# \==================== ROADMAP \====================

@app.route('/roadmap/\<int:discipline\_id\>')  
def roadmap(discipline\_id):  
    """Ver/construir roadmap de una disciplina"""  
    user\_id \= 1  
    discipline \= db.get\_discipline(discipline\_id)  
      
    \# Verificar si ya existe roadmap  
    existing\_roadmap \= db.get\_roadmap(user\_id, discipline\_id)  
      
    if existing\_roadmap:  
        roadmap\_data \= json.loads(existing\_roadmap\['roadmap\_data'\])  
        progress \= analytics.calculate\_roadmap\_progress(existing\_roadmap\['id'\])  
          
        return render\_template('roadmap\_view.html',  
                             discipline=discipline,  
                             roadmap=existing\_roadmap,  
                             roadmap\_data=roadmap\_data,  
                             progress=progress)  
    else:  
        return render\_template('roadmap\_builder.html',  
                             discipline=discipline)

@app.route('/api/roadmap/chat', methods=\['POST'\])  
def roadmap\_chat():  
    """Chat conversacional con Gemini para construir roadmap"""  
    user\_id \= 1  
    data \= request.json  
      
    discipline\_id \= data\['discipline\_id'\]  
    messages \= data\['messages'\]  \# Historial del chat  
      
    \# Obtener contexto de la disciplina  
    discipline \= db.get\_discipline(discipline\_id)  
    covered\_concepts \= db.get\_covered\_concepts(user\_id, discipline\_id)  
    available\_materials \= db.get\_materials\_by\_discipline(discipline\_id)  
      
    \# Construir contexto para Gemini  
    context \= f"""  
    Estás ayudando a construir un roadmap de aprendizaje para: {discipline\['name'\]}  
      
    Contexto del usuario:  
    \- Conceptos ya cubiertos: {len(covered\_concepts)}  
    \- Materiales disponibles: {len(available\_materials)}  
      
    Tu rol es hacer preguntas relevantes y luego generar un roadmap estructurado.  
    """  
      
    \# Agregar contexto al inicio si es el primer mensaje  
    if len(messages) \== 1:  
        messages.insert(0, {'role': 'system', 'content': context})  
      
    \# Generar respuesta con Gemini  
    from models.llm\_interface import GeminiClient  
    gemini \= GeminiClient()  
    response \= gemini.chat(messages)  
      
    return jsonify({  
        'success': True,  
        'response': response  
    })

@app.route('/api/roadmap/finalize', methods=\['POST'\])  
def finalize\_roadmap():  
    """Guardar roadmap finalizado"""  
    user\_id \= 1  
    data \= request.json  
      
    roadmap\_id \= db.insert\_roadmap({  
        'user\_id': user\_id,  
        'discipline\_id': data\['discipline\_id'\],  
        'title': data\['title'\],  
        'description': data\['description'\],  
        'duration\_weeks': data\['duration\_weeks'\],  
        'sessions\_per\_week': data\['sessions\_per\_week'\],  
        'roadmap\_data': json.dumps(data\['roadmap\_structure'\])  
    })  
      
    \# Generar sesiones pre-planeadas basadas en el roadmap  
    \# (opcional: el usuario puede generarlas on-demand)  
      
    flash('Roadmap creado exitosamente', 'success')  
    return jsonify({  
        'success': True,  
        'roadmap\_id': roadmap\_id,  
        'redirect': url\_for('roadmap', discipline\_id=data\['discipline\_id'\])  
    })

\# \==================== ANALYTICS \====================

@app.route('/analytics')  
def analytics\_dashboard():  
    """Dashboard de métricas y analytics"""  
    user\_id \= 1  
      
    \# Calcular diversas métricas  
    metrics \= {  
        'total\_sessions': analytics.get\_total\_sessions(user\_id),  
        'total\_study\_hours': analytics.get\_total\_study\_hours(user\_id),  
        'average\_score': analytics.get\_average\_evaluation\_score(user\_id),  
        'metacognition\_index': analytics.get\_metacognition\_index(user\_id),  
        'retention\_curve': analytics.get\_retention\_curve(user\_id),  
        'best\_study\_time': analytics.get\_optimal\_study\_time(user\_id),  
        'discipline\_breakdown': analytics.get\_discipline\_time\_breakdown(user\_id),  
        'streak': analytics.get\_current\_streak(user\_id)  
    }  
      
    \# Gráficos  
    charts \= {  
        'score\_over\_time': analytics.generate\_score\_chart(user\_id),  
        'heatmap\_study\_times': analytics.generate\_study\_heatmap(user\_id),  
        'concept\_network': analytics.generate\_concept\_network(user\_id)  
    }  
      
    return render\_template('analytics.html',  
                         metrics=metrics,  
                         charts=charts)

\# \==================== EXPORTS \====================

@app.route('/export/session/\<int:session\_id\>')  
def export\_session\_notebook(session\_id):  
    """Descargar cuaderno digital de sesión"""  
    user\_id \= 1  
      
    \# Generar markdown  
    notebook\_path \= analytics.generate\_session\_notebook(session\_id)  
      
    return send\_file(  
        notebook\_path,  
        as\_attachment=True,  
        download\_name=f'session\_{session\_id}\_notebook.md',  
        mimetype='text/markdown'  
    )

@app.route('/export/roadmap/\<int:roadmap\_id\>')  
def export\_roadmap(roadmap\_id):  
    """Exportar roadmap completo"""  
    user\_id \= 1  
    roadmap \= db.get\_roadmap\_by\_id(roadmap\_id)  
      
    \# Generar PDF o MD del roadmap  
    export\_path \= analytics.export\_roadmap(roadmap\_id)  
      
    return send\_file(export\_path, as\_attachment=True)

\# \==================== REPASOS \====================

@app.route('/review/pending')  
def pending\_reviews():  
    """Ver todos los repasos pendientes"""  
    user\_id \= 1  
    reviews \= db.get\_all\_pending\_reviews(user\_id)  
      
    \# Agrupar por disciplina  
    reviews\_by\_discipline \= {}  
    for review in reviews:  
        disc\_id \= review\['discipline\_id'\]  
        if disc\_id not in reviews\_by\_discipline:  
            reviews\_by\_discipline\[disc\_id\] \= \[\]  
        reviews\_by\_discipline\[disc\_id\].append(review)  
      
    return render\_template('pending\_reviews.html',  
                         reviews\_by\_discipline=reviews\_by\_discipline)

@app.route('/review/quick/\<int:review\_task\_id\>')  
def quick\_review(review\_task\_id):  
    """Repaso rápido (micro-sesión de 15 min)"""  
    user\_id \= 1  
    review\_task \= db.get\_review\_task(review\_task\_id)  
    concept \= db.get\_concept(review\_task\['concept\_id'\])  
      
    \# Crear sesión micro  
    session\_id \= db.insert\_session({  
        'user\_id': user\_id,  
        'discipline\_id': concept\['discipline\_id'\],  
        'planned\_duration': 15,  
        'session\_type': 'spaced\_repetition',  
        'status': 'in\_progress',  
        'start\_time': datetime.now()  
    })  
      
    \# Generar evaluación solo para este concepto  
    evaluation\_data \= eval\_generator.generate\_evaluation(\[concept\], difficulty\_target=3)  
    evaluation\_id \= db.insert\_evaluation\_session({  
        'session\_id': session\_id,  
        'questions': json.dumps(evaluation\_data\['questions'\])  
    })  
      
    return render\_template('quick\_review.html',  
                         session\_id=session\_id,  
                         review\_task=review\_task,  
                         concept=concept,  
                         evaluation\_id=evaluation\_id,  
                         questions=evaluation\_data\['questions'\])

@app.route('/review/complete/\<int:review\_task\_id\>', methods=\['POST'\])  
def complete\_review(review\_task\_id):  
    """Completar repaso rápido"""  
    data \= request.json  
      
    \# Actualizar tarea de repaso  
    db.update\_review\_task(review\_task\_id, {  
        'status': 'completed',  
        'completed\_session\_id': data\['session\_id'\]  
    })  
      
    \# Finalizar micro-sesión  
    db.update\_session(data\['session\_id'\], {  
        'status': 'completed',  
        'end\_time': datetime.now(),  
        'actual\_duration': 15  
    })  
      
    \# Si el score fue bajo, programar repaso extra  
    if data\['score'\] \< 0.7:  
        review\_task \= db.get\_review\_task(review\_task\_id)  
        db.insert\_review\_task({  
            'concept\_id': review\_task\['concept\_id'\],  
            'due\_date': datetime.now() \+ timedelta(days=2),  
            'duration\_minutes': 15,  
            'review\_type': 'remedial',  
            'status': 'pending'  
        })  
      
    return jsonify({'success': True, 'redirect': url\_for('dashboard')})

\# \==================== ERROR HANDLERS \====================

@app.errorhandler(404)  
def not\_found(error):  
    return render\_template('404.html'), 404

@app.errorhandler(500)  
def internal\_error(error):  
    db.session.rollback()  
    return render\_template('500.html'), 500

if \_\_name\_\_ \== '\_\_main\_\_':  
    \# Crear directorios necesarios  
    os.makedirs(app.config\['UPLOAD\_FOLDER'\], exist\_ok=True)  
    os.makedirs('exports/session\_logs', exist\_ok=True)  
      
    \# Inicializar database  
    db.init\_database()  
      
    app.run(debug=True, host='0.0.0.0', port=5000)

---

## **8\. PRIORIZACIÓN DE FEATURES PARA MVP**

Ahora que tenemos la especificación completa, te propongo esta priorización para desarrollo iterativo:

### **🚀 FASE 1 \- MVP FUNCIONAL (2-3 semanas)**

*Objetivo: Sistema básico funcionando end-to-end*

**Features must-have:**

1. ✅ Sistema de disciplinas (crear, listar)  
2. ✅ Upload de material (solo texto manual inicialmente)  
3. ✅ Análisis básico con Gemini (extracción de conceptos)  
4. ✅ Generación de sesión simple (sin roadmap)  
5. ✅ Timer con fases (sin persistencia de pausas todavía)  
6. ✅ Evaluación post-sesión (solo multiple choice)  
7. ✅ Rating básico (3 métricas)  
8. ✅ Dashboard simple (lista de disciplinas \+ sesiones recientes)

**Database tables necesarias:**

* users, disciplines, materials, concepts, sessions, session\_concepts, evaluations, session\_ratings

**NO incluir todavía:**

* PDFs/YouTube (solo texto)  
* Edición manual de sesiones (usar lo que genera Gemini directamente)  
* Roadmaps  
* Interleaving interdisciplinario  
* Analytics avanzados  
* Cuadernos digitales

---

### **📈 FASE 2 \- SPACED REPETITION (1 semana)**

*Agregar el motor de consolidación*

**Features:**

1. ✅ Tabla review\_tasks  
2. ✅ Scheduling automático post-sesión  
3. ✅ Vista de repasos pendientes  
4. ✅ Micro-sesiones de repaso (15 min)  
5. ✅ Ajuste adaptativo (si falla, reprograma)

---

### **📚 FASE 3 \- PROCESAMIENTO AVANZADO DE MATERIAL (1-2 semanas)**

*Hacer el sistema más autónomo*

**Features:**

1. ✅ Upload de PDFs con extracción de texto  
2. ✅ Integración con YouTube (transcripciones)  
3. ✅ Web scraping de URLs  
4. ✅ Preview de análisis antes de confirmar

---

### **🎯 FASE 4 \- PLANIFICACIÓN Y ROADMAPS (1 semana)**

*Visión a largo plazo*

**Features:**

1. ✅ Chat interface para construir roadmap  
2. ✅ Visualización de roadmap con progreso  
3. ✅ Sesiones pre-planeadas basadas en roadmap

---

### **🔗 FASE 5 \- INTERLEAVING INTERDISCIPLINARIO (1 semana)**

*La feature "killer"*

**Features:**

1. ✅ Detección automática de conexiones  
2. ✅ Generación de ejercicios integrados  
3. ✅ Trigger manual post-sesión

---

### **📊 FASE 6 \- ANALYTICS Y CUADERNOS (1 semana)**

*Visualización y reflexión*

**Features:**

1. ✅ Cuadernos digitales MD auto-generados  
2. ✅ Dashboard de analytics con gráficos  
3. ✅ Análisis de metacognición  
4. ✅ Identificación de patrones óptimos

---

### **✨ FASE 7 \- POLISH Y UX (ongoing)**

*Mejorar usabilidad*

**Features:**

1. ✅ Edición manual de sesiones generadas  
2. ✅ Persistencia de pausas en sesiones  
3. ✅ Notificaciones de repasos  
4. 

✅ Mejoras visuales en timer y fases 5\. ✅ Drag & drop mejorado para uploads 6\. ✅ Tutoriales interactivos para nuevos usuarios 7\. ✅ Atajos de teclado 8\. ✅ Modo oscuro

---

## **9\. CONSIDERACIONES TÉCNICAS ADICIONALES**

### **9.1 Manejo de Errores y Resiliencia**

\# En services/session\_planner.py

def generate\_session(self, user\_id, discipline\_id, duration\_minutes, context=None):  
    """Genera sesión con manejo robusto de errores"""  
      
    max\_retries \= 3  
    retry\_count \= 0  
      
    while retry\_count \< max\_retries:  
        try:  
            \# Generar con Gemini  
            session\_plan \= self.gemini.generate\_structured(...)  
              
            \# Validar estructura  
            if self.\_validate\_plan(session\_plan, duration\_minutes):  
                return session\_plan  
            else:  
                \# Si la validación falla, reintentar con prompt ajustado  
                retry\_count \+= 1  
                continue  
                  
        except Exception as e:  
            retry\_count \+= 1  
            if retry\_count \>= max\_retries:  
                \# Fallback: generar sesión básica sin LLM  
                return self.\_generate\_fallback\_session(  
                    discipline\_id,   
                    duration\_minutes  
                )  
            time.sleep(1)  \# Esperar antes de reintentar  
      
    return self.\_generate\_fallback\_session(discipline\_id, duration\_minutes)

def \_generate\_fallback\_session(self, discipline\_id, duration\_minutes):  
    """Plan básico sin LLM para casos de fallo"""  
      
    \# Obtener conceptos no vistos ordenados por prerequisitos  
    concepts \= self.db.get\_next\_concepts\_to\_learn(discipline\_id, limit=3)  
      
    \# Estructura simple pero funcional  
    return {  
        "new\_concepts": concepts\[:2\],  
        "review\_concepts": self.db.get\_due\_reviews(discipline\_id)\[:2\],  
        "phases": self.\_calculate\_phase\_structure(duration\_minutes),  
        "evaluation": {  
            "type": "mixed",  
            "components": \[  
                {"type": "multiple\_choice", "count": 3},  
                {"type": "explain\_concept", "count": 2}  
            \]  
        }  
    }

### **9.2 Rate Limiting de API Gemini**

\# En models/llm\_interface.py

import time  
from functools import wraps

class RateLimiter:  
    def \_\_init\_\_(self, max\_calls=60, time\_window=60):  
        self.max\_calls \= max\_calls  
        self.time\_window \= time\_window  
        self.calls \= \[\]  
      
    def \_\_call\_\_(self, func):  
        @wraps(func)  
        def wrapper(\*args, \*\*kwargs):  
            now \= time.time()  
              
            \# Limpiar llamadas antiguas  
            self.calls \= \[c for c in self.calls if now \- c \< self.time\_window\]  
              
            \# Verificar límite  
            if len(self.calls) \>= self.max\_calls:  
                wait\_time \= self.time\_window \- (now \- self.calls\[0\])  
                time.sleep(wait\_time)  
              
            \# Registrar llamada  
            self.calls.append(now)  
              
            return func(\*args, \*\*kwargs)  
          
        return wrapper

class GeminiClient:  
    def \_\_init\_\_(self):  
        genai.configure(api\_key=GEMINI\_API\_KEY)  
        self.model \= genai.GenerativeModel('gemini-1.5-pro')  
        self.rate\_limiter \= RateLimiter(max\_calls=15, time\_window=60)  \# 15 req/min  
      
    @RateLimiter(max\_calls=15, time\_window=60)  
    def generate(self, prompt, temperature=0.7):  
        """Generación con rate limiting"""  
        try:  
            response \= self.model.generate\_content(...)  
            return response.text  
        except Exception as e:  
            \# Log error  
            print(f"Error en Gemini API: {e}")  
            raise

### **9.3 Caché de Respuestas de Gemini**

\# En models/llm\_interface.py

import hashlib  
import pickle

class GeminiClient:  
    def \_\_init\_\_(self):  
        self.cache\_dir \= 'cache/gemini/'  
        os.makedirs(self.cache\_dir, exist\_ok=True)  
      
    def \_get\_cache\_key(self, prompt):  
        """Genera hash del prompt para caché"""  
        return hashlib.md5(prompt.encode()).hexdigest()  
      
    def \_get\_cached\_response(self, cache\_key):  
        """Recupera respuesta cacheada si existe"""  
        cache\_file \= os.path.join(self.cache\_dir, f"{cache\_key}.pkl")  
          
        if os.path.exists(cache\_file):  
            \# Verificar que no sea muy antigua (ej: max 7 días)  
            if time.time() \- os.path.getmtime(cache\_file) \< 7 \* 24 \* 3600:  
                with open(cache\_file, 'rb') as f:  
                    return pickle.load(f)  
        return None  
      
    def \_cache\_response(self, cache\_key, response):  
        """Guarda respuesta en caché"""  
        cache\_file \= os.path.join(self.cache\_dir, f"{cache\_key}.pkl")  
        with open(cache\_file, 'wb') as f:  
            pickle.dump(response, f)  
      
    def generate(self, prompt, temperature=0.7, use\_cache=True):  
        """Generación con caché opcional"""  
          
        if use\_cache:  
            cache\_key \= self.\_get\_cache\_key(prompt)  
            cached \= self.\_get\_cached\_response(cache\_key)  
            if cached:  
                return cached  
          
        \# Generar nueva respuesta  
        response \= self.model.generate\_content(...)  
        result \= response.text  
          
        if use\_cache:  
            self.\_cache\_response(cache\_key, result)  
          
        return result

### **9.4 Procesamiento Asíncrono para Uploads Pesados**

\# En app.py

from flask import Flask  
from threading import Thread  
import queue

\# Cola de procesamiento  
processing\_queue \= queue.Queue()

def background\_processor():  
    """Worker que procesa materiales en background"""  
    while True:  
        task \= processing\_queue.get()  
          
        try:  
            if task\['type'\] \== 'process\_pdf':  
                text \= content\_processor.process\_pdf(task\['filepath'\])  
                analysis \= content\_processor.analyze\_with\_gemini(  
                    text,   
                    task\['discipline\_name'\]  
                )  
                  
                \# Guardar en DB  
                db.insert\_material({...})  
                  
                \# Notificar al usuario (vía websocket o polling)  
                task\['callback'\](analysis)  
                  
        except Exception as e:  
            print(f"Error procesando: {e}")  
            task\['error\_callback'\](str(e))  
          
        processing\_queue.task\_done()

\# Iniciar worker en background  
worker\_thread \= Thread(target=background\_processor, daemon=True)  
worker\_thread.start()

@app.route('/upload', methods=\['POST'\])  
def upload\_material():  
    """Upload con procesamiento asíncrono"""  
      
    \# Guardar archivo  
    file \= request.files\['file'\]  
    filepath \= save\_file(file)  
      
    \# Crear registro temporal en DB  
    material\_id \= db.insert\_material({  
        'status': 'processing',  
        'title': file.filename,  
        ...  
    })  
      
    \# Agregar a cola de procesamiento  
    processing\_queue.put({  
        'type': 'process\_pdf',  
        'filepath': filepath,  
        'material\_id': material\_id,  
        'discipline\_name': request.form.get('discipline\_name'),  
        'callback': lambda analysis: update\_material\_status(material\_id, analysis),  
        'error\_callback': lambda error: mark\_material\_failed(material\_id, error)  
    })  
      
    return jsonify({  
        'success': True,  
        'material\_id': material\_id,  
        'status': 'processing',  
        'message': 'Material en procesamiento. Te notificaremos cuando esté listo.'  
    })

@app.route('/api/material/status/\<int:material\_id\>')  
def check\_material\_status(material\_id):  
    """Endpoint para polling del status"""  
    material \= db.get\_material(material\_id)  
    return jsonify({  
        'status': material\['status'\],  
        'analysis': material.get('gemini\_analysis')  
    })

### **9.5 Backup y Exportación Completa**

\# En services/backup.py

import shutil  
from datetime import datetime

class BackupService:  
    def \_\_init\_\_(self):  
        self.backup\_dir \= 'backups/'  
        os.makedirs(self.backup\_dir, exist\_ok=True)  
      
    def create\_full\_backup(self, user\_id):  
        """Backup completo de datos del usuario"""  
          
        timestamp \= datetime.now().strftime('%Y%m%d\_%H%M%S')  
        backup\_name \= f"user\_{user\_id}\_backup\_{timestamp}"  
        backup\_path \= os.path.join(self.backup\_dir, backup\_name)  
        os.makedirs(backup\_path)  
          
        \# 1\. Copiar DB  
        shutil.copy('synapso.db', os.path.join(backup\_path, 'database.db'))  
          
        \# 2\. Exportar datos específicos del usuario en JSON  
        user\_data \= {  
            'disciplines': db.get\_user\_disciplines(user\_id),  
            'materials': db.get\_user\_materials(user\_id),  
            'sessions': db.get\_user\_sessions(user\_id, all=True),  
            'roadmaps': db.get\_user\_roadmaps(user\_id),  
            'export\_date': timestamp  
        }  
          
        with open(os.path.join(backup\_path, 'user\_data.json'), 'w') as f:  
            json.dump(user\_data, f, indent=2, default=str)  
          
        \# 3\. Copiar materiales subidos  
        user\_uploads \= os.path.join('uploads', f'user\_{user\_id}')  
        if os.path.exists(user\_uploads):  
            shutil.copytree(user\_uploads, os.path.join(backup\_path, 'uploads'))  
          
        \# 4\. Copiar cuadernos digitales  
        user\_notebooks \= os.path.join('exports/session\_logs', f'user\_{user\_id}')  
        if os.path.exists(user\_notebooks):  
            shutil.copytree(user\_notebooks, os.path.join(backup\_path, 'notebooks'))  
          
        \# 5\. Comprimir todo  
        shutil.make\_archive(backup\_path, 'zip', backup\_path)  
        shutil.rmtree(backup\_path)  \# Eliminar carpeta sin comprimir  
          
        return f"{backup\_path}.zip"  
      
    def restore\_backup(self, backup\_file, user\_id):  
        """Restaurar desde backup"""  
        \# Implementar lógica de restauración  
        pass

\# En app.py  
@app.route('/export/full')  
def export\_full\_backup():  
    """Exportar backup completo del usuario"""  
    user\_id \= 1  
      
    backup\_service \= BackupService()  
    backup\_file \= backup\_service.create\_full\_backup(user\_id)  
      
    return send\_file(  
        backup\_file,  
        as\_attachment=True,  
        download\_name=f'synapso\_backup\_{datetime.now().strftime("%Y%m%d")}.zip'  
    )

---

## **10\. SEGURIDAD Y AUTENTICACIÓN**

### **10.1 Sistema de Autenticación Básico**

\# En models/auth.py

from werkzeug.security import generate\_password\_hash, check\_password\_hash  
from flask\_login import LoginManager, UserMixin, login\_user, logout\_user, login\_required

login\_manager \= LoginManager()

class User(UserMixin):  
    def \_\_init\_\_(self, id, username, email):  
        self.id \= id  
        self.username \= username  
        self.email \= email

@login\_manager.user\_loader  
def load\_user(user\_id):  
    user\_data \= db.get\_user(user\_id)  
    if user\_data:  
        return User(user\_data\['id'\], user\_data\['username'\], user\_data\['email'\])  
    return None

\# En app.py  
login\_manager.init\_app(app)  
login\_manager.login\_view \= 'login'

@app.route('/register', methods=\['GET', 'POST'\])  
def register():  
    if request.method \== 'POST':  
        username \= request.form.get('username')  
        email \= request.form.get('email')  
        password \= request.form.get('password')  
          
        \# Validar  
        if db.user\_exists(username):  
            flash('Usuario ya existe', 'error')  
            return redirect(url\_for('register'))  
          
        \# Crear usuario  
        password\_hash \= generate\_password\_hash(password)  
        user\_id \= db.create\_user(username, email, password\_hash)  
          
        flash('Usuario creado exitosamente', 'success')  
        return redirect(url\_for('login'))  
      
    return render\_template('register.html')

@app.route('/login', methods=\['GET', 'POST'\])  
def login():  
    if request.method \== 'POST':  
        username \= request.form.get('username')  
        password \= request.form.get('password')  
          
        user\_data \= db.get\_user\_by\_username(username)  
          
        if user\_data and check\_password\_hash(user\_data\['password\_hash'\], password):  
            user \= User(user\_data\['id'\], user\_data\['username'\], user\_data\['email'\])  
            login\_user(user, remember=True)  
            return redirect(url\_for('dashboard'))  
          
        flash('Credenciales inválidas', 'error')  
      
    return render\_template('login.html')

@app.route('/logout')  
@login\_required  
def logout():  
    logout\_user()  
    return redirect(url\_for('index'))

\# Proteger rutas  
@app.route('/dashboard')  
@login\_required  
def dashboard():  
    user\_id \= current\_user.id  
    \# ...

### **10.2 Protección de API Key de Gemini**

\# En config.py

import os  
from dotenv import load\_dotenv

load\_dotenv()  \# Cargar variables de .env

GEMINI\_API\_KEY \= os.getenv('GEMINI\_API\_KEY')  
SECRET\_KEY \= os.getenv('SECRET\_KEY', 'dev-secret-key-change-in-production')

\# Validar que existe  
if not GEMINI\_API\_KEY:  
    raise ValueError("GEMINI\_API\_KEY no está configurada en .env")

\# Archivo .env (NO commitear a git)  
GEMINI\_API\_KEY=tu\_api\_key\_aqui  
SECRET\_KEY=clave\_secreta\_para\_flask

\# .gitignore  
.env  
\*.db  
uploads/  
cache/  
backups/  
\_\_pycache\_\_/  
\*.pyc

---

## **11\. TESTING**

### **11.1 Tests Unitarios Básicos**

\# tests/test\_session\_planner.py

import unittest  
from services.session\_planner import SessionPlanner  
from models.database import Database

class TestSessionPlanner(unittest.TestCase):  
      
    def setUp(self):  
        """Setup antes de cada test"""  
        self.db \= Database(':memory:')  \# DB en memoria  
        self.db.init\_database()  
        self.planner \= SessionPlanner()  
          
        \# Crear datos de prueba  
        self.user\_id \= self.db.create\_user('test\_user', 'test@test.com', 'hash')  
        self.discipline\_id \= self.db.create\_discipline(self.user\_id, 'Test Python', '')  
      
    def test\_calculate\_phase\_structure\_90min(self):  
        """Test estructura de fases para sesión de 90 min"""  
        phases \= self.planner.\_calculate\_phase\_structure(90)  
          
        self.assertEqual(len(phases), 7\)  
        self.assertEqual(phases\[0\]\['name'\], 'Adquisición')  
        self.assertEqual(phases\[0\]\['duration'\], 25\)  
          
        total\_duration \= sum(p\['duration'\] for p in phases)  
        self.assertEqual(total\_duration, 90\)  
      
    def test\_generate\_session\_basic(self):  
        """Test generación básica de sesión"""  
          
        \# Agregar conceptos de prueba  
        concept\_id \= self.db.insert\_concept({  
            'discipline\_id': self.discipline\_id,  
            'name': 'Test Concept',  
            'difficulty': 3  
        })  
          
        \# Generar sesión (sin llamar a Gemini real)  
        session\_plan \= self.planner.\_generate\_fallback\_session(  
            self.discipline\_id,   
            60  
        )  
          
        self.assertIn('new\_concepts', session\_plan)  
        self.assertIn('phases', session\_plan)  
        self.assertTrue(len(session\_plan\['phases'\]) \> 0\)  
      
    def test\_schedule\_spaced\_repetition(self):  
        """Test que se programan repasos correctamente"""  
          
        \# Crear sesión y concepto  
        session\_id \= self.db.insert\_session({  
            'user\_id': self.user\_id,  
            'discipline\_id': self.discipline\_id,  
            'status': 'completed',  
            'end\_time': datetime.now()  
        })  
          
        concept \= {'id': 1, 'name': 'Test'}  
          
        self.planner.schedule\_spaced\_repetition(session\_id, \[concept\])  
          
        \# Verificar que se crearon las tareas  
        reviews \= self.db.get\_all\_pending\_reviews(self.user\_id)  
        self.assertEqual(len(reviews), 5\)  \# 5 intervalos: 1, 3, 7, 14, 30 días

if \_\_name\_\_ \== '\_\_main\_\_':  
    unittest.main()

---

## **12\. DEPLOYMENT**

### **12.1 Preparación para Producción**

\# config.py

import os

class Config:  
    SECRET\_KEY \= os.getenv('SECRET\_KEY')  
    GEMINI\_API\_KEY \= os.getenv('GEMINI\_API\_KEY')  
      
    \# Database  
    DATABASE\_PATH \= os.getenv('DATABASE\_PATH', 'synapso.db')  
      
    \# File uploads  
    UPLOAD\_FOLDER \= os.getenv('UPLOAD\_FOLDER', 'uploads/')  
    MAX\_CONTENT\_LENGTH \= 50 \* 1024 \* 1024  \# 50MB  
      
    \# Session  
    SESSION\_TYPE \= 'filesystem'  
    PERMANENT\_SESSION\_LIFETIME \= 3600 \* 24 \* 7  \# 7 días

class DevelopmentConfig(Config):  
    DEBUG \= True  
    TESTING \= False

class ProductionConfig(Config):  
    DEBUG \= False  
    TESTING \= False  
      
    \# Usar DB más robusta en producción  
    \# DATABASE\_URI \= os.getenv('DATABASE\_URL')  \# PostgreSQL si escalas

\# En app.py  
if os.getenv('FLASK\_ENV') \== 'production':  
    app.config.from\_object(ProductionConfig)  
else:  
    app.config.from\_object(DevelopmentConfig)

### **12.2 Docker (opcional para deployment)**

\# Dockerfile

FROM python:3.10-slim

WORKDIR /app

\# Instalar dependencias del sistema  
RUN apt-get update && apt-get install \-y \\  
    gcc \\  
    && rm \-rf /var/lib/apt/lists/\*

\# Copiar requirements  
COPY requirements.txt .  
RUN pip install \--no-cache-dir \-r requirements.txt

\# Copiar aplicación  
COPY . .

\# Crear directorios necesarios  
RUN mkdir \-p uploads exports/session\_logs cache/gemini backups

\# Exponer puerto  
EXPOSE 5000

\# Comando de inicio  
CMD \["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"\]

\# docker-compose.yml

version: '3.8'

services:  
  web:  
    build: .  
    ports:  
      \- "5000:5000"  
    environment:  
      \- FLASK\_ENV=production  
      \- GEMINI\_API\_KEY=${GEMINI\_API\_KEY}  
      \- SECRET\_KEY=${SECRET\_KEY}  
    volumes:  
      \- ./data:/app/data  
      \- ./uploads:/app/uploads  
      \- ./exports:/app/exports  
    restart: unless-stopped

### **12.3 Requirements.txt Completo**

\# requirements.txt

Flask==3.0.0  
flask-login==0.6.3  
gunicorn==21.2.0

\# Database  
\# sqlite3 es built-in en Python

\# LLM  
google-generativeai==0.3.2

\# Procesamiento de contenido  
PyPDF2==3.0.1  
pdfplumber==0.10.3  
yt-dlp==2023.11.16  
beautifulsoup4==4.12.2  
requests==2.31.0

\# Utilidades  
python-dotenv==1.0.0  
markdown2==2.4.12  
apscheduler==3.10.4

\# Analytics y visualización  
matplotlib==3.8.2  
plotly==5.18.0  
pandas==2.1.4

\# Testing (dev)  
pytest==7.4.3

---

## **13\. DOCUMENTACIÓN PARA USUARIOS**

### **README.md para el proyecto**

\# 🧠 Synapso

Sistema de aprendizaje personalizado basado en principios neurocientíficos.

\#\# Características

\- ✅ Gestión de múltiples disciplinas  
\- ✅ Procesamiento inteligente de material (PDFs, videos, web)  
\- ✅ Sesiones estructuradas con timer y fases  
\- ✅ Spaced repetition automatizado  
\- ✅ Evaluaciones adaptativas  
\- ✅ Interleaving interdisciplinario  
\- ✅ Roadmaps personalizados con IA  
\- ✅ Analytics y cuadernos digitales

\#\# Instalación

\#\#\# Prerequisitos

\- Python 3.10+  
\- API Key de Google Gemini (\[obtener aquí\](https://makersuite.google.com/app/apikey))

\#\#\# Setup

1\. Clonar repositorio:  
\`\`\`bash  
git clone https://github.com/tu-usuario/synapso.git  
cd synapso

2. Crear entorno virtual:

python \-m venv venv  
source venv/bin/activate  \# En Windows: venv\\Scripts\\activate

3. Instalar dependencias:

pip install \-r requirements.txt

4. Configurar variables de entorno:

cp .env.example .env  
\# Editar .env y agregar tu GEMINI\_API\_KEY

5. Inicializar base de datos:

python \-c "from models.database import Database; db \= Database(); db.init\_database()"

6. Ejecutar:

python app.py

La aplicación estará disponible en `http://localhost:5000`

## **Uso**

### **1\. Crear una disciplina**

* Ir a "Disciplinas" → "Nueva Disciplina"  
* Nombre: ej. "Python"  
* Descripción opcional

### **2\. Agregar material**

* "Subir Material" → Elegir disciplina  
* Opciones:  
  * Texto manual (copy-paste)  
  * PDF  
  * URL de página web  
  * Video de YouTube

El sistema analizará el contenido y extraerá conceptos clave.

### **3\. Iniciar sesión de estudio**

* Click en tu disciplina  
* "Iniciar Sesión"  
* Configurar duración (ej. 90 min)  
* Opcional: Contexto (dónde estudias, nivel de energía)

El sistema generará un plan personalizado con:

* Conceptos nuevos (máx 3-4)  
* Repasos programados  
* Fases estructuradas (adquisición, elaboración, evaluación, etc.)

### **4\. Durante la sesión**

* El timer marca las fases automáticamente  
* Checkea actividades mientras estudias  
* Toma notas en cada fase  
* Al finalizar: evaluación automática

### **5\. Post-sesión**

* Calificá tu experiencia (dificultad, confianza, carga)  
* El sistema programa repasos espaciados automáticamente  
* Descargá tu cuaderno digital

## **Principios Neurocientíficos**

El sistema está basado en:

* **Working Memory**: Límite de 3-4 conceptos nuevos por sesión  
* **Spaced Repetition**: Repasos en intervalos 1, 3, 7, 14, 30 días  
* **Active Recall**: Evaluaciones que fuerzan recuperación activa  
* **Interleaving**: Mezcla estratégica de temas  
* **Desirable Difficulty**: Balance entre desafío y frustración

## **Estructura del Proyecto**

synapso/  
├── app.py                 \# Aplicación Flask principal  
├── config.py              \# Configuraciones  
├── models/  
│   ├── database.py        \# Capa de DB  
│   └── llm\_interface.py   \# Cliente Gemini  
├── services/  
│   ├── content\_processor.py  
│   ├── session\_planner.py  
│   ├── evaluation\_generator.py  
│   └── analytics.py  
├── templates/             \# Templates HTML  
├── static/                \# CSS, JS, assets  
└── tests/                 \# Tests unitarios

## **Contribuir**

Este es un proyecto personal pero contributions son bienvenidas.

## **Licencia**

MIT License

\---

\#\# 14\. RESUMEN FINAL Y PRÓXIMOS PASOS

\#\#\# \*\*✅ Lo que tenemos especificado:\*\*

1\. \*\*Arquitectura completa\*\* del sistema  
2\. \*\*Stack tecnológico\*\* definido (Python \+ Flask \+ Gemini \+ SQLite)  
3\. \*\*Database schema\*\* detallado con todas las tablas  
4\. \*\*Flujos de usuario\*\* principales documentados  
5\. \*\*Componentes técnicos\*\* implementables (pseudo-código)  
6\. \*\*Frontend\*\* estructurado con templates y JS  
7\. \*\*API routes\*\* completas en Flask  
8\. \*\*Priorización en fases\*\* para desarrollo iterativo  
9\. \*\*Consideraciones técnicas\*\* (rate limiting, caché, errores, seguridad)  
10\. \*\*Testing y deployment\*\* básicos

\#\#\# \*\*🎯 Para empezar a programar:\*\*

\*\*FASE 1 \- MVP (2-3 semanas):\*\*

\*\*Día 1-2:\*\*  
\- Setup proyecto (virtualenv, requirements, estructura de carpetas)  
\- Configurar Flask básico  
\- Crear database.py con schema inicial  
\- Implementar llm\_interface.py (Gemini client básico)

\*\*Día 3-5:\*\*  
\- CRUD de disciplinas (models \+ routes \+ templates)  
\- Sistema de upload básico (solo texto)  
\- Integración con Gemini para análisis de conceptos

\*\*Día 6-10:\*\*  
\- Session planner (generación de plan)  
\- Template de sesión activa con timer.js  
\- Sistema de fases

\*\*Día 11-15:\*\*  
\- Evaluation generator  
\- Sistema de scoring  
\- Post-sesión rating

\*\*Día 16-20:\*\*  
\- Dashboard básico  
\- Integración end-to-end  
\- Testing manual  
\- Fixes y polish

\#\#\# \*\*📝 ¿Estás listo para empezar a programar?\*\*

Podemos:

1\. \*\*Empezar por el código\*\*: Te ayudo a escribir los primeros archivos (database.py, app.py inicial, etc.)

2\. \*\*Resolver dudas técnicas\*\*: Si hay algo de la especificación que no quedó claro

3\. \*\*Ajustar features\*\*: Si querés modificar o simplificar algo antes de empezar

4\. \*\*Crear un plan de desarrollo detallado\*\*: Día por día, archivo por archivo

\*\*¿Qué preferís hacer ahora?\*\*

