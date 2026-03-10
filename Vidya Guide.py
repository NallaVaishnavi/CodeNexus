from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def generate_response(message):
    message = message.lower()

    if "career" in message:
        return "Explore your interests, build skills, and gain real-world experience through internships."

    elif "resume" in message:
        return "A strong resume should include contact info, skills, education, projects, and achievements."

    elif "skills" in message:
        return "Important skills include communication, coding, teamwork, and problem-solving."

    elif "job" in message:
        return "Work on projects, update your resume, build LinkedIn connections, and apply consistently."

    else:
        return "Hello! I am VidyaGuide AI 🤖. Ask me about career planning or resume building."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    reply = generate_response(user_message)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)