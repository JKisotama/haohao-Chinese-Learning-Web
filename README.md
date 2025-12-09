# HaoHao (好好) - AI Chinese Tutor

![Status](https://img.shields.io/badge/Status-In%20Development-yellow)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-green)

**HaoHao** is an intelligent AI Tutor designed to help you practice Chinese conversation effectively. It leverages Google's Gemini models for natural language understanding and high-quality Text-to-Speech (TTS).

## 🚀 Features

- **AI Chatbot:** Converse naturally in Chinese/Vietnamese.
- **Auto Correction:** Detects grammar mistakes and provides instant feedback.
- **Pinyin & Hanzi:** Displays detailed Pinyin and Hanzi for every response.
- **Native-like TTS:** High-quality audio generation using Google Gemini Voice.
- **Dual Mode:** Support both Text and Voice inputs.

## 🛠 Tech Stack

- **Backend:** FastAPI (Python)
- **AI Core:** Google Gemini 2.5 Flash (via `google-genai` SDK)
- **Package Manager:** `uv` (Modern Python packager)
- **Development:** Makefile workflow

## ⚙️ Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/JKisotama/haohao-Chinese-Learning-Web.git
   cd haohao-Chinese-Learning-Web
   ```

2. **Setup Environment:**

   ```bash
   # Install dependencies
   make install
   ```

3. **Configure Environment Variables:**
   Create a `.env` file in the root directory:

   ```env
   GOOGLE_API_KEY=your_gemini_api_key_here
   ```

## ▶️ Usage

Start the development server:

```bash
make dev
```

The API will be available at: `http://localhost:8000`
Interactive Docs (Swagger UI): `http://localhost:8000/docs`

## 🔌 API Endpoints

- `POST /api/v1/chat/`: Chat with AI (Accepts Text or Audio file).
- `POST /api/v1/chat/tts`: Convert text to speech.


## 👨‍💻 Author
**JKisotama**
- Personal Project: Chinese Learning Assistant
- Built with ❤️ using Python & Google Gemini


## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.