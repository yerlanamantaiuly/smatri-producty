import os
import io
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
from google import genai
from google.genai import types
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])

app = FastAPI()


@app.post("/classify")
async def classify(file: UploadFile = File(...)):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Нужно загрузить изображение")

    contents = await file.read()
    image = Image.open(io.BytesIO(contents))

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            image,
            (
                "Внимательно посмотри на изображение. "
                "Есть ли на нём банка Red Bull (любого вида — оригинал, sugar free, editions)? "
                "Ответь СТРОГО одним из двух вариантов: RED BULL или НЕ RED BULL. "
                "Никаких других слов."
            )
        ]
    )

    result = response.text.strip().upper()
    is_redbull = "RED BULL" in result and "НЕ" not in result

    return JSONResponse({"result": result, "is_redbull": is_redbull})


app.mount("/", StaticFiles(directory="static", html=True), name="static")
