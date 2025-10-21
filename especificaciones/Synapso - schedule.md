Perfecto, ajustemos la clasificación con tus inputs:

---

## **🎯 CLASIFICACIÓN ACTUALIZADA \- Synapso MVP**

---

## **🔴 MUST HAVE \- MVP Definitivo**

### **Gestión de Disciplinas**

* ✅ Crear nueva disciplina  
* ✅ Listar disciplinas del usuario  
* ✅ Ver estadísticas básicas por disciplina

### **Ingesta de Material**

* ✅ Input de texto manual (copy-paste)  
* ✅ **Upload y extracción de PDFs** ← ACTUALIZADO  
* ✅ Análisis con Gemini (extracción de conceptos, dificultad, prerequisitos)  
* ✅ Preview de análisis antes de confirmar  
* ✅ Guardar material \+ conceptos en DB

### **Sesiones de Estudio**

* ✅ Configuración pre-sesión (disciplina \+ duración)  
* ✅ Generación automática de plan con Gemini  
* ✅ Estructura de fases calculada según duración  
* ✅ Sesión activa con timer funcional  
* ✅ Timer con cuenta regresiva por fase  
* ✅ Alertas sonoras/visuales al terminar fase  
* ✅ Lista de actividades por fase (checklist)  
* ✅ Campo de notas libres por fase  
* ✅ Botón de pausa/resume  
* ✅ Finalizar anticipadamente con confirmación

### **Evaluaciones**

* ✅ Generación automática con Gemini basada en conceptos  
* ✅ Multiple choice \+ Explicación conceptual  
* ✅ Scoring automático  
* ✅ Registro de resultados en DB por concepto

### **Post-Sesión**

* ✅ Rating en 3 dimensiones (dificultad, confianza, carga cognitiva)  
* ✅ Campo de notas libres  
* ✅ Análisis de metacognición (confianza vs score)  
* ✅ Registro de sesión completada

### **Spaced Repetition ← ACTUALIZADO A MUST HAVE**

* ✅ Scheduling automático de repasos (intervalos: 1, 3, 7, 14, 30 días)  
* ✅ Registro en DB (tabla review\_tasks)  
* ✅ **Dashboard muestra repasos pendientes por fecha**  
* ✅ Micro-sesiones de repaso rápido (15 min)  
* ✅ **Si score \< 70% → Reprogramar para estudio completo (no solo repaso)**  
* ✅ Marcar concepto como "necesita re-estudio"

### **Database**

* ✅ Todas las tablas core: users, disciplines, materials, concepts, sessions, session\_concepts, evaluations, session\_ratings, **review\_tasks**, session\_events

### **Dashboard**

* ✅ Lista de disciplinas con stats  
* ✅ Acceso rápido a "Iniciar Sesión"  
* ✅ **Sección destacada: "Repasos pendientes hoy"** ← ACTUALIZADO  
* ✅ **Contador de repasos por fecha (hoy, mañana, esta semana)**  
* ✅ Lista de últimas 5 sesiones

### **Autenticación**

* ✅ Login simple hardcodeado (user\_id=1) para uso personal

---

## **🟡 SHOULD HAVE \- Post-MVP (Fase 2\)**

### **Edición Manual de Sesiones**

* ✅ Modificar plan generado antes de iniciar  
* ✅ Agregar/quitar conceptos  
* ✅ Reordenar actividades

### **Cuadernos Digitales**

* ✅ Exportación MD de cada sesión

### **Código en Evaluaciones**

* ✅ Preguntas tipo "escribir código" (solo para Python)

### **Analytics Básicos**

* ✅ Gráfico de scores over time  
* ✅ Total de horas estudiadas  
* ✅ Streak de días consecutivos

### **Context Tracking**

* ✅ Registro de dónde estudias / nivel de energía  
* ✅ Análisis de patrones

---

## **🟢 NICE TO HAVE \- Futuro (Fase 3+)**

### **Selección de Principios Neurocientíficos ← NUEVA IDEA**

✅ UI de checkboxes pre-sesión:  
 Aplicar principios:☑ Working Memory (máx 3-4 conceptos)☑ Active Recall (evaluación al final)☐ Spaced Repetition (programar repasos)☑ Interleaving (mezclar con repasos)☐ Desirable Difficulty (aumentar dificultad)

