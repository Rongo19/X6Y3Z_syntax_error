import os
import csv
import numpy as np
from typing import List, Dict
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise EnvironmentError("GEMINI_API_KEY not found in environment variables.")

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-pro-embeddings")

class Joint:
    def __init__(self, name, area, one_liner, signature_dish, est_price_inr):
        self.name = name
        self.area = area
        self.one_liner = one_liner
        self.signature_dish = signature_dish
        self.est_price_inr = est_price_inr
        self.text = f"{name}, {area}, {one_liner}, {signature_dish}, {est_price_inr}"
        self.embedding = None

def load_joints(csv_path: str) -> List[Joint]:
    joints = []
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            joints.append(Joint(**row))
    return joints

def embed_joints(joints: List[Joint]):
    for joint in joints:
        result = genai.embed_content(model="models/embedding-001", content=joint.text)
        joint.embedding = np.array(result["embedding"])

def get_joints_with_embeddings(csv_path: str) -> List[Joint]:
    joints = load_joints(csv_path)
    embed_joints(joints)
    return joints

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def get_top_k(query: str, joints: List[Joint], k=3) -> List[Joint]:
    result = genai.embed_content(model="models/embedding-001", content=query)
    query_emb = np.array(result["embedding"])
    scored = [(cosine_similarity(query_emb, joint.embedding), joint) for joint in joints]
    scored.sort(reverse=True, key=lambda x: x[0])
    return [joint for _, joint in scored[:k]]

if __name__ == "__main__":
    joints = get_joints_with_embeddings("seed_data.csv")
    print(f"Loaded {len(joints)} joints with embeddings.")
    # Example retrieval
    results = get_top_k("best vada pav in camp", joints)
    for joint in results:
        print(joint.name, joint.area, joint.signature_dish)
