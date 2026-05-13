# Red Bull Detector 🐂

Загрузи фото — узнаем, Red Bull это или нет.

Веб-приложение на FastAPI + Google Gemini 2.5 Flash. Отправляешь картинку, модель смотрит и отвечает: **RED BULL** или **НЕ RED BULL**.

## Demo

| RED BULL ✅ | НЕ RED BULL ❌ |
|:-----------:|:--------------:|
| ![redbull detected](images/redbull1.PNG) | ![not redbull](images/redbull2.PNG) |

## Stack

- **Backend**: Python, FastAPI
- **AI**: Google Gemini 2.5 Flash (`gemini-2.5-flash`)
- **Frontend**: Vanilla JS, drag & drop

## Getting started

### 1. Clone

```bash
git clone https://github.com/your-username/redbull-detector.git
cd redbull-detector
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up API key

Get a free API key at [Google AI Studio](https://aistudio.google.com/apikey), then:

```bash
cp .env.example .env
# Edit .env and paste your key
```

### 4. Run

```bash
uvicorn main:app --reload
```

Open [http://localhost:8000](http://localhost:8000).

## How it works

1. User uploads an image via drag & drop or file picker
2. Image is sent to `/classify` endpoint
3. FastAPI passes it to Gemini 2.5 Flash with a strict prompt
4. Model responds with `RED BULL` or `НЕ RED BULL`
5. UI shows the result with animation

## License

MIT
