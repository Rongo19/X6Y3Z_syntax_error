import os
from flask import Flask, render_template, request, jsonify
from ingest import get_joints_with_embeddings, get_top_k
import google.generativeai as genai

app = Flask(__name__)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    GEMINI_API_KEY = "AIzaSyBzzSR_ad0_UDx1__KHzbhGGY-cf7X1-qU"  # fallback for local dev
    print("[WARNING] Using hardcoded Gemini API key. Remove before production.")

genai.configure(api_key=GEMINI_API_KEY)
generation_model = genai.GenerativeModel("gemini-pro")
joints = get_joints_with_embeddings("seed_data.csv")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    query = data.get("query", "")
    top_joints = get_top_k(query, joints)
    # Prepare context for RAG
    context = "\n".join([
        f"Name: {j.name}, Area: {j.area}, One-liner: {j.one_liner}, Signature dish: {j.signature_dish}, Est. price: {j.est_price_inr} INR"
        for j in top_joints
    ])
    prompt = f"You are a Pune/PCMC street-food recommender. Given the user query: '{query}', and the following context:\n{context}\nReturn up to 3 recommendations as strict JSON with keys: name, area, one_liner, signature_dish, est_price_inr."
    response = generation_model.generate_content(prompt)
    # Extract JSON from response
    import re, json
    match = re.search(r'\{.*\}', response.text, re.DOTALL)
    if match:
        try:
            recommendations = json.loads(match.group())
        except Exception:
            recommendations = []
    else:
        recommendations = []
    return jsonify({"recommendations": recommendations})

if __name__ == "__main__":
    app.run(debug=True)
