import sqlite3

class Database:
    def __init__(self, db_name='synapso.db'):
        self.db_name = db_name
        self.conn = sqlite3.connect(self.db_name)
        self.cursor = self.conn.cursor()

    def create_tables(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS disciplines (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT
            )
        ''')
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS materials (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                discipline_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                FOREIGN KEY (discipline_id) REFERENCES disciplines (id)
            )
        ''')
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS concepts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                material_id INTEGER NOT NULL,
                concept TEXT NOT NULL,
                FOREIGN KEY (material_id) REFERENCES materials (id)
            )
        ''')
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                discipline_id INTEGER NOT NULL,
                start_time TEXT NOT NULL,
                end_time TEXT,
                status TEXT NOT NULL,
                FOREIGN KEY (discipline_id) REFERENCES disciplines (id)
            )
        ''')
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS session_concepts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id INTEGER NOT NULL,
                concept_id INTEGER NOT NULL,
                FOREIGN KEY (session_id) REFERENCES sessions (id),
                FOREIGN KEY (concept_id) REFERENCES concepts (id)
            )
        ''')
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS session_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id INTEGER NOT NULL,
                event_type TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                FOREIGN KEY (session_id) REFERENCES sessions (id)
            )
        ''')
        self.conn.commit()

    def create_discipline(self, name, description):
        self.cursor.execute('''
            INSERT INTO disciplines (name, description)
            VALUES (?, ?)
        ''', (name, description))
        self.conn.commit()
        return self.cursor.lastrowid

    def get_all_disciplines(self):
        self.cursor.execute('''
            SELECT * FROM disciplines
        ''')
        return self.cursor.fetchall()

    def get_discipline(self, discipline_id):
        self.cursor.execute('''
            SELECT * FROM disciplines WHERE id = ?
        ''', (discipline_id,))
        return self.cursor.fetchone()

    def update_discipline(self, discipline_id, name, description):
        self.cursor.execute('''
            UPDATE disciplines
            SET name = ?, description = ?
            WHERE id = ?
        ''', (name, description, discipline_id))
        self.conn.commit()

    def delete_discipline(self, discipline_id):
        self.cursor.execute('''
            DELETE FROM disciplines WHERE id = ?
        ''', (discipline_id,))
        self.conn.commit()

    def create_material(self, discipline_id, title, content):
        self.cursor.execute('''
            INSERT INTO materials (discipline_id, title, content)
            VALUES (?, ?, ?)
        ''', (discipline_id, title, content))
        self.conn.commit()
        return self.cursor.lastrowid

    def create_concept(self, material_id, concept):
        self.cursor.execute('''
            INSERT INTO concepts (material_id, concept)
            VALUES (?, ?)
        ''', (material_id, concept))
        self.conn.commit()
        return self.cursor.lastrowid

    def close(self):
        self.conn.close()
