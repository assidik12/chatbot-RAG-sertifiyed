import time
from flask import Flask, request, jsonify, render_template
from config import (
    initialize_database_connection,
    initialize_generative_model,
    initialize_embedding_model
)
from rag_core import get_rag_response
from knowledge_manager import process_and_embed_file

# --- Inisialisasi Aplikasi ---
app = Flask(__name__)
print("🚀 Memulai inisialisasi aplikasi chatbot RAG...")

# Inisialisasi komponen utama saat aplikasi dimulai
db_connection = initialize_database_connection()
generative_model = initialize_generative_model()
embedding_model = initialize_embedding_model()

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
    bot_response = get_rag_response(db_connection, user_query, generative_model, embedding_model)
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
        success, message = process_and_embed_file(db_connection, embedding_model, file.stream, file.filename)
        if success:
            return jsonify({'message': message}), 200
        else:
            return jsonify({'error': message}), 500

    return jsonify({'error': 'Terjadi kesalahan yang tidak diketahui.'}), 500

# --- Menjalankan Server ---
if __name__ == '__main__':
    # Pastikan host='0.0.0.0' agar bisa diakses dari luar container/jaringan lokal
    app.run(host='0.0.0.0', port=5000, debug=True)
