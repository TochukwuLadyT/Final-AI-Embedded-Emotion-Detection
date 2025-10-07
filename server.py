"""
Flask server for emotion detection web service.

This application provides two endpoints:
1. `/emotionDetector` – Analyzes a given text and returns the detected emotions.
2. `/` – Renders the index page for the web interface.
"""

from flask import Flask, request, render_template
from EmotionDetection.emotion_detection import emotion_detector

# Create a Flask application instance
app = Flask("emotion_detection")


@app.route("/emotionDetector")
def sent_emotion_detector():
    """
    Analyze the provided text and return the detected emotions.

    Retrieves the 'textToAnalyze' parameter from the request,
    passes it to the `emotion_detector` function for analysis,
    and formats the result for display.

    Returns:
        str: A formatted message containing emotion scores and
        the dominant emotion, or an error message for invalid input.
    """
    # Retrieve the text to analyze from the request arguments
    text_to_analyze = request.args.get('textToAnalyze')

    # Pass the text to the emotion_detector function and store the response
    response = emotion_detector(text_to_analyze)

    # Extract emotion scores and dominant emotion
    anger = response['anger']
    disgust = response['disgust']
    fear = response['fear']
    joy = response['joy']
    sadness = response['sadness']
    dominant_emotion = response['dominant_emotion']

    # Error handling: if no valid dominant emotion, return an error message
    if dominant_emotion is None:
        return "Invalid text! Please try again!"

    # Return a formatted message
    return (
        f"For the given statement, the system response is '{dominant_emotion}' emotion. "
        f"(anger={anger}, disgust={disgust}, fear={fear}, joy={joy}, sadness={sadness})"
    )


@app.route("/")
def render_index_page():
    """
    Render the index page.

    Returns:
        HTML: The rendered 'index.html' page.
    """
    return render_template('index.html')


if __name__ == "__main__":
    # Run the Flask development server on host 0.0.0.0 and port 5000
    app.run(host="0.0.0.0", port=5000)
