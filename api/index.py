import time
from flask import Flask, request, jsonify, render_template
from config import (
    initialize_database_connection,
    initialize_generative_model,
    initialize_embedding_model
)
from rag_core import get_rag_response
from knowledge_manager import process_and_embed_file

# --- Inisialisasi Aplikasi Flask ---
# Vercel akan mencari variabel 'app' ini.
app = Flask(__name__, static_folder='../static', template_folder='../templates')

# --- Lazy Loading untuk Model dan DB ---
# Ini adalah "cache" sederhana dalam memori untuk menyimpan instance 
# setelah dimuat pertama kali dalam sebuah "warm" instance serverless function.
db_connection = None
generative_model = None
embedding_model = None

def get_db_connection():
    global db_connection
    if db_connection is None or not db_connection.is_connected():
        print("🔌 Initializing new database connection...")
        db_connection = initialize_database_connection()
    return db_connection

def get_generative_model():
    global generative_model
    if generative_model is None:
        print("🧠 Initializing Generative Model...")
        generative_model = initialize_generative_model()
    return generative_model

def get_embedding_model():
    global embedding_model
    if embedding_model is None:
        print("🔍 Initializing Embedding Model...")
        embedding_model = initialize_embedding_model()
    return embedding_model


# --- Definisi Endpoint ---

@app.route('/', methods=['GET'])
def home():
    """Menampilkan halaman utama untuk upload dan chat."""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Endpoint untuk interaksi chatbot."""
    data = request.get_json()
    if not data or 'query' not in data:
        return jsonify({'error': 'Input tidak valid, field "query" dibutuhkan.'}), 400

    user_query = data['query']
    
    start_time = time.time()
    
    # Gunakan fungsi "getter" untuk memastikan model/db siap
    db_conn = get_db_connection()
    model = get_generative_model()
    embedder = get_embedding_model()

    bot_response = get_rag_response(db_conn, user_query, model, embedder)
    elapsed = time.time() - start_time

    if bot_response is None:
        return jsonify({'error': 'Gagal memproses permintaan karena komponen inti tidak siap.'}), 500

    return jsonify({'response': bot_response, 'elapsed_time': f"{elapsed:.2f} detik"})

@app.route('/upload', methods=['POST'])
def upload_knowledge():
    """Endpoint untuk menambah data pengetahuan dari file."""
    if 'file' not in request.files:
        return jsonify({'error': 'Tidak ada file yang diunggah.'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'Nama file kosong.'}), 400

    if file:
        db_conn = get_db_connection()
        embedder = get_embedding_model()
        success, message = process_and_embed_file(db_conn, embedder, file.stream, file.filename)
        if success:
            return jsonify({'message': message}), 200
        else:
            return jsonify({'error': message}), 500

    return jsonify({'error': 'Terjadi kesalahan yang tidak diketahui.'}), 500
