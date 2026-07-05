# 🤖 Intelligent Code Reviewer & Explainer

> An AI-powered web application that reviews your code, explains it in beginner-friendly language, and returns an optimized version — all in one click.

---

## 📋 Project Description

**Intelligent Code Reviewer & Explainer** is a Flask-based web application that uses the **Groq API (LLaMA 3.3 70B)** model to analyze code pasted by the user. It returns a structured review containing:

- 🐛 **Bug Report** — A list of all bugs found in the code.
- 📖 **Code Explanation** — A plain-English explanation suitable for beginners.
- ✅ **Optimized Code** — The corrected and improved version of the code, formatted in a syntax-highlighted code block.

The project was built as part of an internship program to demonstrate practical integration of Generative AI into a real-world web application.

---

## ✨ Features

- Paste code directly into the browser — no file uploads needed
- Supports **Python**, **JavaScript**, and **Java**
- AI-generated review using **Groq LLaMA 3.3 70B** (ultra-fast inference)
- Markdown response rendered with **syntax highlighting** (via Highlight.js)
- Clean, modern, **dark-themed UI** with blue gradients
- Fully responsive and mobile-friendly
- Zero authentication, zero database — simple and lightweight

---

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/CodeReviewer.git
cd CodeReviewer
```

### 2. Create a Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Requirements

```bash
pip install -r requirements.txt
```

### 4. Create the `.env` File

Copy the example file and add your Groq API key:

```bash
cp .env.example .env
```

Then open `.env` and set your key:

```
GROQ_API_KEY=your_groq_api_key_here
```

> ⚠️ Never share or commit your `.env` file. It is already excluded in `.gitignore`.
>
> 🔑 Get your free Groq API key at → **https://console.groq.com/keys**

### 5. Run the Application

```bash
python app.py
```

Then open your browser and go to:

```
http://127.0.0.1:5000
```

---

## 🖼️ Screenshots

> *(Add screenshots of your running application here.)*
>
> Example:
> ![Homepage Screenshot](screenshots/homepage.png)
> ![Review Result Screenshot](screenshots/result.png)

---

## 📁 Folder Structure

```
CodeReviewer/
│
├── app.py               ← Flask backend + Groq API integration
├── requirements.txt     ← Python dependencies
├── README.md            ← Project documentation
├── .env.example         ← API key template (safe to commit)
├── .gitignore           ← Files excluded from Git
│
├── templates/
│   └── index.html       ← Main HTML page (Jinja2 template)
│
└── static/
    └── style.css        ← Custom CSS styles
```

---

## 🛠️ Tech Stack

| Layer     | Technology              |
|-----------|-------------------------|
| Backend   | Python, Flask           |
| AI Model  | Groq API (LLaMA 3.3 70B)|
| Frontend  | HTML, CSS               |
| Markdown  | `markdown` library      |
| Syntax    | Highlight.js (CDN)      |

---

## 📦 Dependencies

```
Flask
groq
python-dotenv
markdown
Pygments
```

---

## 🔒 Security Notes

- Your API key is stored in `.env` which is excluded from Git via `.gitignore`.
- `.env.example` is a safe placeholder that is committed — it contains no real keys.
- No user data is stored or logged.
- The app accepts only pasted text — no file uploads.

---

## 📄 License

This project is open-source and available for educational purposes.
