
from flask import Flask, render_template, request, send_file
from gtts import gTTS
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/convert", methods=["POST"])
def convert():

    text = request.form.get("text", "").strip()

    if not text:
        return "Please enter some text!"

    os.makedirs("audio", exist_ok=True)

    audio_path = os.path.join("audio", "speech.mp3")

    language = request.form.get("language", "en")

    speech = gTTS(text=text, lang=language)
    speech.save(audio_path)

    return render_template(
        "index.html",
        audio_file=True
    )


@app.route("/download")
def download():

    audio_path = os.path.join("audio", "speech.mp3")

    if not os.path.exists(audio_path):
        return "Audio file not found!", 404

    return send_file(
        audio_path,
        as_attachment=True,
        download_name="speech.mp3"
    )


@app.route("/audio")
def play_audio():

    audio_path = os.path.join("audio", "speech.mp3")

    if not os.path.exists(audio_path):
        return "Audio file not found!", 404

    return send_file(audio_path, mimetype="audio/mpeg")


if __name__ == "__main__":
    app.run(debug=True, port=5003)
