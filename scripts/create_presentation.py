#!/usr/bin/env python3
"""
Create stunning presentations with AI-generated images.
"""

import argparse
import os
import sys
import json
import time
from pathlib import Path
import requests
from io import BytesIO

try:
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
    from pptx.dml.color import RGBColor
    from PIL import Image
except ImportError:
    print("Error: Required packages not installed.")
    print("Install with: pip install python-pptx pillow requests")
    sys.exit(1)


class PresentationCreator:
    def __init__(self, topic, slides=5, style="modern", lang="en", output=None):
        self.topic = topic
        self.slides_count = slides
        self.style = style
        self.lang = lang
        self.output = output or f"{topic.replace(' ', '_')}.pptx"
        
        # Get API keys
        self.xai_api_key = os.getenv("XAI_API_KEY")
        self.imgbb_api_key = os.getenv("IMGBB_API_KEY")
        
        if not self.xai_api_key:
            print("Warning: XAI_API_KEY not found in environment")
        if not self.imgbb_api_key:
            print("Warning: IMGBB_API_KEY not found in environment")
        
        # Initialize presentation
        self.prs = Presentation()
        self.prs.slide_width = Inches(10)
        self.prs.slide_height = Inches(7.5)
    
    def generate_image_prompts(self):
        """Generate prompts for each slide based on topic and style."""
        style_keywords = {
            "modern": "modern, sleek, minimalist, high contrast",
            "luxury": "luxury, premium, elegant, sophisticated",
            "culinary": "food photography, appetizing, delicious, professional kitchen",
            "minimal": "minimal, clean, simple, white background"
        }
        
        base_style = style_keywords.get(self.style, style_keywords["modern"])
        
        prompts = []
        
        # Title slide
        prompts.append(f"{self.topic}, {base_style}, hero shot, dramatic lighting, 8k, professional photography")
        
        # Content slides - vary the angles and perspectives
        variations = [
            f"close-up of {self.topic}, detailed, macro photography, {base_style}",
            f"{self.topic} in natural setting, lifestyle photography, {base_style}",
            f"ingredients of {self.topic}, flat lay, overhead view, {base_style}",
            f"{self.topic} being prepared, action shot, dynamic, {base_style}",
            f"finished {self.topic}, presentation, styled, {base_style}"
        ]
        
        # Add variations based on number of slides
        for i in range(1, self.slides_count):
            if i <= len(variations):
                prompts.append(variations[i-1])
            else:
                prompts.append(f"{self.topic}, variation {i}, {base_style}, 8k")
        
        return prompts
    
    def generate_image_grok(self, prompt):
        """Generate image using Grok Imagine API."""
        if not self.xai_api_key:
            print(f"Skipping image generation: {prompt}")
            return None
        
        url = "https://api.x.ai/v1/images/generations"
        headers = {
            "Authorization": f"Bearer {self.xai_api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "prompt": prompt,
            "model": "grok-imagine-image"
        }
        
        try:
            print(f"Generating image: {prompt[:60]}...")
            response = requests.post(url, headers=headers, json=payload, timeout=60)
            response.raise_for_status()
            
            data = response.json()
            
            # xAI API returns {"url": "..."} or {"data": [{"url": "..."}]}
            image_url = None
            if "url" in data:
                image_url = data["url"]
            elif "data" in data and len(data["data"]) > 0:
                image_url = data["data"][0].get("url")
            
            if image_url:
                # Download image
                img_response = requests.get(image_url, timeout=30)
                img_response.raise_for_status()
                
                return BytesIO(img_response.content)
            else:
                print(f"Warning: No image URL in response: {data}")
                return None
        
        except Exception as e:
            print(f"Error generating image: {e}")
            return None
    
    def upload_to_imgbb(self, image_bytes):
        """Upload image to ImgBB for hosting (if needed)."""
        if not self.imgbb_api_key:
            return None
        
        url = "https://api.imgbb.com/1/upload"
        
        try:
            # Convert bytes to base64
            import base64
            image_b64 = base64.b64encode(image_bytes.getvalue()).decode('utf-8')
            
            payload = {
                "key": self.imgbb_api_key,
                "image": image_b64
            }
            
            response = requests.post(url, data=payload, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            if data.get("success"):
                return data["data"]["url"]
        
        except Exception as e:
            print(f"Error uploading to ImgBB: {e}")
        
        return None
    
    def create_slide_with_image(self, image_data, title, subtitle=None, is_title_slide=False):
        """Create a slide with full-bleed image and text overlay."""
        # Use blank layout
        blank_layout = self.prs.slide_layouts[6]  # Blank layout
        slide = self.prs.slides.add_slide(blank_layout)
        
        # Add image as background (full bleed)
        if image_data:
            try:
                left = Inches(0)
                top = Inches(0)
                pic = slide.shapes.add_picture(image_data, left, top, 
                                               width=self.prs.slide_width,
                                               height=self.prs.slide_height)
                
                # Send picture to back
                slide.shapes._spTree.remove(pic._element)
                slide.shapes._spTree.insert(2, pic._element)
            except Exception as e:
                print(f"Warning: Could not add image to slide: {e}")
        
        # Add text box with semi-transparent background
        if is_title_slide:
            # Title slide - center text
            left = Inches(1)
            top = Inches(2.5)
            width = Inches(8)
            height = Inches(2.5)
        else:
            # Content slide - bottom text
            left = Inches(0.5)
            top = Inches(5.5)
            width = Inches(9)
            height = Inches(1.5)
        
        textbox = slide.shapes.add_textbox(left, top, width, height)
        text_frame = textbox.text_frame
        text_frame.word_wrap = True
        
        # Add semi-transparent background
        fill = textbox.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(0, 0, 0)
        textbox.fill.transparency = 0.3
        
        # Add title
        p = text_frame.paragraphs[0]
        p.text = title
        p.font.size = Pt(48 if is_title_slide else 36)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)
        p.alignment = PP_ALIGN.CENTER if is_title_slide else PP_ALIGN.LEFT
        
        # Add subtitle if provided
        if subtitle:
            p = text_frame.add_paragraph()
            p.text = subtitle
            p.font.size = Pt(28 if is_title_slide else 24)
            p.font.color.rgb = RGBColor(255, 255, 255)
            p.alignment = PP_ALIGN.CENTER if is_title_slide else PP_ALIGN.LEFT
        
        return slide
    
    def generate_slide_content(self, slide_num):
        """Generate title and subtitle for each slide."""
        if slide_num == 0:
            # Title slide
            if self.lang == "he":
                return f"{self.topic}", "מצגת מרהיבה"
            else:
                return f"{self.topic}", "A Visual Journey"
        
        # Content slides
        titles = [
            f"The Essence of {self.topic}",
            f"Crafting {self.topic}",
            f"Key Ingredients",
            f"The Process",
            f"Final Presentation"
        ]
        
        if slide_num <= len(titles):
            return titles[slide_num - 1], None
        else:
            return f"{self.topic} - Part {slide_num}", None
    
    def create(self):
        """Create the full presentation."""
        print(f"Creating presentation: {self.topic}")
        print(f"Style: {self.style}, Slides: {self.slides_count}")
        
        # Generate prompts
        prompts = self.generate_image_prompts()
        
        # Create slides
        for i, prompt in enumerate(prompts):
            print(f"\nSlide {i+1}/{self.slides_count}")
            
            # Generate image
            image_data = self.generate_image_grok(prompt)
            
            # Generate content
            title, subtitle = self.generate_slide_content(i)
            
            # Create slide
            is_title = (i == 0)
            self.create_slide_with_image(image_data, title, subtitle, is_title)
            
            # Rate limiting - wait longer to avoid 429 errors
            if i < len(prompts) - 1:
                print("Waiting 10 seconds to avoid rate limit...")
                time.sleep(10)  # Wait between API calls
        
        # Save presentation
        self.prs.save(self.output)
        print(f"\n✅ Presentation saved: {self.output}")
        return self.output


def main():
    parser = argparse.ArgumentParser(description="Create stunning presentations with AI images")
    parser.add_argument("topic", help="Main topic/subject")
    parser.add_argument("--slides", type=int, default=5, help="Number of slides (default: 5)")
    parser.add_argument("--output", help="Output filename (default: {topic}.pptx)")
    parser.add_argument("--style", choices=["modern", "luxury", "culinary", "minimal"], 
                       default="modern", help="Visual style (default: modern)")
    parser.add_argument("--lang", choices=["en", "he"], default="en", 
                       help="Language (default: en)")
    
    args = parser.parse_args()
    
    creator = PresentationCreator(
        topic=args.topic,
        slides=args.slides,
        style=args.style,
        lang=args.lang,
        output=args.output
    )
    
    creator.create()


if __name__ == "__main__":
    main()
