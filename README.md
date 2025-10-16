# 🛍️ Apparel Recommender Dashboard

This is a simple **e-commerce product recommendation app** built with [Gradio](https://www.gradio.app/) and powered by **Google's Gemini API** for generating personalized product explanations.

Users can input their **shopping behavior or preferences**, and the app will recommend a few products (e.g., t-shirts, sweatshirts) that match those interests.

---

## 🚀 Features

* 🔍 Keyword-based product recommendation
* 💬 AI-generated explanation for each recommended item
* 🖼️ Visual gallery of product images
* 🧠 Uses Google Gemini (via `google.genai`) for personalized insights

---

## 🧰 Tech Stack

* Python
* Gradio
* Google Gemini API (`google.genai`)
* dotenv (for managing API keys)

---

## 📦 Installation

1. **Clone the repository**

```bash
cd apparel-recommender
```

2. **Install dependencies**

```bash
pip install -r requirements.txt
```

3. **Set up your environment variables**

Create a `.env` file in the project root:

```bash
touch .env
```

Inside `.env`, add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

---

## 🧪 Run the App

```bash
python app.py
```

Once running, the app will be accessible at:

```
http://localhost:7860
```

Or use the public Gradio `share` link that is printed in the terminal.

---

## ✨ Example Use

Enter:

```
I like blue t-shirts for casual wear
```

The app will return 3 recommended products, explain why they were picked, and show their images.
