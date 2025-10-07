import requests
import json

def emotion_detector(text_to_analyze):  # A function named emotion_detector that takes a string input (text_to_analyse)
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'  # URL of the emotion detection service
    myobj = { "raw_document": { "text": text_to_analyze } }  # A dictionary with the text to be analyzed
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}  # Set the headers required for the API request
    response = requests.post(url, json = myobj, headers=header)  # A POST request to the API with the text and headers
    # Check for blank entries (status code 400)
    if response.status_code == 400:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }
    
    # Parsing the JSON response from the API
    formatted_response = json.loads(response.text)
    # Extracting emotion and score from the response
    emotion = formatted_response['emotionPredictions'][0]['emotion']
    # Determine the dominant emotion
    dominant_emotion = max(emotion, key=emotion.get)
    # Returning a dictionary containing emotion analysis results
    result = {
        'anger': emotion['anger'],
        'disgust': emotion['disgust'],
        'fear': emotion['fear'],
        'joy': emotion['joy'],
        'sadness': emotion['sadness'],
        'dominant_emotion': dominant_emotion
    }
    return result  # Return the response text from the API