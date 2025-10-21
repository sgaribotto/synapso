# Plan de Trabajo: Synapso MVP

Este plan de trabajo detalla las tareas para el desarrollo del MVP de Synapso, basado en las especificaciones técnicas y el cronograma del proyecto.

## Semana 1: Configuración, Disciplinas y Material

*   **Objetivo:** Establecer la estructura del proyecto, la base de datos y las funcionalidades básicas para la gestión de disciplinas y la ingesta de material.

*   **Tareas:**
    *   [ ] **Configuración del Proyecto:**
        *   [ ] Crear la estructura de directorios (`synapso`, `models`, `services`, `templates`, `static`, `exports`).
        *   [ ] Inicializar el proyecto Flask (`app.py`).
        *   [ ] Configurar la base de datos SQLite (`models/database.py`).
        *   [ ] Crear el archivo `requirements.txt` con las dependencias iniciales (`Flask`, `google-generativeai`, `PyPDF2`).
    *   [ ] **Módulo de Disciplinas:**
        *   [ ] Implementar el CRUD (Crear, Leer, Actualizar, Borrar) para las disciplinas.
        *   [ ] Crear la tabla `disciplines` en la base de datos.
        *   [ ] Desarrollar la vista para listar las disciplinas (`templates/disciplines.html`).
        *   [ ] Implementar la funcionalidad para crear una nueva disciplina.
    *   [ ] **Ingesta de Material:**
        *   [ ] Implementar la subida de archivos PDF y la extracción de texto con `PyPDF2`.
        *   [ ] Permitir la entrada de texto manual.
        *   [ ] Integrar la API de Gemini para el análisis de texto (`services/content_processor.py`).
        *   [ ] Crear la tabla `materials` y `concepts` en la base de datos.
        *   [ ] Desarrollar la vista para la subida de material (`templates/upload_material.html`).
        *   [ ] Implementar la vista previa del análisis de Gemini antes de guardar el material.

## Semana 2: Sesiones y Temporizador

*   **Objetivo:** Desarrollar el núcleo de la aplicación: la generación y gestión de sesiones de estudio.

*   **Tareas:**
    *   [ ] **Planificador de Sesiones:**
        *   [ ] Implementar el `SessionPlanner` (`services/session_planner.py`) para generar planes de estudio con Gemini.
        *   [ ] Crear la tabla `sessions` y `session_concepts` en la base de datos.
        *   [ ] Desarrollar la vista de configuración pre-sesión (`templates/start_session.html`).
    *   [ ] **Sesión Activa:**
        *   [ ] Crear el template para la sesión activa (`templates/session_active.html`).
        *   [ ] Implementar el temporizador con fases en JavaScript (`static/js/timer.js`).
        *   [ ] Añadir la funcionalidad de pausa y reanudación.
        *   [ ] Implementar la finalización anticipada de una sesión.
        *   [ ] Registrar los eventos de la sesión (pausa, fin, etc.) en la tabla `session_events`.

## Semana 3: Evaluaciones, Calificaciones y Spaced Repetition

*   **Objetivo:** Añadir las funcionalidades de evaluación, feedback del usuario y el sistema de repetición espaciada.

*   **Tareas:**
    *   [ ] **Generador de Evaluaciones:**
        *   [ ] Implementar el `EvaluationGenerator` (`services/evaluation_generator.py`) para crear evaluaciones con Gemini.
        *   [ ] Crear la tabla `evaluations` en la base de datos.
        *   [ ] Desarrollar la vista para las evaluaciones (`templates/evaluation.html`).
        *   [ ] Implementar el sistema de puntuación.
    *   [ ] **Calificación Post-Sesión:**
        *   [ ] Crear la tabla `session_ratings` en la base de datos.
        *   [ ] Desarrollar la vista para la calificación de la sesión (`templates/session_review.html`).
        *   [ ] Implementar el análisis de metacognición (confianza vs. puntuación).
    *   [ ] **Spaced Repetition:**
        *   [ ] Crear la tabla `review_tasks` en la base de datos.
        *   [ ] Implementar la programación automática de repasos después de una sesión.
        *   [ ] Implementar la lógica para reprogramar repasos si el usuario falla una evaluación.

## Semana 4: Dashboard, Repasos y Pulido

*   **Objetivo:** Unir todas las funcionalidades en el dashboard, implementar las micro-sesiones de repaso y realizar pruebas exhaustivas.

*   **Tareas:**
    *   [ ] **Dashboard:**
        *   [ ] Desarrollar el template del dashboard (`templates/dashboard.html`).
        *   [ ] Mostrar la lista de disciplinas y estadísticas.
        *   [ ] Mostrar los repasos pendientes para el día.
        *   [ ] Añadir un contador de repasos por fecha.
    *   [ ] **Micro-sesiones de Repaso:**
        *   [ ] Implementar la lógica para las sesiones de repaso rápido.
        *   [ ] Crear una vista para las micro-sesiones.
    *   [ ] **Pruebas y Pulido:**
        *   [ ] Realizar pruebas end-to-end del flujo completo: desde la ingesta de material hasta el repaso espaciado.
        *   [ ] Corregir errores y refinar la interfaz de usuario.
        *   [ ] Asegurar que la autenticación simple (usuario hardcodeado) funcione correctamente.
