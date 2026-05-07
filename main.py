from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from query_vastu import search_rules, build_context, generate_answer

app = FastAPI()

# ✅ CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Request schema
class QueryRequest(BaseModel):
    query: str

# ✅ API route (THIS WAS MISSING)
@app.post("/chat")
def chat(req: QueryRequest):
    results = search_rules(query=req.query)
    context = build_context(results)
    answer = generate_answer(req.query, context)

    return {"answer": answer}