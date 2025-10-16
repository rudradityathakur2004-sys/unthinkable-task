import gradio as gr
import random
import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()

products = [
    {"name": "Blue Cotton T-Shirt", "price": 20, "description": "Casual short-sleeve tee", "image": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80", "category": "t-shirt"},
    {"name": "White Graphic T-Shirt", "price": 25, "description": "Printed slogan tee", "image": "https://images.unsplash.com/photo-1523205771623-e0faa4d2813d?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80", "category": "t-shirt"},
    {"name": "Black V-Neck T-Shirt", "price": 18, "description": "Slim-fit V-neck", "image": "https://images.unsplash.com/photo-1581655353564-df123a1eb820?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80", "category": "t-shirt"},
    {"name": "Red Polo T-Shirt", "price": 30, "description": "Button-up casual polo", "image": "https://images.unsplash.com/photo-1578932254927-b2b6d7e7a3a9?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80", "category": "t-shirt"},
    {"name": "Green Oversized T-Shirt", "price": 22, "description": "Loose-fit streetwear", "image": "https://images.unsplash.com/photo-1551028719-00167b16eac5?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80", "category": "t-shirt"},
    {"name": "Gray Striped T-Shirt", "price": 19, "description": "Horizontal stripes", "image": "https://images.unsplash.com/photo-1542272604-787c3835535d?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80", "category": "t-shirt"},
    {"name": "Navy Long-Sleeve T-Shirt", "price": 28, "description": "Thermal base layer", "image": "https://images.unsplash.com/photo-1583745782718-cdd66ca0e77d?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80", "category": "t-shirt"},
    {"name": "Pink Basic T-Shirt", "price": 15, "description": "Soft crew-neck", "image": "https://images.unsplash.com/photo-1551024506-0bccd828d307?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80", "category": "t-shirt"},
    {"name": "Yellow Short-Sleeve T-Shirt", "price": 17, "description": "Bright summer tee", "image": "https://images.unsplash.com/photo-1519432325857-92c5f8b9b3b2?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80", "category": "t-shirt"},
    {"name": "Purple Pocket T-Shirt", "price": 23, "description": "Utility style with pocket", "image": "https://images.unsplash.com/photo-1584684242827-2d1c1c7d5e16?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80", "category": "t-shirt"},
    {"name": "Orange Athletic T-Shirt", "price": 26, "description": "Performance fabric", "image": "https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80", "category": "t-shirt"},
    {"name": "Brown Vintage T-Shirt", "price": 21, "description": "Retro faded look", "image": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80", "category": "t-shirt"},
    {"name": "Hooded Sweatshirt", "price": 40, "description": "Fleece-lined hoodie in black", "image": "https://images.unsplash.com/photo-1524685228387-614b6322a4d5?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80", "category": "sweatshirt"},
    {"name": "Crewneck Sweatshirt", "price": 35, "description": "Cozy gray pullover", "image": "https://images.unsplash.com/photo-1542272604-787c3835535d?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80", "category": "sweatshirt"},
    {"name": "Zip-Up Sweatshirt", "price": 38, "description": "Lightweight navy option", "image": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80", "category": "sweatshirt"}
]

def recommend_products(user_behavior, num_recs=3):
    if not user_behavior:
        recs = random.sample(products, num_recs)
    else:
        keywords = user_behavior.lower().split()
        scored_products = []
        for p in products:
            score = sum(1 for kw in keywords if kw in p["name"].lower() or kw in p["description"].lower())
            if score > 0:
                scored_products.append((score, p))
        if scored_products:
            scored_products.sort(key=lambda x: x[0], reverse=True)
            recs = [p for _, p in scored_products[:num_recs]]
        else:
            recs = random.sample(products, num_recs)
    return recs

def generate_explanation(product, user_behavior):
    prompt = f"Explain why {product['name']} is recommended to this user based on their behavior: '{user_behavior}'. Keep it concise (2-3 sentences) and engaging for e-commerce."
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        return response.text
    except Exception as e:
        return f"This {product['name']} ($ {product['price']}) matches your interest in {user_behavior.split()[0] if user_behavior else 'casual apparel'} due to its comfortable fabric and versatile style."

def get_recommendations(user_behavior):
    recs = recommend_products(user_behavior)
    carousel_items = []
    accordion_items = []
    for rec in recs:
        card_html = f"""
        <div style="border: 2px solid #007bff; padding: 15px; margin: 10px; border-radius: 12px; width: 250px; text-align: center; box-shadow: 0 4px 8px rgba(0,0,0,0.1); transition: transform 0.2s;">
            <img src="{rec['image']}" style="width: 100%; height: 200px; object-fit: cover; border-radius: 8px;" alt="{rec['name']}" onmouseover="this.style.transform='scale(1.05)';" onmouseout="this.style.transform='scale(1)';">
            <h3 style="margin: 10px 0; color: #333;">{rec['name']}</h3>
            <p style="font-weight: bold; color: #007bff;">${rec['price']}</p>
            <p style="color: #666; font-size: 14px;">{rec['description']}</p>
        </div>
        """
        carousel_items.append(card_html)
        explanation = generate_explanation(rec, user_behavior)
        accordion_items.append(gr.update(visible=True, value=f"<b>{rec['name']}</b><br>{explanation}"))
    output_html = "<div style='display: flex; justify-content: space-around; flex-wrap: wrap;'>" + "".join(carousel_items) + "</div>"
    return output_html, accordion_items

def search_catalog(search_term):
    filtered = [p for p in products if search_term.lower() in p["name"].lower() or search_term.lower() in p["description"].lower()]
    if not filtered:
        filtered = products[:6]
    catalog_html = ""
    for p in filtered:
        catalog_html += f"""
        <div style="border: 1px solid #eee; padding: 10px; margin: 5px; border-radius: 8px; display: inline-block; width: 180px;">
            <img src="{p['image']}" style="width: 100%; height: 150px; object-fit: cover;" alt="{p['name']}">
            <h4>{p['name']}</h4>
            <p>${p['price']} - {p['description']}</p>
        </div>
        """
    return catalog_html

with gr.Blocks(title="Apparel Shop", theme=gr.themes.Monochrome()) as demo:
    gr.Markdown("## Welcome to Apparel Shop")
    with gr.Tabs():
        with gr.TabItem("Browse Catalog"):
            search_input = gr.Textbox(label="Search Products", placeholder="e.g., blue t-shirt")
            catalog_output = gr.HTML(label="Catalog Results")
            search_btn = gr.Button("Search", variant="secondary")
            search_btn.click(search_catalog, inputs=search_input, outputs=catalog_output)
        with gr.TabItem("Personalized Recommendations"):
            behavior_input = gr.Textbox(label="Your Style Preferences", placeholder="e.g., casual blue tees for summer", lines=3)
            rec_btn = gr.Button("Shop My Style", variant="primary")
            rec_output = gr.HTML(label="Your Recommendations")
            exp_accordion = gr.Accordion(label="Product Details", open=False)
            rec_btn.click(get_recommendations, inputs=behavior_input, outputs=[rec_output, exp_accordion])
    gr.Markdown("Explore the catalog or get tailored suggestions powered by AI.")

if __name__ == "__main__":
    demo.launch(share=True, server_name="0.0.0.0", server_port=7860)
