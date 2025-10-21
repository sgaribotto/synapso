# Project: Synapso - Assisted Learning

## Project Overview

This project, named "Synapso", is a web application designed to facilitate learning based on neuroscience principles. It helps users import study materials, generates personalized study sessions, and uses techniques like active recall and spaced repetition to enhance learning and retention.

**Main Technologies:**

*   **Backend:** Python 3.10+ with the Flask web framework.
*   **Frontend:** HTML5, Bootstrap 5, and vanilla JavaScript.
*   **Database:** SQLite3 for data storage.
*   **Core AI:** Google Gemini API for content analysis, session planning, and evaluation generation.

**Architecture:**

The application follows a monolithic web application architecture. The backend, built with Flask, serves a frontend constructed from HTML templates. The system is designed with a service-oriented structure, with distinct components for:
*   **Content Processing:** Ingesting materials like PDFs and text.
*   **Session Planning:** Generating study plans using the Gemini API.
*   **Evaluation Generation:** Creating quizzes and tests on the fly.
*   **Analytics:** Tracking user progress.

The database schema is comprehensively defined, with tables for users, disciplines, materials, concepts, sessions, and more, all normalized to support the application's features.

## Building and Running

The project is in the planning phase and the file structure is not yet implemented. Based on the technical specifications, the following steps will be necessary to run the project once the code is written.

1.  **Install Dependencies:**
    ```bash
    # TODO: Create requirements.txt
    pip install -r requirements.txt
    ```

2.  **Run the Application:**
    ```bash
    # TODO: Create app.py
    flask run
    # or
    python app.py
    ```

## Development Conventions

The technical specification outlines a clear set of conventions for development.

**Directory Structure:**

The project should follow the directory structure laid out in `especificaciones/Synapso - Aprendizaje asistido.md`, which includes:
```
synapso/
├── app.py
├── config.py
├── requirements.txt
├── models/
├── services/
├── templates/
├── static/
└── exports/
```

**Database:**

The database schema is fully specified in the technical documentation. All tables, columns, and relationships are defined and should be implemented as described.

**Frontend:**

The frontend should be built using Bootstrap 5 for styling and vanilla JavaScript for client-side logic. The main HTML structure is defined in `templates/base.html`, and other templates should extend it.
