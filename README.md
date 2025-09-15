# Khate Raho — Pune/PCMC Street-Food Recommender

## Overview
Khate Raho is a fast MVP Flask app that recommends Pune/PCMC street-food joints using Gemini embeddings and generation. Enter a query (e.g., "best vada pav in Camp") and get up to 3 JSON recommendations.

## Features
- Gemini embeddings for retrieval
- Gemini generation (RAG) for strict JSON output
- Clean chat UI (HTML/CSS/JS)
- In-memory, fast cosine search
- Demo-ready with ngrok

## Setup
1. **Clone repo & install dependencies**
   ```powershell
   python -m venv venv; venv\Scripts\activate
   pip install flask google-generativeai numpy
   ```
2. **Get Gemini API Key**
   - Set `GEMINI_API_KEY` in your environment:
     ```powershell
     $env:GEMINI_API_KEY="your-key-here"
     ```
3. **Run the app**
   ```powershell
   python app.py
   ```
4. **Expose with ngrok**
   - Download ngrok from [ngrok.com](https://ngrok.com/)
   - Run:
     ```powershell
     ngrok http 5000
     ```
   - Share the public URL for demo.

## Files
- `seed_data.csv` — Street-food joints
- `ingest.py` — Embedding & retrieval logic
- `app.py` — Flask backend & API
- `templates/index.html` — UI
- `static/chat.js` — Chat frontend

## Notes
- Only 10–30 joints for speed
- All retrieval is in-memory
- Gemini API key is required

## Example Query
> "Suggest iconic breakfast places near FC Road."

---
Made for Think Prompt Hackathon, Pune 🚀
