from flask import Flask, render_template, request

app = Flask(__name__)

# Dictionary of words to emojis
emoji_map = {
    "love": "❤️",
    "happy": "😃",
    "sad": "😢",
    "cat": "🐱",
    "dog": "🐶",
    "cool": "😎",
    "fire": "🔥",
    "pizza": "🍕",
    "coffee": "☕",
    "sun": "☀️"
}

def translate_to_emoji(text):
    words = text.split()
    translated_words = []
    for word in words:
        key = word.lower()
        if key in emoji_map:
            translated_words.append(emoji_map[key])
        else:
            translated_words.append(word)
    return " ".join(translated_words)

@app.route("/", methods=["GET", "POST"])
def index():
    translated_text = ""
    if request.method == "POST":
        user_text = request.form.get("sentence", "")
        translated_text = translate_to_emoji(user_text)
    return render_template("index.html", translated_text=translated_text)

if __name__ == "__main__":
    app.run(debug=True)