*   
* ✅ El prompt a Gemini se ajusta según selección  
* ✅ Si deschecka "Spaced Repetition" → No se programan repasos automáticos  
* ✅ Si deschecka "Working Memory" → Puede cargar más de 4 conceptos (no recomendado pero posible)

**Justificación**: Educativo y da control al usuario. Útil para experimentar.

**Implementación**:

def generate\_session(..., principles\_config):  
    prompt\_additions \= \[\]  
      
    if not principles\_config\['working\_memory'\]:  
        prompt\_additions.append("No hay límite de conceptos por sesión")  
      
    if not principles\_config\['active\_recall'\]:  
        prompt\_additions.append("No incluir evaluación al final")  
      
    \# ... etc

### **Test de Pre-requisitos (CLEP-style) ← NUEVA IDEA**

* ✅ Si concepto tiene prerequisitos no cubiertos → Opción: "Evaluar conocimiento previo"  
* ✅ Generación de test con Gemini sobre el prerequisito  
* ✅ Si aprueba (ej. \>80%) → Marcar prerequisito como "validado"  
* ✅ Permitir continuar con el concepto avanzado

**Justificación**: Útil si el usuario ya sabe algo pero no lo estudió en el sistema.

**Flujo**:

Usuario quiere estudiar: "Recursión"  
Sistema detecta: Prerequisito "Funciones" no cubierto

┌─────────────────────────────────────┐  
│ ⚠️  Prerequisito no cubierto        │  
│                                     │  
│ "Recursión" requiere conocer:      │  
│ • Funciones                         │  
│                                     │  
│ \[Estudiar "Funciones" primero\]      │  
│ \[Evaluar mi conocimiento previo\]    │  
│ \[Continuar de todas formas\]         │  
└─────────────────────────────────────┘

Si elige "Evaluar" → Quiz de 5 preguntas sobre Funciones  
Si aprueba → Marca "Funciones" como conocido (sin haber estudiado)

### **Control Parental/Docente ← NUEVA IDEA**

* ✅ Rol "supervisor" que puede:  
  * Ver progreso de estudiante  
  * Asignar material obligatorio  
  * Bloquear/desbloquear disciplinas  
  * Recibir reportes semanales  
  * Validar que el estudiante completó sesiones (no solo las marcó como completas)

**Justificación**: Para uso educativo familiar o con alumnos.

**Casos de uso**:

* Padre que supervisa estudio de hijo  
* Tutor que monitorea estudiantes  
* Auto-control (modo "mentor estricto")

### **Roadmaps**

* ✅ Chat con Gemini para construir roadmap  
* ✅ Visualización de progreso

### **Interleaving Interdisciplinario**

* ✅ Detección automática de conexiones  
* ✅ Generación de ejercicios integrados

### **Analytics Avanzados**

* ✅ Curva de retención  
* ✅ Heatmap de horarios óptimos

### **Notificaciones**

* ✅ Alertas de repasos pendientes

### **Modo Consolidación Nocturna**

* ✅ Repaso de 10 min antes de dormir

### **UI/UX Polish**

* ✅ Drag & drop uploads  
* ✅ Modo oscuro  
* ✅ Atajos de teclado

---

## **⚪ WON'T HAVE (descartado para roadmap)**

### **Videos de YouTube**

* ❌ Transcripción y análisis  
* **Razón**: Complejidad vs beneficio. PDFs cubren el 80% de casos de uso.

### **Web Scraping**

* ❌ Extracción de páginas web  
* **Razón**: Muy frágil (cada sitio es distinto), PDFs son más confiables.

### **Integración con LMS externos**

* ❌ Import desde Moodle, Canvas

### **App móvil nativa**

* ❌ iOS/Android app

### **Reconocimiento de voz**

* ❌ Dictar notas / respuestas orales

### **IA de Tutor Conversacional**

* ❌ Chat permanente que responde dudas

---

## **📊 MVP ACTUALIZADO \- Scope Definitivo**

### **Features incluidas en MVP (38 features):**

**Core (30):**

* Disciplinas básicas  
* Upload texto \+ **PDFs**  
* Análisis Gemini  
* Sesiones completas con timer \+ fases  
* Evaluaciones MC \+ explicación  
* Rating post-sesión  
* Database completa

**Spaced Repetition (8):** ← AGREGADO

