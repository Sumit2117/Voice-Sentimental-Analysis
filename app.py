from flask import Flask, render_template, request, jsonify
import speech_recognition as sr
from textblob import TextBlob
import os
import tempfile

app = Flask(__name__)

def transcribe_audio(audio_path):
    """Convert speech to text using SpeechRecognition."""
    recognizer = sr.Recognizer()
    try:
        with sr.AudioFile(audio_path) as source:
            audio = recognizer.record(source)
            text = recognizer.recognize_google(audio)
            return text, None
    except sr.UnknownValueError:
        return None, "Could not understand audio"
    except sr.RequestError as e:
        return None, f"Speech recognition service error: {e}"

def analyze_sentiment(text):
    """Analyze sentiment using TextBlob."""
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity  # -1 to 1
    
    # Map polarity to emotion categories
    if polarity > 0.3:
        emotion = "happy"
        confidence = min(0.5 + polarity * 0.5, 1.0)
    elif polarity < -0.3:
        emotion = "angry" if polarity < -0.5 else "sad"
        confidence = min(0.5 + abs(polarity) * 0.5, 1.0)
    else:
        emotion = "neutral"
        confidence = 1.0 - abs(polarity) * 2
    
    return {
        "emotion": emotion,
        "confidence": round(confidence * 100, 2),
        "polarity": round(polarity, 3)
    }

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    # Check for 'audio' key (updated from 'audio_data')
    if "audio" not in request.files:
        return jsonify({"error": "No audio file provided"}), 400
    
    audio_file = request.files["audio"]
    if audio_file.filename == "":
        return jsonify({"error": "No file selected"}), 400
    
    # Save to temp file
    # Note: SpeechRecognition requires WAV, AIFF, or FLAC. 
    # Since we removed pydub/ffmpeg, we rely on the user/browser to provide correct format.
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        audio_file.save(tmp.name)
        tmp_path = tmp.name
    
    try:
        # Transcribe
        text, error = transcribe_audio(tmp_path)
        if error:
            return jsonify({"error": error}), 400
        
        # Analyze sentiment
        sentiment = analyze_sentiment(text)
        
        return jsonify({
            "text": text,
            "sentiment": sentiment["emotion"].capitalize(), # Maintaining frontend compatibility (was 'sentiment')
            "confidence": sentiment["confidence"],
            "polarity": sentiment["polarity"]
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)

if __name__ == "__main__":
    app.run(debug=True)
