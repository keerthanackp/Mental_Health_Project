
from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime
import os


app = Flask(__name__)


# Create database
def create_database():
    conn = sqlite3.connect("mood.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS moods (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            mood TEXT NOT NULL,
            date TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Display website
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/chatbot")
def chatbot():
    return render_template("chatbot.html")



@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "").strip().lower()

    if not message:
        return jsonify({"reply": "Please type a message."})

    # Love and relationships
    elif any(word in message for word in ["love", "lover", "crush", "boyfriend", "girlfriend", "relationship"]):
        reply = "Love is a beautiful feeling, but relationships can sometimes be difficult. Your feelings are important. Would you like to share more?"

    # Heartbreak
    elif any(word in message for word in ["breakup", "heartbreak", "cheated", "another girl", "another boy"]):
        reply = "I am sorry you are going through this. Heartbreak can be painful. Give yourself time and remember that you deserve respect and care."

    # Friendship
    elif any(word in message for word in ["friend", "friendship", "bestie", "best friend"]):
        reply = "Friendship is precious! Good friends listen, support and respect each other. Is something happening with your friend?"

    # Studies and exams
    elif any(word in message for word in ["study", "studies", "exam", "school", "college", "marks"]):
        reply = "Your studies are important, but remember to take care of yourself too. Make a small study plan and take short breaks."

    # Work and career
    elif any(word in message for word in ["work", "job", "office", "career", "boss", "colleague"]):
        reply = "Work can sometimes be challenging. Take one task at a time and remember to give yourself time to rest. What is troubling you at work?"

    # Family
    elif any(word in message for word in ["family", "parents", "mother", "father", "brother", "sister"]):
        reply = "Family relationships can bring many emotions. It is okay to express your feelings respectfully. Would you like to tell me more?"

    # Loneliness
    elif any(word in message for word in ["lonely", "alone", "no friends", "nobody"]):
        reply = "I am sorry you are feeling lonely. You matter, and you deserve support. Is there someone you trust whom you could talk to?"

    # Happiness and success
    elif any(word in message for word in ["happy", "happiness", "success", "topper", "achievement", "proud"]):
        reply = "That is wonderful! Celebrate your achievements and enjoy this positive moment. What made you feel happy today?"

    # Sadness
    elif any(word in message for word in ["sad", "unhappy", "cry", "upset"]):
        reply = "I am sorry you are feeling sad. It is okay to express your emotions. I am here to listen. Would you like to share what happened?"

    # Anger
    elif any(word in message for word in ["angry", "anger", "frustrated"]):
        reply = "It is okay to feel angry. Take a moment to breathe slowly and give yourself some time to relax."

    # Anxiety and worry
    elif any(word in message for word in ["anxious", "anxiety", "worried", "fear"]):
        reply = "I understand that you are worried. Try taking slow breaths. Would you like to tell me what is making you anxious?"

    # Greeting
    elif any(word in message for word in ["hello", "hi", "hey"]):
        reply = "Hello! Welcome to your Mental Wellness Chatbot. How are you feeling today?"

    # Default response
    else:
        reply = "Thank you for sharing with me. Your feelings matter. I am here to listen. Can you tell me a little more?"

    return jsonify({"reply": reply})

# Save selected mood
@app.route("/save_mood", methods=["POST"])
def save_mood():
    data = request.get_json()
    mood = data.get("mood")

    allowed_moods = ["Happy", "Sad", "Angry", "Anxious", "Calm"]

    if mood not in allowed_moods:
        return jsonify({"error": "Invalid mood"}), 400

    date = datetime.now().strftime("%Y-%m-%d %H:%M")

    conn = sqlite3.connect("mood.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO moods (mood, date) VALUES (?, ?)",
        (mood, date)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Mood saved successfully!"})


# Display mood history
@app.route("/get_moods")
def get_moods():
    conn = sqlite3.connect("mood.db")
    cursor = conn.cursor()

    cursor.execute("SELECT mood, date FROM moods ORDER BY id DESC")
    records = cursor.fetchall()

    conn.close()

    moods = [
        {"mood": row[0], "date": row[1]}
        for row in records
    ]

    return jsonify(moods)


if __name__ == "__main__":
    create_database()
    app.run(host="0.0.0.0", port=5000, debug=True)
