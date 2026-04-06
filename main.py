from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import sqlite3
import os

app = FastAPI()

# --- TAMBAHAN BARU: Kunci Keselamatan CORS ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Membenarkan semua laman web akses API ini
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def cari_tafsir_db(key_ayat: str):
    db_path = 'tafsir.db' 
    if not os.path.exists(db_path):
        return None
        
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Guna table 'tafsir' dan column 'text'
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