* Scheduling automático  
* Review tasks en DB  
* Dashboard con repasos pendientes  
* Micro-sesiones de repaso  
* Lógica adaptativa (falla → re-estudio)  
* Contador de repasos por fecha  
* Marcar conceptos como "necesita refuerzo"  
* Evaluación en repasos

### **Duración estimada: 3-4 semanas full-time (6-8 part-time)**

**Breakdown por semana:**

**Semana 1: Setup \+ Disciplinas \+ Material**

* Setup proyecto (Flask, DB, estructura)  
* CRUD disciplinas  
* Upload texto \+ PDF (PyPDF2/pdfplumber)  
* Gemini analysis \+ preview

**Semana 2: Sesiones \+ Timer**

* Session planner (Gemini integration)  
* Templates de sesión activa  
* Timer.js con fases  
* Persistence de eventos (pausas, completado)

**Semana 3: Evaluaciones \+ Rating \+ Spaced Rep**

* Evaluation generator  
* Scoring system  
* Post-sesión rating  
* **Scheduling de review tasks**  
* **Lógica de repasos adaptativos**

**Semana 4: Dashboard \+ Repasos \+ Polish**

* **Dashboard con repasos pendientes**  
* **Micro-sesiones de repaso**  
* **Flow completo: sesión → repaso → re-estudio**  
* Testing end-to-end  
* Fixes y refinamiento

---

## **🎯 DETALLE: Spaced Repetition en MVP**

### **Implementación técnica:**

#### **1\. Después de completar sesión:**

\# En app.py \- session\_review route

@app.route('/session/review/\<int:session\_id\>', methods=\['POST'\])  
def session\_review(session\_id):  
    \# ... guardar rating ...  
      
    \# Programar spaced repetition  
    session \= db.get\_session(session\_id)  
    session\_plan \= json.loads(session\['session\_plan'\])  
      
    \# Solo para conceptos NUEVOS (no repasos)  
    new\_concepts \= session\_plan\['new\_concepts'\]  
      
    for concept in new\_concepts:  
        schedule\_spaced\_repetition\_for\_concept(  
            concept\_id=concept\['id'\],  
            base\_date=datetime.now()  
        )  
      
    return jsonify({...})

def schedule\_spaced\_repetition\_for\_concept(concept\_id, base\_date):  
    """Crea 5 tareas de repaso en intervalos óptimos"""  
    intervals \= \[1, 3, 7, 14, 30\]  \# días  
      
    for interval in intervals:  
        due\_date \= base\_date \+ timedelta(days=interval)  
          
        db.insert\_review\_task({  
            'concept\_id': concept\_id,  
            'due\_date': due\_date.date(),  
            'duration\_minutes': 15,  
            'review\_type': 'spaced\_repetition',  
            'status': 'pending'  
        })

#### **2\. Dashboard muestra repasos:**

\# En app.py \- dashboard route

@app.route('/dashboard')  
def dashboard():  
    user\_id \= 1  
      
    \# Repasos pendientes  
    today \= datetime.now().date()  
      
    reviews\_today \= db.get\_reviews\_by\_date(user\_id, today)  
    reviews\_tomorrow \= db.get\_reviews\_by\_date(user\_id, today \+ timedelta(days=1))  
    reviews\_this\_week \= db.get\_reviews\_by\_date\_range(  
        user\_id,   
        today,   
        today \+ timedelta(days=7)  
    )  
      
    return render\_template('dashboard.html',  
                         reviews\_today=reviews\_today,  
                         reviews\_tomorrow=reviews\_tomorrow,  
                         reviews\_this\_week\_count=len(reviews\_this\_week),  
                         ...)

\<\!-- En templates/dashboard.html \--\>

