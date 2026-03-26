# AutoVlogEditor 🎬

Professional automated video editor for talking-head vlogs. Features AI-powered Myanmar transcription, silence removal, cinematic transitions, and visual filters.

## 🌟 Features
- **AI Silence Removal**: Automatically detects and cuts out dead air.
- **AI Subtitles**: Myanmar speech-to-text using Gemini 2.5 Flash Lite.
- **Pro Transitions**: Sunlight, Shutter Dip, White Flash, and more.
- **Cinematic Filters**: Cyberpunk, Golden Hour, Emerald Lake, Noir, etc.
- **Live Preview**: Play back individual cut scenes before rendering.
- **Total Randomizer**: Instantly create a high-energy edit with one click.

---

## 🛠 Prerequisites
You must have the following installed on your system:
1. **Python 3.10+**
2. **FFmpeg** (For video processing)
3. **ImageMagick** (For text/subtitle rendering)

---

## 🚀 Installation Guide

### 🍎 macOS
1. **Install Dependencies**:
   ```bash
   brew install ffmpeg imagemagick
   ```
2. **Clone & Setup**:
   ```bash
   git clone https://github.com/KhantPhyo/AutoVlogEditor.git
   cd AutoVlogEditor
   pip install -r requirements.txt
   ```

### 🪟 Windows
1. **Install Python**: Download from [python.org](https://www.python.org/).
2. **Install FFmpeg**: 
   - Open PowerShell as Admin and run: `winget install ffmpeg`
   - Or download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH.
3. **Install ImageMagick**:
   - Download from [imagemagick.org](https://imagemagick.org/script/download.php#windows).
   - **Crucial**: During installation, check the box **"Install legacy utilities (e.g. convert)"**.
4. **Setup**:
   ```bash
   pip install -r requirements.txt
   ```

### 🐧 Linux (Ubuntu/Debian)
1. **Install Dependencies**:
   ```bash
   sudo apt update
   sudo apt install ffmpeg imagemagick
   ```
2. **Fix Policy** (If TextClip fails):
   Edit `/etc/ImageMagick-6/policy.xml` and change:
   `<policy domain="path" rights="none" pattern="@*" />` to 
   `<policy domain="path" rights="read|write" pattern="@*" />`
3. **Setup**:
   ```bash
   pip install -r requirements.txt
   ```

---

## ⚙️ Configuration
1. Rename `config.example.yaml` to `config.yaml`.
2. Get a Gemini API Key from [Google AI Studio](https://aistudio.google.com/).
3. Paste your key in `config.yaml` or use the **Settings** button in the web dashboard.

## 🏃 How to Run
```bash
python app.py
```
Open `http://127.0.0.1:5001` in your browser.

---

## 📂 Project Structure
- `core/`: Audio analysis, visual effects, and editing logic.
- `static/`: Web assets and generated previews.
- `templates/`: HTML dashboard.
- `assets/sfx/`: Place your `click.wav`, `shutter.wav` here.

## 📄 License
MIT
