import json
import pandas as pd
from mysql.connector import Error
from typing import Any, Dict, Tuple

def process_and_embed_file(db_connection: Any, embedder: Any, file_stream: Any, filename: str) -> Tuple[bool, str]:
    """
    Membaca file (CSV/JSON), membuat embedding, dan menyimpannya ke database.
    Mengembalikan status sukses dan pesan.
    """
    try:
        file_extension = filename.split('.')[-1].lower()

        if file_extension == 'csv':
            df = pd.read_csv(file_stream)
        elif file_extension == 'json':
            df = pd.read_json(file_stream)
        else:
            return False, "Format file tidak didukung. Harap gunakan CSV atau JSON."

        # Asumsi kolom bernama 'pertanyaan' dan 'jawaban'
        if not all(col in df.columns for col in ['pertanyaan', 'jawaban']):
            return False, "File harus memiliki kolom 'pertanyaan' dan 'jawaban'."

        cursor = db_connection.cursor()
        successful_inserts = 0

        for _, row in df.iterrows():
            try:
                text_to_embed = f"Pertanyaan: {row['pertanyaan']}. Jawaban: {row['jawaban']}"
                embedding_list = embedder.encode(text_to_embed).tolist()
                embedding_str = json.dumps(embedding_list)
                
                sql = "INSERT INTO documents (text, embedding) VALUES (%s, %s)"
                cursor.execute(sql, (text_to_embed, embedding_str))
                successful_inserts += 1
            except Exception as e:
                print(f"⚠️ Gagal memproses baris: {row}. Error: {e}")
        
        db_connection.commit()
        cursor.close()
        
        message = f"Berhasil! {successful_inserts} dari {len(df)} data baru telah dipelajari."
        return True, message

    except Error as db_err:
        if db_connection:
            db_connection.rollback()
        return False, f"Error Database: {db_err}"
    except Exception as e:
        return False, f"Error saat memproses file: {e}"
