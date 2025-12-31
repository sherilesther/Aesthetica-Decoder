# Aesthetica Decoder User Guide

> **Welcome!** This guide will help you understand and use Aesthetica Decoder — a smart application that looks at outfit photos and tells you what fashion "vibes" or aesthetics they represent.

---

## Table of Contents

- [Getting Started](#getting-started)
  - [What Does This Do?](#what-does-this-do)
  - [System Requirements](#system-requirements)
  - [Installation](#installation)
  - [Running the Application](#running-the-application)
  - [Uploading and Analyzing Images](#uploading-and-analyzing-images)
  - [Understanding Your Results](#understanding-your-results)
  - [Common Questions](#common-questions)
- [How It Works](#how-it-works)
  - [The Big Picture](#the-big-picture)
  - [Understanding Machine Learning](#understanding-machine-learning)
  - [The Pipeline Architecture](#the-pipeline-architecture)
  - [Image Processing Steps](#image-processing-steps)
  - [The Classification Models](#the-classification-models)
  - [Why This Approach?](#why-this-approach)

---

## Getting Started

### What Does This Do?

Aesthetica Decoder is like having a fashion expert look at an outfit photo and tell you what style influences it has. Instead of just saying "that's a jacket and jeans," it identifies cultural and aesthetic movements like:

- **Y2K Revival** (early 2000s nostalgia)
- **Gorpcore** (outdoor/hiking-inspired urban wear)
- **Dark Academia** (scholarly, vintage, literary vibes)
- **Cyber-Fairy** (futuristic meets whimsical)
- And 11 more aesthetics!

**Real-world use cases:**
- Fashion enthusiasts exploring their personal style
- Content creators analyzing outfit trends
- Stylists researching aesthetic combinations
- Anyone curious about what "vibe" their outfit gives off

---

### System Requirements

Before installing, make sure your computer has:

**Required Software:**
- **Python 3.8 or higher** (The backend brain of the app)
  - Check: Open a terminal and type `python3 --version`
  - Download from [python.org](https://www.python.org/) if needed
  
- **Node.js 18.17.0 or higher** (Powers the website interface)
  - Check: Type `node --version` in terminal
  - Download from [nodejs.org](https://nodejs.org/) or use [nvm](https://github.com/nvm-sh/nvm) to manage versions

**Recommended:**
- At least 4GB of RAM (for processing images)
- 1GB of free disk space
- A modern web browser (Chrome, Firefox, Edge, or Safari)

**Optional (for faster processing):**
- NVIDIA GPU with CUDA support (makes image analysis 5-10x faster)

---

### Installation

We offer two installation methods: **automated** (easiest) or **manual** (more control).

#### Option 1: Automated Setup (Recommended)

1. **Download the project** to your computer
2. **Open a terminal** and navigate to the project folder:
   ```bash
   cd /path/to/Aesthetica Decoder
   ```
3. **Run the setup script:**
   ```bash
   chmod +x setup.sh
   ./setup.sh
   ```

The script will:
- Create a virtual environment (isolated Python workspace)
- Install all required Python packages
- Install all required Node.js packages
- Verify everything is ready to run

**If you get a Node.js version error:**
```bash
# Install nvm (Node Version Manager)
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash
# Install Node.js 18
nvm install 18
nvm use 18
# Try setup again
./setup.sh
```

#### Option 2: Manual Setup

**Backend Setup:**
```bash
cd backend

# Create virtual environment
python3 -m venv venv

# Activate it (Mac/Linux)
source venv/bin/activate
# On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

**Frontend Setup:**
```bash
cd frontend

# Install dependencies
npm install
```

---

### Running the Application

The app has two parts that work together: a **backend** (processes images) and a **frontend** (the website you interact with). Both must be running.

**Think of it like a restaurant:** The frontend is the dining room where customers order, and the backend is the kitchen where chefs prepare the food. You need both!

#### Step 1: Start the Backend Server

Open a terminal:
```bash
cd backend
source venv/bin/activate  # Activate the virtual environment
uvicorn main:app --reload
```

**What you should see:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

✅ **Backend is ready when you see this!**

**Leave this terminal window open** — closing it stops the backend.

#### Step 2: Start the Frontend Server

Open a **second terminal** (keep the first one running):
```bash
cd frontend
npm run dev
```

**What you should see:**
```
ready - started server on 0.0.0.0:3000, url: http://localhost:3000
```

✅ **Frontend is ready!**

#### Step 3: Open in Your Browser

Navigate to: **http://localhost:3000**

You should see the Aesthetica Decoder homepage!

**Quick Health Check:**
Visit http://localhost:8000/health in your browser. If you see `{"status":"healthy"}`, the backend is working correctly.

---

### Uploading and Analyzing Images

#### Method 1: Upload an Image File

1. **Click "Upload Image"** or drag and drop an image into the upload area
2. **Select a photo** from your computer
3. **Wait 1-3 seconds** while the system analyzes it
4. **View your results!** (See "Understanding Your Results" below)

**Supported formats:** JPG, PNG  
**Recommended size:** At least 512×512 pixels for best accuracy  
**Maximum size:** 10MB

#### Method 2: Use Your Camera (Optional)

1. **Click "Use Camera"** button
2. **Allow camera access** when your browser asks
3. **Position yourself/object** in front of the camera
4. **Click "Capture"** to take a photo
5. **Analyze** the captured image

**Troubleshooting camera issues:**
- Make sure you allowed camera permissions
- Use `http://localhost:3000` (not `127.0.0.1`)
- Close other apps using your camera
- Try a different browser if issues persist

#### What Makes a Good Image?

**✅ Good images:**
- Clear, well-lit photos
- Full outfit visible (head to toe or torso view)
- Subject fills most of the frame
- Front-facing or 3/4 angle
- Minimal background clutter

**❌ Images that may not work well:**
- Very blurry or dark photos
- Outfit is tiny in the frame
- Extreme angles or cropped body parts
- Heavy filters that change colors dramatically

---

### Understanding Your Results

After analysis, you'll see several pieces of information:

#### 1. **Aesthetic Breakdown** (The Main Results)

This shows the different aesthetic "flavors" detected in the outfit, with **confidence percentages** that add up to 100%.

**Example result:**
```
Streetwear: 45%
Y2K Revival: 30%
Normcore: 15%
Minimalist: 10%
```

**What this means:**
- **Primary aesthetic (45%):** The dominant vibe is streetwear
- **Secondary influence (30%):** Strong Y2K elements
- **Minor influences (15%, 10%):** Touches of normcore and minimalist styles

**Think of it like a recipe:** If you're making a smoothie, it might be 50% banana, 30% strawberry, 15% spinach, and 5% honey. All ingredients are present, but some dominate the flavor more than others.

#### 2. **Aesthetic Explanations**

For each detected aesthetic, you'll see:

**Historical Context:** Where and when this style originated  
**Cultural Signals:** What this aesthetic communicates or represents  
**Key Elements:** Typical colors, garments, or visual markers

**Example (Y2K Revival):**
- **Era:** Early 2000s nostalgia, popularized 2018-present
- **Signals:** Playful, nostalgic, internet-native
- **Elements:** Low-rise bottoms, bright colors, metallic fabrics, tiny sunglasses

This helps you understand **why** the system made its classification!

#### 3. **Confidence Scores**

Higher percentages = the model is more confident in that aesthetic.

- **40%+:** Strong, clear representation
- **20-40%:** Moderate influence
- **10-20%:** Minor hints or secondary elements
- **Below 10%:** Barely detectable

**Note:** Fashion is inherently hybrid! Most outfits blend multiple aesthetics, so seeing 3-5 different styles is completely normal and expected.

---

### Common Questions

#### Q: What image formats are supported?
**A:** JPG and PNG files. Most smartphone photos work perfectly.

#### Q: What aesthetics can be detected?
**A:** The system recognizes 15 aesthetics:
- Y2K Revival, Gorpcore, Cyber-Fairy, Dark Academia, Cottagecore
- Minimalist, Streetwear, Vintage, Techwear, Normcore
- Grunge, Preppy, Bohemian, Athleisure, Goth

Click "Aesthetic Explorer" in the app to see detailed descriptions of each!

#### Q: How long does processing take?
**A:** Usually 1-3 seconds. First analysis after starting the app may take 5-10 seconds as models load into memory.

#### Q: What affects accuracy?
**A:** Several factors:
- **Image quality:** Clear, well-lit photos work best
- **Outfit visibility:** Full outfit view is ideal
- **Aesthetic clarity:** Some styles are easier to classify than others
- **Mixed styles:** Intentionally hybrid outfits will show multiple aesthetics

#### Q: Why does my clearly goth outfit show 30% streetwear?
**A:** Many aesthetics share visual elements! Modern goth often incorporates streetwear silhouettes (oversized hoodies, chunky sneakers). The AI picks up on these overlaps, which reflects how real-world fashion works.

#### Q: Can I analyze fashion from magazines or Instagram?
**A:** Yes! As long as the outfit is clearly visible and the image meets format requirements.

#### Q: Is my data stored or shared?
**A:** No. Images are processed locally on your computer and deleted immediately after analysis. Nothing is sent to external servers or saved without your explicit action (like clicking "Save Results").

#### Q: The backend won't start. Help!
**A:** Try these steps:
```bash
# 1. Make sure you're in the right directory
cd backend

# 2. Activate virtual environment
source venv/bin/activate

# 3. Check if dependencies are installed
pip install -r requirements.txt

# 4. Try starting again
uvicorn main:app --reload
```

If errors persist, check that Python 3.8+ is installed: `python3 --version`

#### Q: Getting "Connection refused" errors?
**A:** This means the frontend can't reach the backend. Make sure:
1. Backend terminal is still running
2. You see "Uvicorn running on http://127.0.0.1:8000"
3. Test the health endpoint: http://localhost:8000/health

---

## How It Works

This section explains the "magic" behind Aesthetica Decoder for those curious about machine learning, computer vision, and AI.

### The Big Picture

**At its core, Aesthetica Decoder is a pattern recognition system.** Just like you learned to recognize different dog breeds by seeing many examples, our AI has learned to recognize fashion aesthetics by processing visual patterns.

**The journey of an image through our system:**

```
📷 Upload Image
    ↓
🔍 Preprocessing (clean and prepare)
    ↓
🧠 AI Model Analysis (extract patterns)
    ↓
🏷️ Classification (assign aesthetic labels)
    ↓
📊 Results Display (show you the answers)
```

Let's break down each step!

---

### Understanding Machine Learning

**What is machine learning?**

Imagine teaching a child to identify animals. You don't write explicit rules like "if it has 4 legs and barks, it's a dog." Instead, you show them many pictures of dogs, and their brain learns the patterns automatically.

Machine learning works similarly:
1. **Training:** Feed the computer thousands of examples
2. **Pattern Recognition:** The computer finds common patterns
3. **Inference:** When shown something new, it compares against learned patterns
4. **Prediction:** It outputs what it thinks it recognizes

**Our specific challenge:**

Fashion aesthetics are **subjective and fluid** — not like identifying concrete objects (cat vs. dog). An outfit can blend multiple aesthetics. That's why our system uses **multi-label classification**, meaning it can assign multiple aesthetic tags to one outfit, each with a confidence score.

---

### The Pipeline Architecture

Our system has **three main components** working together:

#### 1. **Segmentation Engine** (Optional Pre-processing)
**What it does:** Separates the outfit from the background  
**Why it matters:** Focuses analysis on clothing, not backgrounds

**Analogy:** Before grading an essay, you'd want to separate the actual writing from doodles in the margins. Segmentation does this for images.

**Technical:** Uses edge detection and morphological operations to identify garment boundaries. Think of it like tracing the outline of clothes in a photo.

#### 2. **Aesthetic Classifier** (The Brain)
**What it does:** Analyzes the image and assigns aesthetic labels  
**Why it matters:** This is where the actual "style detection" happens

**We use three possible classification methods** (configured in settings):

- **CLIP (Current Default):** Zero-shot learning — can classify without specific training
- **Fine-tuned Model:** Custom-trained on fashion datasets — more accurate but requires training data
- **Heuristic Fallback:** Rule-based system — fast but less sophisticated

More on these below!

#### 3. **Explanation Engine** (The Storyteller)
**What it does:** Provides cultural/historical context for detected aesthetics  
**Why it matters:** Helps you understand *why* classifications were made

**Analogy:** A wine expert doesn't just say "this is a Merlot" — they explain the flavor notes, region, and characteristics. Our explanation engine does this for fashion.

**Technical:** Maintains a curated knowledge base mapping each aesthetic to:
- Historical origins and evolution
- Cultural signals and social context
- Visual markers (colors, silhouettes, textures)

---

### Image Processing Steps

Let's follow a photo through the system in detail:

#### Step 1: Image Upload
Your browser sends the image to the backend server as a file upload.

#### Step 2: Preprocessing
**What happens:**
- Image is **loaded into memory** as a PIL Image object (a Python-friendly format)
- **Resized to 224×224 pixels** (the standard input size for most vision models)
- **Normalized** — pixel values are scaled to a standard range

**Why resize?** Neural networks expect consistent input sizes. Think of it like standardized test forms — they all need to be the same size to be scanned properly.

**Why normalize?** Ensures all images are on the same "scale." Like converting all temperatures to Celsius before comparing them.

#### Step 3: Segmentation (Optional)
**What happens:**
- Convert image to grayscale
- Detect edges using gradient detection algorithms
- Apply morphological operations (erosion, dilation) to refine garment boundaries
- Create a "mask" highlighting clothing regions

**Analogy:** Like using a green screen in movies — you isolate the subject from the background.

**Current status:** The production version uses heuristic edge detection. For higher accuracy, you could integrate trained segmentation models like DeepFashion2.

#### Step 4: Feature Extraction
The AI model extracts **features** — high-level patterns like:
- **Color palettes** (earthy tones, neon brights, monochromes)
- **Textures** (smooth, distressed, technical fabrics)
- **Silhouettes** (oversized, fitted, layered)
- **Visual complexity** (busy patterns, minimalist, ornate)

**Analogy:** When you describe a person, you don't list every atom — you say "tall, blonde, wearing blue." Features are the AI's high-level descriptors.

**Technical:** Deep learning models automatically learn which features matter through training. Early layers detect simple patterns (edges, colors), deeper layers detect complex patterns (garment types, style elements).

#### Step 5: Classification
The model compares extracted features against learned patterns for each aesthetic.

**Output:** A probability distribution across all 15 aesthetics.

**Example raw output:**
```
Y2K Revival: 0.42
Streetwear: 0.28
Normcore: 0.15
Minimalist: 0.08
... (remaining aesthetics sum to 0.07)
```

These probabilities are normalized to percentages and shown to you!

#### Step 6: Explanation Retrieval
For each significant aesthetic (usually anything above 10%), the system fetches:
- Historical context
- Cultural signals
- Key visual elements

This is pulled from a pre-written knowledge base, not generated by AI.

---

### The Classification Models

We support **three classification approaches**. Think of them as different ways to recognize aesthetics:

#### 🎯 **Method 1: CLIP (Current Default)**

**What is CLIP?**
CLIP (Contrastive Language-Image Pre-training) is a model developed by OpenAI that understands both images and text. It was trained on 400 million image-text pairs from the internet.

**How it works:**
1. We provide text prompts for each aesthetic (e.g., "a photo of a Y2K Revival fashion outfit")
2. CLIP compares the uploaded image against all 15 text prompts
3. It outputs similarity scores for each aesthetic
4. We normalize these to percentages

**Why use CLIP?**
- ✅ **Zero-shot learning:** Works immediately without custom training
- ✅ **Semantic understanding:** Understands cultural concepts, not just visual patterns
- ✅ **Versatile:** Can be adapted to new aesthetics by changing text prompts
- ❌ **Not fashion-specific:** Wasn't trained exclusively on fashion data
- ❌ **Slower:** Takes 1-2 seconds per image

**Analogy:** CLIP is like a well-read person who has seen a lot of fashion content online and can make educated guesses about styles, even if they're not a professional stylist.

#### 🔬 **Method 2: Fine-Tuned Model (Optional)**

**What is it?**
A custom neural network trained specifically on fashion aesthetic images.

**Supported architectures:**
- **ResNet50:** 50-layer deep convolutional network, industry standard
- **EfficientNet-B3:** Newer architecture optimized for accuracy and efficiency

**How it works:**
1. You provide a training dataset (photos organized by aesthetic)
2. The training script teaches the model to recognize patterns in each aesthetic
3. After training, the model can classify new images it's never seen

**Why use fine-tuned models?**
- ✅ **Fashion-specific:** Learns directly from fashion images, not general internet photos
- ✅ **Faster:** ~0.5 seconds per image after loading
- ✅ **Customizable:** You control the training data and can emphasize certain aesthetics
- ❌ **Requires training data:** You need 50-200+ labeled images per aesthetic
- ❌ **Training time:** Takes hours/days depending on dataset size and hardware

**Analogy:** This is like hiring a fashion expert who studied your exact aesthetic preferences and learned specifically what you care about.

**To use this method:**
1. Collect training images (see TRAINING_GUIDE.md)
2. Train the model: `python models/train_classifier.py --data_dir data/`
3. Update `config.py` to use fine-tuned model
4. Restart the backend

#### 🛠️ **Method 3: Heuristic (Fallback)**

**What is it?**
A rule-based system that uses hand-written logic to classify images.

**How it works:**
1. Extract visual features (dominant colors, edge density, brightness)
2. Apply explicit rules (e.g., "if 40%+ black pixels and high edge density → Goth")
3. Assign aesthetic scores based on matched rules

**Why use heuristics?**
- ✅ **Instant:** No model loading, extremely fast
- ✅ **Explainable:** Every decision is based on explicit logic
- ✅ **No dependencies:** Works without large AI models
- ❌ **Less accurate:** Can't capture nuanced patterns like AI models
- ❌ **Brittle:** Struggles with edge cases and hybrid aesthetics

**Analogy:** Like a checklist system — "if it has these 3 things, it's probably this style." Works for clear-cut cases, struggles with subtlety.

**When it's used:**
- As a fallback if CLIP or fine-tuned models fail to load
- For rapid prototyping and debugging
- When running on resource-constrained systems

---

### Why This Approach?

#### Design Decision 1: Multi-Label Classification

**Question:** Why not pick one single aesthetic?

**Answer:** Real-world fashion is hybrid! Modern outfits routinely blend multiple aesthetics. A single-label system would force artificial choices and miss nuance.

**Example:** A Tech-Techwear outfit might legitimately be 40% Techwear, 35% Minimalist, 25% Streetwear. All three labels are correct and meaningful.

#### Design Decision 2: Confidence Percentages

**Question:** Why show percentages instead of just labels?

**Answer:** Percentages communicate **certainty and proportion**:
- Shows which aesthetics are dominant vs. minor
- Indicates model confidence (high percentages = high confidence)
- Helps users understand hybrid compositions

**Think of weather forecasts:** "70% chance of rain" is more useful than "might rain."

#### Design Decision 3: Default to CLIP

**Question:** Why use CLIP by default instead of training a custom model immediately?

**Answer:** 
- **Accessibility:** Users can run the system immediately without collecting training data
- **Flexibility:** Easy to add new aesthetics by changing text prompts
- **Reasonable accuracy:** CLIP's semantic understanding works surprisingly well for fashion

For production deployments with specific needs, fine-tuned models offer better accuracy.

#### Design Decision 4: Segmentation as Optional

**Question:** Why not always segment garments first?

**Answer:**
- **Speed:** Segmentation adds processing time
- **Accuracy trade-off:** Current heuristic segmentation may introduce errors
- **Contextual information:** Background/setting sometimes contributes to aesthetic (e.g., grunge photos often have casual, unpolished settings)

Advanced users can enable/improve segmentation for focused garment analysis.

#### Design Decision 5: Explainability

**Question:** Why include cultural/historical explanations?

**Answer:** Fashion aesthetics are **cultural artifacts**, not just visual patterns. Understanding *why* something is classified a certain way:
- **Builds trust** in the system
- **Educates users** about fashion history
- **Makes results actionable** (you learn what signals to amplify/reduce)

**Technical note:** Explanations are manually curated, not AI-generated, ensuring accuracy and cultural sensitivity.

---

## 🎓 **Key Takeaways**

### For Users:
- Upload clear, well-lit outfit photos for best results
- Multiple aesthetics = normal! Fashion is inherently hybrid
- Higher percentages = stronger representation of that aesthetic
- Explore the cultural context to understand the "why" behind classifications

### For Developers:
- The system uses a modular architecture: segmentation → classification → explanation
- Three classification methods available: CLIP (default), fine-tuned models, heuristics
- CLIP offers zero-shot learning with good semantic understanding
- Fine-tuned models provide better accuracy but require training data
- Multi-label classification better represents real-world fashion than single labels
- Explainability through curated knowledge base builds user trust

---

## 🔮 **What's Next?**

Want to dive deeper?

- **Browse all aesthetics:** Click "Aesthetic Explorer" in the app
- **Train a custom model:** See `TRAINING_GUIDE.md` for instructions
- **Understand model implementation:** Read `VISION_MODEL_IMPLEMENTATION.md`
- **Add new aesthetics:** Modify `aesthetic_classifier.py` and `explanation.py`

Have questions? Check the [troubleshooting section](#common-questions) or explore the technical documentation in the project repository.

---

**Remember:** Aesthetics are subjective, fluid, and culturally situated. This tool is designed to **spark conversation and exploration**, not to provide definitive labels. Fashion is art, and art is meant to be interpreted! 🎨
