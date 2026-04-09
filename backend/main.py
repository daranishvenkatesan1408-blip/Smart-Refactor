from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware

from analyzer import analyze_code
from refactor import refactor_code
from tester import test_code

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze")
async def analyze(file: UploadFile = File(None), code: str = Form(None)):
    content = (await file.read()).decode() if file else code
    issues = analyze_code(content)
    return {"issues": issues}


@app.post("/refactor")
async def refactor(file: UploadFile = File(None), code: str = Form(None)):
    content = (await file.read()).decode() if file else code

    issues = analyze_code(content)
    new_code = refactor_code(content)
    result = test_code(content, new_code)

    score = max(60, 100 - len(issues) * 10)

    return {
        "issues": issues,
        "refactored_code": new_code,
        "test_result": result,
        "score": score
    }