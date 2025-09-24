import json
import numpy as np
from mysql.connector import Error
from typing import List, Any, Optional

def search_documents(db_connection: Any, query: str, embedder: Any, k_top: int = 5) -> List[str]:
    """
    Mencari dokumen yang relevan dari database berdasarkan cosine similarity.
    
    Catatan: Perhitungan similarity di sisi Python bisa menjadi lambat pada dataset besar.
    Untuk performa optimal, pertimbangkan database yang mendukung pencarian vektor native.
    """
    retrieved_texts = []
    if not all([db_connection, query, embedder]):
        return retrieved_texts

    try:
        # 1. Buat embedding untuk query
        query_embedding = embedder.encode(query)

        # 2. Ambil semua data dari database
        cursor = db_connection.cursor()
        cursor.execute("SELECT text, embedding FROM documents")
        all_docs = cursor.fetchall()
        cursor.close()

        if not all_docs:
            print("⚠️ Peringatan: Tidak ada dokumen di database.")
            return []

        # 3. Hitung cosine similarity
        doc_similarities = []
        for doc_text, stored_embedding_str in all_docs:
            stored_embedding = np.array(json.loads(stored_embedding_str))
            similarity = np.dot(query_embedding, stored_embedding) / (np.linalg.norm(query_embedding) * np.linalg.norm(stored_embedding))
            doc_similarities.append((similarity, doc_text))

        # 4. Urutkan dan ambil top-k dokumen
        doc_similarities.sort(key=lambda x: x[0], reverse=True)
        
        print("\n--- Konteks Relevan Ditemukan ---")
        for i in range(min(k_top, len(doc_similarities))):
            similarity, doc_text = doc_similarities[i]
            print(f"  - Skor: {similarity:.4f} | Teks: {doc_text[:80]}...")
            retrieved_texts.append(doc_text)
            
    except Error as err:
        print(f"❌ Error saat mencari dokumen: {err}")
    except Exception as e:
        print(f"❌ Error tak terduga saat pencarian: {e}")
        
    return retrieved_texts

def generate_response(query: str, context_list: List[str], model: Any) -> str:
    """Membuat respons dari Gemini berdasarkan query dan konteks."""
    if not model:
        return "Model AI tidak siap."
    if not context_list:
        return "Maaf, saya tidak dapat menemukan informasi yang relevan di basis data pengetahuan saya untuk menjawab pertanyaan Anda."
    
    context_str = "\n---\n".join(context_list)
    prompt = f"""
    Anda adalah asisten virtual yang sangat ramah dan profesional.
    Tugas Anda adalah menjawab pertanyaan pengguna HANYA berdasarkan informasi dari "KONTEKS" yang diberikan.
    Jangan menambah informasi di luar konteks. Jika jawaban tidak ada di konteks, katakan dengan jujur.

    --- KONTEKS ---
    {context_str}
    --- AKHIR KONTEKS ---

    PERTANYAAN PENGGUNA:
    {query}

    JAWABAN ANDA:
    """
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"❌ Error saat generate respons dari Gemini: {e}")
        return "Maaf, terjadi masalah saat saya mencoba berpikir. Silakan coba lagi."

def get_rag_response(db_conn: Any, query: str, model: Any, embedder: Any) -> Optional[str]:
    """Orkestrasi alur RAG: search -> generate."""
    if not all([db_conn, query, model, embedder]):
        print("❌ get_rag_response dibatalkan karena ada komponen yang hilang.")
        return None
    
    contexts = search_documents(db_conn, query.lower(), embedder)
    bot_response = generate_response(query, contexts, model)
    return bot_response
