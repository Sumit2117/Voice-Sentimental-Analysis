# Voice Sentiment Analysis

A web application that takes voice input (via recording or upload), converts it to text, and performs sentiment analysis to determine if the emotion is Happy, Sad, Angry, or Neutral.

## Features
- **Record Audio**: Capture voice directly from the browser.
- **Upload Audio**: Support for uploading audio files (wav).
- **Download Recording**: Download your recorded audio as a WAV file.
- **Sentiment Analysis**: Uses TextBlob to analyze the emotion of the transcribed text.

## Tech Stack
- **Backend**: Flask (Python)
- **Sentiment Analysis**: TextBlob
- **Speech Recognition**: SpeechRecognition (Google Web Speech API)
- **Frontend**: HTML, CSS, JavaScript

## Setup & Installation

1.  **Clone the repository** (if applicable) or navigate to the project directory.

2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Install PyAudio Dependencies**:
    *For microphone access, `SpeechRecognition` requires `PyAudio`.*
    
    *   **Windows**:
        Usually installed automatically with `pip install requirements.txt`. If that fails:
        ```bash
        pip install pipwin
        pipwin install pyaudio
        ```
    
    *   **Linux (Ubuntu/Debian)**:
        You need to install the system headers first:
        ```bash
        sudo apt-get update
        sudo apt-get install python3-pyaudio portaudio19-dev
        ```
    
    *   **macOS**:
        ```bash
        brew install portaudio
        ```

4.  **Run the Application**:
    ```bash
    python app.py
    ```

5.  **Access the App**:
    Open your browser and go to `http://127.0.0.1:5000`.

## Usage
1.  Click "Start Recording" to speak into your microphone. Click "Stop" when done.
    *   *Note: Browser permissions for microphone access are required.*
2.  Once recording is stopped, a **"Download Recording"** button will appear to save the WAV file.
3.  Alternatively, use the "Upload Audio" file picker to select a `.wav` file.
4.  The text transcription, predicted sentiment, and confidence score will trigger automatically.

## Project Structure
- `app.py`: Main Flask application.
- `templates/index.html`: Web interface.
- `static/`: CSS and JavaScript files.
- `requirements.txt`: Python dependencies.
