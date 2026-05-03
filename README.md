# AI Content Generator

## Project Overview

This project is an AI-powered Content Generator built using Python and Streamlit.  
The application generates high-quality content for blogs, LinkedIn posts, and Twitter/X threads using Large Language Models (LLMs).

Users can customize content generation by selecting:

- Content type
- Writing tone
- Word limit

The application provides an interactive AI-based writing experience for content creators, marketers, and professionals.

---

# Features

- AI-powered content generation
- Blog post generation
- LinkedIn post generation
- Twitter/X thread generation
- Tone selection
- Word limit control
- Interactive chat interface
- Real-time AI responses
- Session-based conversation history

---

# Problem Statement

Creating high-quality content regularly can be time-consuming and difficult.

Content creators, marketers, and professionals often struggle with:

- writer's block
- content planning
- maintaining writing quality
- generating engaging posts quickly

This project solves these problems by using AI to generate professional and creative content instantly.

---

# Use Cases

- Blog writing
- LinkedIn content creation
- Social media marketing
- Twitter/X thread generation
- Personal branding
- Content automation

---

# Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Web application interface |
| Groq API / OpenAI API | AI-powered content generation |
| python-dotenv | Secure API key management |
| Session State | Maintain conversation history |

---

# Project Structure

```plaintext
content_generator/
│
├── app.py
├── requirements.txt
├── .env
└── README.md
````
---
#Steps to run the app

# Steps to Run the Project

1. Clone the repository using `git clone <your_repo_link>` and move into the project folder using `cd content_generator`.

2. Create a virtual environment using `python -m venv venv`.

3. Activate the virtual environment using `venv\Scripts\activate` for Windows or `source venv/bin/activate` for Mac/Linux.

4. Install all required libraries using `pip install -r requirements.txt`.

5. Create a `.env` file inside the project folder and add your API key as `GROQ_API_KEY=your_api_key`.

6. Run the application using `streamlit run app.py`.

7. Open the browser and visit `http://localhost:8501` to use the application.