\<div class="card border-warning mb-4"\>  
    \<div class="card-header bg-warning text-dark"\>  
        \<h5\>🔔 Repasos Pendientes\</h5\>  
    \</div\>  
    \<div class="card-body"\>  
        {% if reviews\_today %}  
            \<div class="alert alert-warning"\>  
                \<strong\>HOY:\</strong\> {{ reviews\_today|length }} repasos programados  
                \<a href="{{ url\_for('reviews\_today') }}" class="btn btn-sm btn-warning float-end"\>  
                    Ver repasos  
                \</a\>  
            \</div\>  
              
            \<ul class="list-group mb-3"\>  
            {% for review in reviews\_today\[:3\] %}  
                \<li class="list-group-item d-flex justify-content-between align-items-center"\>  
                    \<div\>  
                        \<strong\>{{ review.concept\_name }}\</strong\>  
                        \<br\>  
                        \<small class="text-muted"\>{{ review.discipline\_name }}\</small\>  
                    \</div\>  
                    \<a href="{{ url\_for('quick\_review', review\_task\_id=review.id) }}"   
                       class="btn btn-sm btn-primary"\>  
                        Repasar (15 min)  
                    \</a\>  
                \</li\>  
            {% endfor %}  
            \</ul\>  
              
            {% if reviews\_today|length \> 3 %}  
                \<small class="text-muted"\>+ {{ reviews\_today|length \- 3 }} más\</small\>  
            {% endif %}  
        {% else %}  
            \<p class="text-muted mb-0"\>✅ No hay repasos programados para hoy\</p\>  
        {% endif %}  
          
        {% if reviews\_tomorrow %}  
            \<hr\>  
            \<small class="text-muted"\>  
                \<strong\>Mañana:\</strong\> {{ reviews\_tomorrow|length }} repasos  
            \</small\>  
        {% endif %}  
          
        {% if reviews\_this\_week\_count \> 0 %}  
            \<br\>  
            \<small class="text-muted"\>  
                \<strong\>Esta semana:\</strong\> {{ reviews\_this\_week\_count }} repasos totales  
            \</small\>  
        {% endif %}  
    \</div\>  
\</div\>

#### **3\. Micro-sesión de repaso:**

@app.route('/review/quick/\<int:review\_task\_id\>')  
def quick\_review(review\_task\_id):  
    """Repaso rápido de 15 min"""  
    user\_id \= 1  
      
    review\_task \= db.get\_review\_task(review\_task\_id)  
    concept \= db.get\_concept(review\_task\['concept\_id'\])  
      
    \# Obtener material original  
    material \= db.get\_material(concept\['material\_id'\])  
      
    \# Crear micro-sesión  
    session\_id \= db.insert\_session({  
        'user\_id': user\_id,  
        'discipline\_id': concept\['discipline\_id'\],  
        'planned\_duration': 15,  
        'session\_type': 'spaced\_repetition',  
        'status': 'in\_progress',  
        'start\_time': datetime.now(),  
        'session\_plan': json.dumps({  
            'review\_concepts': \[concept\],  
            'phases': \[  
                {'name': 'Repaso Rápido', 'duration': 10},  
                {'name': 'Evaluación', 'duration': 5}  
            \]  
        })  
    })  
      
    \# Generar evaluación solo para este concepto  
    evaluation \= eval\_generator.generate\_evaluation(  
        concepts=\[concept\],  
        difficulty\_target=3,  \# Media  
        question\_count=5      \# Solo 5 preguntas  
    )  
      
    evaluation\_id \= db.insert\_evaluation\_session({  
        'session\_id': session\_id,  
        'questions': json.dumps(evaluation\['questions'\])  
    })  
      
    return render\_template('quick\_review.html',  
                         session\_id=session\_id,  
                         review\_task=review\_task,  
                         concept=concept,  
                         material\_excerpt=material\['content\_text'\]\[:500\],  \# Resumen  
                         evaluation\_id=evaluation\_id,  
                         questions=evaluation\['questions'\])

#### **4\. Lógica adaptativa (falla → re-estudio):**

@app.route('/review/complete/\<int:review\_task\_id\>', methods=\['POST'\])  
def complete\_review(review\_task\_id):  
    """Completar repaso con lógica adaptativa"""  
    data \= request.json  
    score \= data\['score'\]  
      
    review\_task \= db.get\_review\_task(review\_task\_id)  
    concept \= db.get\_concept(review\_task\['concept\_id'\])  
      
    \# Marcar tarea como completada  
    db.update\_review\_task(review\_task\_id, {  
        'status': 'completed',  
        'completed\_session\_id': data\['session\_id'\]  
    })  
      
    \# LÓGICA ADAPTATIVA  
    if score \< 0.7:  \# Falló el repaso  
        \# 1\. Cancelar repasos futuros de este concepto  
        db.cancel\_future\_reviews(concept\['id'\])  
          
        \# 2\. Marcar concepto como "necesita re-estudio"  
        db.mark\_concept\_for\_restudy(concept\['id'\])  
          
        \# 3\. Programar sesión completa (no micro-repaso)  
        db.insert\_review\_task({  
            'concept\_id': concept\['id'\],  
            'due\_date': datetime.now().date() \+ timedelta(days=2),  
            'duration\_minutes': 30,  \# Sesión más larga  
            'review\_type': 'remedial',  
            'status': 'pending'  
        })  
          
        message \= "⚠️ Score bajo detectado. Este concepto necesita re-estudio. Programamos una sesión completa en 2 días."  
      
    elif score \>= 0.7 and score \< 0.9:  
        \# Aprobó pero no brillante → Mantener schedule normal  
        message \= "✅ Repaso completado. Siguiente repaso según calendario."  
      
    else:  \# score \>= 0.9  
        \# Excelente → Acelerar siguiente repaso (skip one)  
        next\_review \= db.get\_next\_review\_for\_concept(concept\['id'\])  
        if next\_review:  
            db.delete\_review\_task(next\_review\['id'\])  
            message \= "🎉 ¡Excelente\! Dominaste este concepto. Omitimos el próximo repaso."  
      
    return jsonify({  
        'success': True,  
        'score': score,  
        'message': message,  
        'redirect': url\_for('dashboard')  
    })

