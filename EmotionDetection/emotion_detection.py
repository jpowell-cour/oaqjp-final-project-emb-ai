import requests
import json

def emotion_detector(text_to_analyze):
    """detects emotion of text"""
    #URL for Watson
    URL = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict' 
    
    #magic happens here
    Headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"} 
    
    #makes dictionary of text
    Words = { "raw_document": { "text": text_to_analyze } } 
    response = requests.post(URL, json = Words, headers=Headers)
    
    if response.status_code != 200:
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None,
        }

    formatted_response = json.loads(response.text)
    emotion_scores = formatted_response["emotionPredictions"][0]["emotion"]

    #Individual scores
    anger_score = emotion_scores["anger"]
    disgust_score = emotion_scores["disgust"]
    fear_score = emotion_scores["fear"]
    joy_score = emotion_scores["joy"]
    sadness_score = emotion_scores["sadness"]
    dominant_emotion = max(emotion_scores, key=emotion_scores.get)

    #Split individiual emotions into a dictionary
    emotion_aggregated = {
        'anger': anger_score,
        'disgust': disgust_score,
        'fear': fear_score,
        'joy': joy_score,
        'sadness': sadness_score,
        'dominant_emotion': dominant_emotion
        }
    
    return emotion_aggregated
