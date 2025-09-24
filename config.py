import os
import google.generativeai as genai
import mysql.connector
from mysql.connector import Error
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

# Muat environment variables dari file .env
load_dotenv()

# --- Variabel Konfigurasi ---
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

TABLE_NAME = "documents"
EMBEDDING_MODEL_NAME = 'BAAI/bge-m3'
GENERATIVE_MODEL_NAME = 'gemini-1.5-flash'

# --- Fungsi Inisialisasi (Factory Functions) ---

def initialize_database_connection():
    """Membuat dan mengembalikan koneksi database."""
    try:
        db = mysql.connector.connect(
            host=DB_HOST, port=DB_PORT, user=DB_USER,
            password=DB_PASSWORD, database=DB_NAME
        )
        print("✅ Koneksi database berhasil dibuat.")
        
        # Setup tabel jika belum ada
        cursor = db.cursor()
        cursor.execute(f"""
            CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
                id INT AUTO_INCREMENT PRIMARY KEY,
                text TEXT NOT NULL,
                embedding JSON NOT NULL
            );
        """)
        print("   -> Tabel database siap digunakan.")
        cursor.close()
        return db
    except Error as err:
        print(f"❌ FATAL: Error koneksi database: {err}")
        return None

def initialize_generative_model():
    """Mengkonfigurasi dan mengembalikan model generatif Gemini."""
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel(GENERATIVE_MODEL_NAME)
        print("✅ Model Generatif Gemini (gemini-1.5-flash) berhasil dimuat.")
        return model
    except Exception as e:
        print(f"❌ FATAL: Error konfigurasi Gemini: {e}")
        return None

def initialize_embedding_model():
    """Memuat dan mengembalikan model embedding."""
    try:
        embedder = SentenceTransformer(EMBEDDING_MODEL_NAME)
        print(f"✅ Model Embedding ({EMBEDDING_MODEL_NAME}) berhasil dimuat.")
        return embedder
    except Exception as e:
        print(f"❌ FATAL: Error memuat model embedding: {e}")
        return None