#### **5\. DB Queries necesarias:**

\# En models/database.py

def get\_reviews\_by\_date(self, user\_id, date):  
    """Repasos programados para una fecha específica"""  
    query \= """  
        SELECT   
            rt.id,  
            rt.concept\_id,  
            rt.due\_date,  
            rt.duration\_minutes,  
            c.name as concept\_name,  
            d.name as discipline\_name  
        FROM review\_tasks rt  
        JOIN concepts c ON rt.concept\_id \= c.id  
        JOIN disciplines d ON c.discipline\_id \= d.id  
        WHERE rt.status \= 'pending'  
          AND rt.due\_date \= ?  
          AND d.user\_id \= ?  
        ORDER BY rt.due\_date, d.name  
    """  
    return self.execute\_query(query, (date, user\_id))

def get\_reviews\_by\_date\_range(self, user\_id, start\_date, end\_date):  
    """Repasos en un rango de fechas"""  
    query \= """  
        SELECT \* FROM review\_tasks rt  
        JOIN concepts c ON rt.concept\_id \= c.id  
        JOIN disciplines d ON c.discipline\_id \= d.id  
        WHERE rt.status \= 'pending'  
          AND rt.due\_date BETWEEN ? AND ?  
          AND d.user\_id \= ?  
    """  
    return self.execute\_query(query, (start\_date, end\_date, user\_id))

def cancel\_future\_reviews(self, concept\_id):  
    """Cancelar repasos futuros de un concepto (cuando falla)"""  
    query \= """  
        UPDATE review\_tasks  
        SET status \= 'cancelled'  
        WHERE concept\_id \= ?  
          AND status \= 'pending'  
          AND due\_date \> DATE('now')  
    """  
    self.execute\_update(query, (concept\_id,))

def mark\_concept\_for\_restudy(self, concept\_id):  
    """Marcar concepto como necesitando re-estudio"""  
    query \= """  
        UPDATE concepts  
        SET needs\_restudy \= 1,  
            last\_failed\_date \= DATE('now')  
        WHERE id \= ?  
    """  
    self.execute\_update(query, (concept\_id,))

---

## **✅ CONFIRMACIÓN FINAL**

**MVP incluye:**

1. ✅ Disciplinas  
2. ✅ Upload texto \+ **PDFs**  
3. ✅ Análisis Gemini  
4. ✅ Sesiones con timer \+ fases  
5. ✅ Evaluaciones  
6. ✅ Rating post-sesión  
7. ✅ **Spaced repetition completo** (scheduling, dashboard, micro-sesiones, adaptativo)

**NO incluye (próximas fases):**

* ❌ YouTube / Web scraping (won't have)  
* ❌ Edición de sesiones  
* ❌ Cuadernos digitales  
* ❌ Roadmaps  
* ❌ Interleaving interdisciplinario  
* ❌ Analytics avanzados

**Nice to have guardados para futuro:**

* 💡 Control parental/docente  
* 💡 Selección de principios neurocientíficos  
* 💡 Test de pre-requisitos (CLEP-style)

---

## **🚀 ¿Arrancamos?**

**Próximo paso:**

1. **Plan detallado semana por semana** (con tareas específicas)  
2. **Empezar a escribir código** (setup inicial)  
3. **Otra cosa que necesites clarificar**

¿Qué preferís?

