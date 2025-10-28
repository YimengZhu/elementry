from fastapi import APIRouter

router = APIRouter()

@router.get("/analyze")
async def analyze_file():
    return {"message": "Analysis endpoint"}

@router.get("/models")
async def get_models():
    return {"message": "Models endpoint"}

@router.post("/upload")
async def upload_file():
    return {"message": "File upload endpoint"}