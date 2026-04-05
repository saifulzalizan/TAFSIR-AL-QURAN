from fastapi import FastAPI, HTTPException
import sqlite3
import os

app = FastAPI()

# Fungsi untuk mencari data dalam SQLite
def cari_tafsir_db(key_ayat: str):
    # Nama fail mesti sama dengan yang anda muat naik ke GitHub
    db_path = 'tafsir.db' 
    
    if not os.path.exists(db_path):
        return None
        
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Mencari teks berdasarkan ayah_key (Contoh: "1:1")
    query = "SELECT text FROM tafsir WHERE ayah_key = ?"
    cursor.execute(query, (key_ayat,))
    
    result = cursor.fetchone()
    conn.close()
    return result

@app.get("/")
def home():
    return {"status": "API Tafsir Online Aktif", "info": "Gunakan /baca/surah/ayat"}

@app.get("/baca/{sura}/{aya}")
def ambil_ayat(sura: int, aya: int):
    key = f"{sura}:{aya}"
    data = cari_tafsir_db(key)
    
    if data:
        return {
            "rujukan": key,
            "isi_tafsir": data[0]
        }
    else:
        raise HTTPException(status_code=404, detail="Maaf, tafsir tidak dijumpai.")