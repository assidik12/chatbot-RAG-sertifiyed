# 🤖 Chatbot RAG (Retrieval-Augmented Generation)

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)
![Gemini](https://img.shields.io/badge/Google-Gemini%20AI-orange.svg)
![MySQL](https://img.shields.io/badge/MySQL-8.0+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

_Sistem chatbot customer service berbasis AI dengan teknologi Retrieval-Augmented Generation untuk memberikan jawaban yang akurat dan kontekstual._

</div>

## 📋 Deskripsi

Chatbot RAG adalah aplikasi customer service berbasis AI yang menggabungkan teknologi **Retrieval-Augmented Generation (RAG)** dengan **Google Gemini AI**. Sistem ini dapat mencari informasi relevan dari database pengetahuan dan memberikan jawaban yang akurat berdasarkan konteks yang ditemukan.

### ✨ Keunggulan

- 🎯 **Akurasi Tinggi**: Menggunakan embedding semantik untuk pencarian dokumen yang relevan
- ⚡ **Respons Cepat**: Optimasi query dan caching untuk performa terbaik
- 🔍 **Pencarian Kontekstual**: Teknologi RAG memastikan jawaban sesuai dengan konteks pertanyaan
- 🛠️ **Mudah Dikonfigurasi**: Setup sederhana dengan environment variables
- 📊 **Dashboard Monitoring**: Tracking performa dan analytics

## 🚀 Fitur Utama

| Fitur                       | Deskripsi                                      |
| --------------------------- | ---------------------------------------------- |
| 🔍 **Semantic Search**      | Pencarian dokumen menggunakan vector embedding |
| 🤖 **AI-Powered Responses** | Jawaban cerdas dari Google Gemini AI           |
| 📚 **Knowledge Base**       | Manajemen database pengetahuan dari CSV        |
| 🔄 **Auto-Update**          | Sinkronisasi otomatis data terbaru             |
| 📱 **REST API**             | Interface API untuk integrasi mudah            |
| 🛡️ **Secure Configuration** | Konfigurasi aman dengan environment variables  |

## 🛠️ Teknologi Stack

- **Backend**: Python 3.8+, Flask
- **AI/ML**: Google Gemini AI, Sentence Transformers (BGE-M3)
- **Database**: MySQL 8.0+
- **Vector Processing**: BAAI/bge-m3 embedding model
- **Environment**: python-dotenv

## 📦 Instalasi

### 1. Clone Repository

```bash
git clone https://github.com/assidik12/chatbot-RAG-sertifiyed.git
cd chatbot-RAG-sertifiyed
```

### 2. Setup Virtual Environment

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Konfigurasi Environment

Buat file `.env` di root directory:

```env
# Database Configuration
DB_HOST=localhost
DB_PORT=3306
DB_USERNAME=your_username
DB_PASSWORD=your_password
DB_DATABASE=chatbot_db

# Google Gemini AI
GEMINI_API_KEY=your_gemini_api_key
```

### 5. Setup Database

```bash
# Import database schema
mysql -u your_username -p chatbot_db < database/schema.sql

# Load initial data
python knowladge_embeding.py
```

## 🎯 Penggunaan

### Menjalankan Server

```bash
python app.py
```

Server akan berjalan di `http://localhost:5000`

### API Endpoints

#### Chat Endpoint

```http
POST /chat
Content-Type: application/json

{
  "query": "Apa jam operasional customer service?"
}
```

**Response:**

```json
{
  "response": "Jam operasional customer service kami adalah Senin-Jumat 08:00-17:00 WIB",
  "elapsed": 1.23
}
```

#### Health Check

```http
GET /
```

### Contoh Penggunaan dengan cURL

```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"query": "Bagaimana cara mengganti password?"}'
```

## 📁 Struktur Proyek

```
chatbot-RAG-sertifiyed/
├── 📄 app.py                 # Flask application
├── 📄 config.py              # Konfigurasi aplikasi
├── 📄 reg_core.py            # Core RAG functionality
├── 📄 knowladge_embeding.py  # Knowledge base embedding
├── 📄 chatbot.py             # CLI chatbot interface
├── 📊 data.csv               # Dataset knowledge base
├── 🔧 requirements.txt       # Python dependencies
├── 🔐 .env.example          # Environment template
└── 📖 README.md             # Dokumentasi
```

## ⚙️ Konfigurasi Lanjutan

### Model Configuration

```python
# config.py
EMBEDDING_MODEL = 'BAAI/bge-m3'
GENERATIVE_MODEL = 'gemini-1.5-flash'
CSV_FILE_PATH = "data/data.csv"
TABLE_NAME = "documents"
```

### Database Schema

```sql
CREATE TABLE documents (
    id INT AUTO_INCREMENT PRIMARY KEY,
    question TEXT,
    answer TEXT,
    embedding BLOB
);
```

## 🔧 Troubleshooting

### Common Issues

**1. Import Error pada Sentence Transformers**

```bash
pip install --upgrade sentence-transformers torch
```

**2. Database Connection Error**

- Periksa kredensial database di file `.env`
- Pastikan MySQL server berjalan
- Verify database permissions

**3. Gemini API Error**

- Pastikan API key valid dan aktif
- Check quota limit di Google AI Studio

### Performance Optimization

**1. Database Indexing**

```sql
CREATE INDEX idx_question ON documents(question(255));
```

**2. Caching Configuration**

```python
# Gunakan Redis untuk caching
pip install redis flask-caching
```

## 📈 Monitoring & Analytics

Monitor performa aplikasi dengan logging bawaan:

- Response time tracking
- Query analytics
- Error monitoring
- Resource usage

## 🤝 Contributing

Kami sangat menghargai kontribusi dari komunitas!

### Cara Berkontribusi:

1. 🍴 Fork repository ini
2. 🌿 Buat branch fitur (`git checkout -b feature/amazing-feature`)
3. 💾 Commit perubahan (`git commit -m 'Add amazing feature'`)
4. 📤 Push ke branch (`git push origin feature/amazing-feature`)
5. 🔄 Buat Pull Request

### Development Setup

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
python -m pytest tests/

# Code formatting
black . && isort .
```

## 📄 License

Proyek ini dilisensikan under MIT License - lihat file [LICENSE](LICENSE) untuk detail.

## 👥 Team

- **Developer**: [assidik12](https://github.com/assidik12)
- **Project**: Chatbot RAG System
- **Contact**: [Email](mailto:sofi.sidik12@gmail.com)

## 🙏 Acknowledgments

- [Google Gemini AI](https://ai.google.dev/) untuk model generative AI
- [BAAI](https://github.com/FlagOpen/FlagEmbedding) untuk BGE-M3 embedding model
- [Flask](https://flask.palletsprojects.com/) untuk web framework
- [Sentence Transformers](https://www.sbert.net/) untuk sentence embedding

---

<div align="center">

**⭐ Jika proyek ini membantu, berikan star di GitHub! ⭐**

Made with ❤️ for better customer service experience

</div>
