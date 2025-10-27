from fastapi import FastAPI, Query
from query_engine import process_question
import uvicorn

app = FastAPI(title="AgriClimate Q&A System")

@app.get("/ask")
def ask(question: str = Query(..., description="Your natural language question")):
    answer, sources = process_question(question)
    return {"question": question, "answer": answer, "sources": sources}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
