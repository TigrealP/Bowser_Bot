# fastapi_app.py
from fastapi import FastAPI
import uvicorn
from utils.storage import load_images

app = FastAPI(title="FurryBot Image API", description="API que expone las imágenes recolectadas del canal de Discord.")

@app.get("/images")
def get_images():
    """
    Retorna todas las imágenes guardadas por el bot
    """
    images = load_images()
    return {"count": len(images), "images": images}

def run_api():
    uvicorn.run(app, host="0.0.0.0", port=8000)
