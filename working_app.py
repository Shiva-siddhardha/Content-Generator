#!/usr/bin/env python3
"""
AI Social Media Content Generator
Generate trending Zomato-style social media content with real-time news, AI-generated images, and memes
"""
from flask import Flask, jsonify, render_template_string
import requests
import json
import random
import os
import time
from datetime import datetime

app = Flask(__name__)

# Ensure static/images directory exists
os.makedirs('static/images', exist_ok=True)

# Load environment variables
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API Keys from environment variables
GNEWS_API_KEY = os.getenv('GNEWS_API_KEY', 'your_gnews_api_key_here')
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', 'your_openai_api_key_here')
HUGGINGFACE_API_KEY = os.getenv('HUGGINGFACE_API_KEY', 'your_huggingface_api_key_here')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', 'your_gemini_api_key_here')

# IMGFLIP API for meme generation
IMGFLIP_USERNAME = os.getenv('IMGFLIP_USERNAME', 'your_imgflip_username')
IMGFLIP_PASSWORD = os.getenv('IMGFLIP_PASSWORD', 'your_imgflip_password')

def create_placeholder_image(text, filename):
    """Create placeholder image"""
    print(f"🎨 Creating placeholder: {filename}")
    try:
        from PIL import Image, ImageDraw, ImageFont
        
        width, height = 1024, 1024
        img = Image.new('RGB', (width, height), color='#FF6B6B')
        draw = ImageDraw.Draw(img)
        
        try:
            font = ImageFont.truetype("arial.ttf", 60)
        except:
            font = ImageFont.load_default()
        
        # Add Zomato branding
        draw.text((50, 50), "Zomato", font=font, fill='white')
        
        # Add main text
        words = text.split()
        lines = []
        current_line = []
        
        for word in words:
            current_line.append(word)
            line_text = ' '.join(current_line)
            bbox = draw.textbbox((0, 0), line_text, font=font)
            if bbox[2] > width - 100:
                if len(current_line) > 1:
                    current_line.pop()
                    lines.append(' '.join(current_line))
                    current_line = [word]
                else:
                    lines.append(word)
                    current_line = []
        
        if current_line:
            lines.append(' '.join(current_line))
        
        # Draw text
        y_start = height // 2 - (len(lines) * 35) // 2
        for line in lines[:4]:
            bbox = draw.textbbox((0, 0), line, font=font)
            x = (width - bbox[2]) // 2
            draw.text((x, y_start), line, font=font, fill='white')
            y_start += 70
        
        # Save image
        image_path = f'static/images/{filename}'
        img.save(image_path)
        print(f"✅ Placeholder saved: {filename}")
        return f'/static/images/{filename}'
        
    except Exception as e:
        print(f"❌ Placeholder creation failed: {e}")
        return None

def generate_image_with_huggingface(prompt, filename):
    """Generate image using Hugging Face"""
    print(f"🎨 Generating HF image: {filename}")
    print(f"📝 Prompt: {prompt[:100]}...")
    
    try:
        from huggingface_hub import InferenceClient
        
        client = InferenceClient(
            provider="hf-inference",
            api_key=HUGGINGFACE_API_KEY
        )
        
        print("🔄 Calling Hugging Face API...")
        image = client.text_to_image(
            prompt, 
            model="stabilityai/stable-diffusion-xl-base-1.0"
        )
        
        image_path = f'static/images/{filename}'
        image.save(image_path)
        
        # Verify file exists
        if os.path.exists(image_path):
            file_size = os.path.getsize(image_path)
            print(f"✅ HF image saved: {filename} ({file_size} bytes)")
            return f'/static/images/{filename}'
        else:
            print(f"❌ HF image file not found after saving")
            return create_placeholder_image(prompt, filename)
        
    except Exception as e:
        print(f"❌ HF generation failed: {e}")
        return create_placeholder_image(prompt, filename)

