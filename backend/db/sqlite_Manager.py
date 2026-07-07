import sqlite3

class SQLiteManager:
    def __init__(self, db_path: str = "chat.db"):
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self._create_tables()

    def _create_tables(self):
        self.conn.executescript("""
        CREATE TABLE IF NOT EXISTS sessions (
            id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            sender TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        );
        """)
        self.conn.commit()
    
    def create_session(self, session_id:str, user_id:str):
        self.conn.execute(
            "INSERT INTO sessions (id, user_id) VALUES (?, ?)",
            (session_id, user_id)
        )
        self.conn.commit()
        
    def add_message(self, session_id:str, sender:str, message:str):
        self.conn.execute(
            "INSERT INTO messages (session_id, sender, message) VALUES (?, ?, ?)",
            (session_id, sender, message)
        )
        self.conn.commit()
        
    def get_last_messages(self, session_id:str, limit:int = 5):
        cursor = self.conn.execute(
            """SELECT sender, message, created_at FROM messages WHERE session_id = ? ORDER BY created_at DESC LIMIT ?""",
            (session_id, limit)
        )
        rows = cursor.fetchall()
        return list(reversed([dict(row) for row in rows]))
    
    def get_session_messages(self, session_id:str):
        cursor = self.conn.execute(
            """SELECT sender, message, created_at FROM messages WHERE session_id = ? ORDER BY created_at ASC""",
            (session_id,)
        )
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
    
    def get_all_messages(self, session_id: str):
        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT sender, message
            FROM messages
            WHERE session_id = ?
            ORDER BY id ASC
        """, (session_id,))

        rows = cursor.fetchall()

        return [
            {"sender": r[0], "text": r[1]}
            for r in rows
        ]
        
    def get_user_sessions(self, user_id: str):
        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT id as session_id
            FROM sessions
            WHERE user_id = ?
            ORDER BY created_at DESC
        """, (user_id,))

        rows = cursor.fetchall()

        return [{"session_id": r[0]} for r in rows]
    
    def count_messages(self,session_id:str):
        cur = self.conn.cursor()
        cur.execute(
            "SELECT COUNT(*) FROM messages WHERE session_id = ?",
            (session_id,)  
        )
        count = cur.fetchone()[0]
        return count