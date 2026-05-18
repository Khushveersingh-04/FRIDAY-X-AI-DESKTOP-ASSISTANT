import sqlite3
import chromadb
from config import DB_PATH, CHROMA_DB_PATH
from utils.logger import logger

class MemoryManager:
    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self._init_db()
        
        # Initialize ChromaDB for semantic search of conversations
        self.chroma_client = chromadb.PersistentClient(path=str(CHROMA_DB_PATH))
        self.collection = self.chroma_client.get_or_create_collection(name="conversations")
        logger.info("Memory Manager initialized.")

    def _init_db(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS preferences (
                key TEXT PRIMARY KEY,
                value TEXT
            )
        ''')
        self.conn.commit()

    def set_preference(self, key: str, value: str):
        self.cursor.execute('''
            INSERT OR REPLACE INTO preferences (key, value)
            VALUES (?, ?)
        ''', (key, value))
        self.conn.commit()
        logger.info(f"Saved preference: {key} = {value}")

    def get_preference(self, key: str):
        self.cursor.execute('SELECT value FROM preferences WHERE key = ?', (key,))
        result = self.cursor.fetchone()
        return result[0] if result else None

    def add_conversation(self, role: str, text: str):
        """Adds a message to the semantic search database."""
        # A simple ID based on current count
        doc_id = str(self.collection.count() + 1)
        self.collection.add(
            documents=[text],
            metadatas=[{"role": role}],
            ids=[doc_id]
        )
        logger.debug(f"Added to semantic memory: [{role}] {text}")

    def search_memory(self, query: str, n_results: int = 3):
        """Searches past conversations."""
        if self.collection.count() == 0:
            return []
        
        n_results = min(n_results, self.collection.count())
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        
        retrieved = []
        for i, doc in enumerate(results['documents'][0]):
            meta = results['metadatas'][0][i]
            retrieved.append(f"[{meta['role']}] {doc}")
            
        return retrieved

memory = MemoryManager()