def fetch_news_trends():
    """Fetch trending news"""
    print("📰 Fetching news trends...")

    try:
        params = {
            'apikey': GNEWS_API_KEY,
            'country': 'in',
            'max': 10,
            'lang': 'en'
        }

        response = requests.get('https://gnews.io/api/v4/top-headlines', params=params, timeout=10)

        if response.status_code == 200:
            data = response.json()
            trends = []
            for article in data.get('articles', []):
                title = article.get('title', '')
                if title and len(title) > 10 and len(title) < 100:
                    trends.append(title)

            print(f"✅ Found {len(trends)} trends")
            return trends[:5]
        else:
            print(f"⚠️ GNews API failed: {response.status_code}")

    except Exception as e:
        print(f"⚠️ News fetch failed: {e}")

    # Fallback trends
    fallback = [
        "AI breakthrough changes everything",
        "New social media trend goes viral",
        "Tech innovation disrupts industry",
        "Celebrity news creates buzz",
        "Sports event captures attention"
    ]
    print("📰 Using fallback trends")
    return fallback

def generate_social_media_posts(trend_topic):
    """Generate social media content with detailed image prompts"""
    print(f"🤖 Generating content for: {trend_topic[:50]}...")

    # Template-based generation (reliable)
    food_connections = [
        f"POV: {trend_topic} but you're ordering food",
        f"When {trend_topic} hits different with good food",
        f"{trend_topic} + Zomato delivery = perfect combo",
        f"That moment when {trend_topic} makes you hungry"
    ]

    food_connection = random.choice(food_connections)

    # Generate detailed image prompt
    image_prompt = f"Appetizing food beautifully plated, smartphone showing trending news, warm golden lighting, comfortable restaurant setting, Zomato branding naturally integrated, Instagram-worthy food photography"

    content = {
        "instagram_caption": f"{food_connection} 🍕✨ Nothing beats trending topics with great food delivery! #ZomatoVibes #FoodDelivery",
        "twitter_post": f"{food_connection} 🔥 #Zomato #FoodDelivery #Trending",
        "image_prompt": image_prompt,
        "hashtags": ["#zomato", "#fooddelivery", "#trending", "#food"]
    }

    print("✅ Content generated with detailed image prompt")
    return content

