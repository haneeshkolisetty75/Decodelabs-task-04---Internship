# -----------------------------------------------
# Intelligent Code Reviewer & Explainer
# Backend: Flask + Groq API (LLaMA 3.3 70B)
# -----------------------------------------------

from flask import Flask, render_template, request
from groq import Groq
from dotenv import load_dotenv
import markdown
import os

# Build absolute path to .env so it is always found,
# no matter which directory Flask is launched from.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

# Initialize Flask app
app = Flask(__name__)

# -----------------------------------------------
# System prompt sent to Groq with every request
# -----------------------------------------------
SYSTEM_PROMPT = """You are an expert senior software engineer.

Analyze the code carefully.

Return ONLY in this format.

## Bug Report

List all bugs.

## Code Explanation

Explain the code in beginner friendly language.

## Optimized Code

Return corrected optimized code inside markdown code blocks."""


# -----------------------------------------------
# Route: Homepage (GET) and Code Review (POST)
# -----------------------------------------------
@app.route("/", methods=["GET", "POST"])
def index():
    # These variables hold the result to show on the page
    result_html = None
    error_message = None
    submitted_code = ""
    selected_language = "Python"

    if request.method == "POST":
        # Get the pasted code and selected language from the form
        user_code = request.form.get("code", "").strip()
        selected_language = request.form.get("language", "Python")

        # Basic validation - make sure user pasted some code
        if not user_code:
            error_message = "Please paste some code before clicking Review Code."
        else:
            submitted_code = user_code  # Keep code in textarea after submit
            try:
                # Create Groq client (reads GROQ_API_KEY from .env)
                client = Groq(api_key=os.getenv("GROQ_API_KEY"))

                # Send the code to Groq (LLaMA 3.3 70B) for review
                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",  # Fast & powerful Groq model
                    messages=[
                        {
                            "role": "system",
                            "content": SYSTEM_PROMPT
                        },
                        {
                            "role": "user",
                            "content": f"Please review this {selected_language} code:\n\n```{selected_language.lower()}\n{user_code}\n```"
                        }
                    ],
                    temperature=0.3,  # Lower temperature = more consistent, focused output
                    max_tokens=2000   # Enough tokens for a detailed review
                )

                # Extract the text response from Groq
                raw_markdown = response.choices[0].message.content

                # Convert markdown to HTML so it renders nicely in browser
                # fenced_code enables ```python ... ``` style code blocks
                result_html = markdown.markdown(
                    raw_markdown,
                    extensions=["fenced_code", "codehilite"]
                )

            except Exception as e:
                # Show a friendly error if the API call fails
                error_message = f"Something went wrong: {str(e)}"

    # Render the HTML template and pass all variables
    return render_template(
        "index.html",
        result_html=result_html,
        error_message=error_message,
        submitted_code=submitted_code,
        selected_language=selected_language
    )


# -----------------------------------------------
# Run the Flask development server
# -----------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
