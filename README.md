# Aesthetica Decoder

A computer vision-powered application that analyzes outfits and classifies them by aesthetic lineage and cultural signals.

> **"Teach machines to see culture, not just clothes."**

## 🎯 Overview

Aesthetica Decoder uses semantic segmentation and multi-label classification to analyze fashion outfits and identify their aesthetic influences (e.g., *Y2K Revival*, *Gorpcore*, *Cyber-Fairy*). Instead of labeling garments as "jacket" or "pants," it quantifies and explains fashion "vibes" with historical and cultural context.

## 🏗️ Architecture

- **Backend**: Python FastAPI with computer vision models
- **Frontend**: Next.js 14 with React and TypeScript
- **Styling**: Tailwind CSS with Framer Motion animations
- **Models**: Semantic segmentation + aesthetic classification (heuristic-based for MVP)

## 📋 System Requirements

- **Python**: 3.8+ (3.13 tested)
- **Node.js**: 18.17.0 or higher (required for Next.js 14)
- **npm**: 8.0.0 or higher

To check your versions:
```bash
python3 --version
node --version
npm --version
```

## 🚀 Quick Start

### Automated Setup

```bash
chmod +x setup.sh
./setup.sh
```

**Note**: If you encounter Node.js version errors, you'll need to upgrade Node.js. You can use [nvm](https://github.com/nvm-sh/nvm) to manage multiple Node.js versions:
```bash
# Install nvm, then:
nvm install 18
nvm use 18
```

### Manual Setup

#### Backend

```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Backend will run on `http://localhost:8000`

#### Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend will run on `http://localhost:3000`

## ✨ Features

### Core Features (P0)
- ✅ **Image Upload**: Drag-and-drop or click to upload outfit images
- ✅ **Live Camera Capture**: Real-time camera access for outfit analysis
- ✅ **Semantic Segmentation**: Pixel-level garment isolation (heuristic-based)
- ✅ **Aesthetic Classification**: Multi-label classification with weighted confidence scores
- ✅ **Aesthetic Explanations**: Historical context and cultural signals for each aesthetic

### Additional Features
- ✅ **Aesthetic Taxonomy Explorer**: Browse all supported aesthetics with detailed information
- ✅ **Save/Share**: Copy results to clipboard or save analysis as text file
- ✅ **Responsive UI**: Modern, mobile-friendly interface with dark mode support

## 🎨 Supported Aesthetics

The system currently supports 15 core aesthetics:

- Y2K Revival
- Gorpcore
- Cyber-Fairy
- Dark Academia
- Cottagecore
- Minimalist
- Streetwear
- Vintage
- Techwear
- Normcore
- Grunge
- Preppy
- Bohemian
- Athleisure
- Goth

## 📊 API Endpoints

- `POST /analyze` - Analyze an outfit image
- `GET /aesthetics` - List all supported aesthetics
- `GET /aesthetics/{name}` - Get detailed information about a specific aesthetic
- `GET /health` - Health check endpoint

## 🔧 Technical Details

### Model Architecture

**Segmentation Engine**: Uses heuristic edge detection and morphological operations. In production, replace with a fine-tuned fashion segmentation model (e.g., DeepFashion2, ModaNet).

**Aesthetic Classifier**: 
- **CLIP (Zero-shot)**: Uses OpenAI's CLIP model for zero-shot aesthetic classification. Works immediately without training.
- **Fine-tuned Model**: Supports ResNet50 or EfficientNet-B3 fine-tuned on fashion aesthetic datasets (see TRAINING_GUIDE.md).
- **Heuristic Fallback**: Rule-based classification as backup if models fail to load.

**Explanation Engine**: Knowledge base with curated historical context and cultural signals for each aesthetic.

### Performance Targets

- Inference time: ≤ 2 seconds per image
- Live camera preview: ≤ 300ms latency (optional phase)

## 🛠️ Development

### Project Structure

```
Aesthetica Decoder/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── models/
│   │   ├── segmentation.py   # Segmentation engine
│   │   ├── aesthetic_classifier.py  # Classification engine
│   │   └── explanation.py   # Explanation engine
│   └── requirements.txt
├── frontend/
│   ├── app/                  # Next.js app directory
│   ├── components/           # React components
│   ├── types/                # TypeScript types
│   └── package.json
└── README.md
```

### Adding New Aesthetics

1. Add aesthetic name to `AestheticClassifier.AESTHETICS` in `backend/models/aesthetic_classifier.py`
2. Add explanation data to `AestheticExplanation.AESTHETIC_DATABASE` in `backend/models/explanation.py`
3. Update classifier heuristics or retrain model

## 📝 Notes

- **MVP Status**: Current implementation uses heuristic-based approaches for segmentation and classification. For production, integrate trained deep learning models.
- **Privacy**: No facial recognition or identity inference. Images are processed but not stored without explicit user consent.
- **Extensibility**: Modular design allows easy replacement of model components.

## 🎯 Roadmap

### Phase 1 — MVP ✅
- Static image upload
- Segmentation + aesthetic classification
- Basic explanation text

### Phase 2 — Enrichment
- Expanded aesthetic taxonomy
- Improved hybrid detection
- Enhanced model accuracy

### Phase 3 — Advanced
- Live camera mode with real-time analysis
- Trend evolution tracking
- Creator tools / mood board export

## 📄 License

This project is part of a professional PRD implementation.

## 🤝 Contributing

This is a reference implementation. For production use, consider:
- Integrating trained fashion segmentation models
- Fine-tuning aesthetic classifiers on labeled datasets
- Adding expert validation workflows
- Implementing model versioning and A/B testing

