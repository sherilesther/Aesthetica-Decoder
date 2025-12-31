"""
Aesthetica Decoder - Backend API
Main FastAPI application for outfit aesthetic analysis
"""

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Optional
import io
from PIL import Image
import numpy as np

from models.segmentation import SegmentationEngine
from models.aesthetic_classifier import AestheticClassifier
from models.explanation import AestheticExplanation

app = FastAPI(title="Aesthetica Decoder API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize models (lazy loading)
segmentation_engine = None
aesthetic_classifier = None
explanation_engine = None


def get_models():
    """Lazy load models on first request"""
    global segmentation_engine, aesthetic_classifier, explanation_engine
    if segmentation_engine is None:
        segmentation_engine = SegmentationEngine()
    if aesthetic_classifier is None:
        aesthetic_classifier = AestheticClassifier()
    if explanation_engine is None:
        explanation_engine = AestheticExplanation()
    return segmentation_engine, aesthetic_classifier, explanation_engine


class AestheticResult(BaseModel):
    name: str
    confidence: float
    explanation: str
    historical_context: str
    cultural_signals: List[str]


class AnalysisResponse(BaseModel):
    aesthetics: List[AestheticResult]
    segmentation_mask: Optional[str] = None  # Base64 encoded mask
    processing_time: float


@app.get("/")
async def root():
    return {"message": "Aesthetica Decoder API", "version": "1.0.0"}


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.post("/analyze", response_model=AnalysisResponse)
async def analyze_outfit(file: UploadFile = File(...)):
    """
    Analyze an outfit image and return aesthetic classification
    """
    import time
    start_time = time.time()
    
    # Validate file type
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")
    
    try:
        # Read image
        contents = await file.read()
        image = Image.open(io.BytesIO(contents)).convert("RGB")
        
        # Validate minimum resolution
        if image.size[0] < 256 or image.size[1] < 256:
            raise HTTPException(
                status_code=400, 
                detail="Image resolution too low. Minimum 256x256 required."
            )
        
        # Get models
        seg_engine, classifier, explainer = get_models()
        
        # Step 1: Semantic segmentation
        segmentation_mask = seg_engine.segment(image)
        
        # Step 2: Aesthetic classification
        aesthetic_scores = classifier.classify(image, segmentation_mask)
        
        # Step 3: Generate explanations
        results = []
        for aesthetic_name, confidence in aesthetic_scores:
            explanation_data = explainer.get_explanation(aesthetic_name)
            results.append(AestheticResult(
                name=aesthetic_name,
                confidence=confidence,
                explanation=explanation_data["explanation"],
                historical_context=explanation_data["historical_context"],
                cultural_signals=explanation_data["cultural_signals"]
            ))
        
        processing_time = time.time() - start_time
        
        return AnalysisResponse(
            aesthetics=results,
            segmentation_mask=None,  # Can be encoded if needed
            processing_time=processing_time
        )
    
    except HTTPException:
        # Re-raise HTTP exceptions as-is
        raise
    except Exception as e:
        # Log the full error for debugging
        import traceback
        error_trace = traceback.format_exc()
        print(f"Error processing image: {error_trace}")
        raise HTTPException(status_code=500, detail=f"Processing error: {str(e)}")


@app.get("/aesthetics")
async def list_aesthetics():
    """Get list of all supported aesthetics"""
    _, _, explainer = get_models()
    return explainer.list_all_aesthetics()


@app.get("/aesthetics/{aesthetic_name}")
async def get_aesthetic_details(aesthetic_name: str):
    """Get detailed information about a specific aesthetic"""
    _, _, explainer = get_models()
    try:
        return explainer.get_explanation(aesthetic_name)
    except KeyError:
        raise HTTPException(status_code=404, detail="Aesthetic not found")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

