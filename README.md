# AI Social Media Content Generation Agent

A complete social media content generation application powered by three AI agents:

## 🤖 Agent Architecture

1. **Trend Spotter Agent** - Scrapes Google Trends for India to find trending topics
2. **Content Strategist Agent** - Generates creative social media posts for brands
3. **Approval Dashboard Agent** - Web interface for reviewing and approving content

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- 8GB+ RAM (for Stable Diffusion model)
- NVIDIA GPU with CUDA (optional, for faster image generation)

### Installation

1. **Install PyTorch (choose based on your system):**

   **For CUDA (NVIDIA GPU):**
   ```bash
   pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
   ```

   **For CPU only:**
   ```bash
   pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
   ```

2. **Install other dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

   **Note:** First startup will download the Stable Diffusion model (~4GB), which may take several minutes.

4. **Open your browser:**
   Navigate to `http://localhost:5000`

## 📁 Project Structure

```
Agent/
├── app.py                 # Flask backend with all three agents
├── templates/
│   └── index.html        # Frontend dashboard
├── static/
│   └── style.css         # Modern dark theme styling
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🎯 Features

- **Real-time Trend Scraping**: Fetches actual trending topics from Hyderabad/India sources
- **Local AI Image Generation**: Uses Stable Diffusion model for creating unique images
- **Multi-source Trend Detection**: Scrapes Google Trends, news sites, and social media
- **AI-Powered Content Generation**: Creates platform-specific posts for X (Twitter) and Instagram
- **Brand-Aware Strategy**: Tailored content for Zomato's witty, food-obsessed persona
- **Interactive Approval System**: Click-to-approve interface for content management
- **Responsive Design**: Works on desktop and mobile devices
- **GPU Acceleration**: Supports CUDA for faster image generation

## 🔧 How It Works

1. **Click "Generate Content Ideas"** - Triggers the agent workflow
2. **Trend Spotter Agent** scrapes Google Trends for the latest trending topic
3. **Content Strategist Agent** generates creative posts connecting the trend to Zomato
4. **Approval Dashboard** displays the generated content with approval buttons
5. **Review and approve** posts with a single click

## 🎨 Content Output

Each generated post includes:
- **Platform-specific captions** (X/Twitter and Instagram)
- **Actual generated images** ready for posting (1080x1080 format)
- **Expandable image prompts** showing the AI generation details
- **Strategic hashtags** for maximum reach
- **Marketing reasoning** explaining the strategy

## 🛠️ Customization

### Change the Brand
Edit the `brand_profile` in `app.py`:
```python
brand_profile = {
    "name": "Your Brand",
    "persona": "Your brand's personality and voice"
}
```

### Modify Content Templates
Update the `generate_content()` function in `app.py` to customize the content generation logic.

### Styling
Modify `static/style.css` to change the visual appearance.

## 🌐 API Endpoints

- `GET /` - Main dashboard
- `GET /api/generate-content` - Generates content (returns JSON)

## 📱 Browser Compatibility

- Chrome/Edge 80+
- Firefox 75+
- Safari 13+

## 🔒 Note on Web Scraping

The Trend Spotter Agent includes fallback trending topics in case Google Trends blocks the scraping request. This ensures the application always works for demonstration purposes.

## 🚀 Next Steps

- Add real LLM integration (OpenAI, Anthropic, etc.)
- Implement user authentication
- Add content scheduling features
- Support for more social media platforms
- Database storage for approved content
- Analytics and performance tracking

Enjoy creating AI-powered social media content! 🎉
