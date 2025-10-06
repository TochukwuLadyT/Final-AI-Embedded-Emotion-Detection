from flask import Flask, request
from emotion_detection import emotion_detector

app = Flask(__name__)

@app.route("/emotionDetector")
def sent_emotion_detector():
    # Retrieve the text to analyze from the request arguments
    text_to_analyze = request.args.get('textToAnalyze')

    # Validate input
    if not text_to_analyze:
        return "Please provide textToAnalyze as a query parameter.", 400

    # Pass the text to the emotion_detector function and store the response
    response = emotion_detector(text_to_analyze)

    # Extract emotion scores and dominant emotion
    anger = response['anger']
    disgust = response['disgust']
    fear = response['fear']
    joy = response['joy']
    sadness = response['sadness']
    dominant_emotion = response['dominant_emotion']

    # Return a formatted message
    return (
        f"For the given statement, the system response is '{dominant_emotion}' emotion. "
        f"(anger={anger}, disgust={disgust}, fear={fear}, joy={joy}, sadness={sadness})"
    )
