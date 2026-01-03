from flask import Flask, render_template, request
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Configure Gemini API
genai.configure(api_key=os.getenv("api"))

# Correct model name
model = genai.GenerativeModel("models/gemini-flash-latest")

@app.route("/", methods=["GET", "POST"])
def home():
    response_text = ""

    if request.method == "POST":
        user_question = request.form.get("question")
        if user_question:
            response = model.generate_content(user_question)
            response_text = response.text

    return render_template("index.html", answer=response_text)

if __name__ == "__main__":
    app.run(debug=True)