# HTML Template
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>AI Social Media Content Generator</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 1200px; margin: 0 auto; padding: 20px; }
        .header { text-align: center; margin-bottom: 30px; }
        .generate-btn { background: #FF6B6B; color: white; border: none; padding: 15px 30px; font-size: 18px; border-radius: 8px; cursor: pointer; }
        .generate-btn:hover { background: #FF5252; }
        .generate-btn:disabled { background: #ccc; cursor: not-allowed; }
        .loading { display: none; text-align: center; margin: 20px 0; }
        .post-card { border: 1px solid #ddd; border-radius: 8px; padding: 20px; margin: 20px 0; }
        .post-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 15px; }
        .platform-badge { background: #007bff; color: white; padding: 5px 10px; border-radius: 15px; font-size: 12px; }
        .generated-image { max-width: 300px; height: auto; border-radius: 8px; margin: 10px 0; }
        .hashtags { margin: 10px 0; }
        .hashtag { background: #e3f2fd; color: #1976d2; padding: 3px 8px; border-radius: 12px; font-size: 12px; margin-right: 5px; }
        .error-message { background: #ffebee; color: #c62828; padding: 20px; border-radius: 8px; text-align: center; }
        .success-message { background: #e8f5e8; color: #2e7d32; padding: 20px; border-radius: 8px; text-align: center; }
    </style>
</head>
<body>
    <div class="header">
        <h1>🚀 AI Social Media Content Generator</h1>
        <p>Generate trending Zomato-style content with real-time news and AI images</p>
        <button id="generate-btn" class="generate-btn">✨ Generate Content Ideas</button>
    </div>

    <div id="loading" class="loading">
        <p>🔄 Generating content... This may take 30-60 seconds for image generation</p>
    </div>

    <div id="results"></div>

    <script>
        console.log('🚀 Page loaded!');

        document.getElementById('generate-btn').addEventListener('click', async function() {
            console.log('🚀 Button clicked!');

            const btn = this;
            const loading = document.getElementById('loading');
            const results = document.getElementById('results');

            // Show loading
            btn.disabled = true;
            btn.textContent = 'Generating...';
            loading.style.display = 'block';
            results.innerHTML = '';

            try {
                console.log('📡 Making API call...');
                const response = await fetch('/api/generate-content');
                console.log('📡 Response received:', response.status);

                const data = await response.json();
                console.log('📊 Data received:', data);

                if (data.success) {
                    displayResults(data);
                } else {
                    throw new Error(data.error || 'Unknown error');
                }

            } catch (error) {
                console.error('❌ Error:', error);
                results.innerHTML = `<div class="error-message">❌ Error: ${error.message}</div>`;
            } finally {
                btn.disabled = false;
                btn.textContent = '✨ Generate Content Ideas';
                loading.style.display = 'none';
            }
        });

        function displayResults(data) {
            console.log('🎨 Displaying results...');
            const results = document.getElementById('results');

            let html = `<div class="success-message">✅ Generated ${data.post_options.length} posts for: ${data.trending_topic}</div>`;

            data.post_options.forEach((post, index) => {
                html += `
                    <div class="post-card">
                        <div class="post-header">
                            <h3>${post.platform} Post</h3>
                            <span class="platform-badge">${post.platform}</span>
                        </div>

                        <h4>📝 Caption</h4>
                        <p>${post.caption_text}</p>

                        <h4>🖼️ Generated Image</h4>
                        <img src="${post.image_url}" alt="Generated image" class="generated-image"
                             onload="console.log('✅ Image loaded:', '${post.image_url}')"
                             onerror="console.error('❌ Image failed:', '${post.image_url}')">

                        <h4>🏷️ Hashtags</h4>
                        <div class="hashtags">
                            ${post.hashtags.map(tag => `<span class="hashtag">${tag}</span>`).join('')}
                        </div>

                        <h4>🎨 Image Prompt</h4>
                        <p><small>${post.image_prompt}</small></p>
                    </div>
                `;
            });

            results.innerHTML = html;
            console.log('✅ Results displayed!');
        }
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    print("🏠 Home page accessed")
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/generate-content')
def generate_content():
    print("\n" + "="*60)
    print("🚀 CONTENT GENERATION STARTED")
    print("="*60)

    try:
        # Step 1: Fetch trends
        trends = fetch_news_trends()

        # Step 2: Generate content for first 3 trends
        post_options = []

        for i, trend in enumerate(trends[:3]):
            print(f"\n--- Processing trend {i+1}/3 ---")
            print(f"📝 Topic: {trend}")

            # Generate content
            content = generate_social_media_posts(trend)

            # Generate image
            timestamp = int(time.time())
            image_filename = f"generated_{i+1}_{timestamp}.png"

            print(f"🎨 Generating image: {image_filename}")
            image_url = generate_image_with_huggingface(content["image_prompt"], image_filename)

            # Create post options
            post_options.extend([
                {
                    "platform": "Instagram",
                    "caption_text": content["instagram_caption"],
                    "image_url": image_url,
                    "image_prompt": content["image_prompt"],
                    "hashtags": content["hashtags"],
                    "reasoning": f"Generated from trending topic: {trend}"
                },
                {
                    "platform": "Twitter",
                    "caption_text": content["twitter_post"],
                    "image_url": image_url,
                    "image_prompt": content["image_prompt"],
                    "hashtags": content["hashtags"],
                    "reasoning": f"Generated from trending topic: {trend}"
                }
            ])

        print(f"\n✅ Generated {len(post_options)} posts")
        print("🚀 CONTENT GENERATION COMPLETE!")
        print("="*60)

        return jsonify({
            "success": True,
            "trending_topic": trends[0],
            "brand": "Zomato",
            "post_options": post_options
        })

    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

        return jsonify({
            "success": False,
            "error": str(e),
            "post_options": []
        })

if __name__ == '__main__':
    print("🚀 Starting AI Social Media Content Generator...")
    print("📍 URL: http://localhost:8000")
    print("🎨 Real image generation enabled!")
    print("🔍 Console logs will be visible!")
    print("-" * 50)

    app.run(debug=True, host='127.0.0.1', port=8000, use_reloader=False)
