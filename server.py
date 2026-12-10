"""Server side of things using flask and routing requests"""
from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

#Initiate the flask app
app = Flask("Emotion Detector")

@app.route("/emotionDetector")
def sent_detector():
    """Sending text from input to be analyzed for emotion"""
    # Retrieve the text to check from the request arguments
    text_to_analyze = request.args.get('textToAnalyze')
    # Pass the text to the emotion detector function and store the response
    response = emotion_detector(text_to_analyze)
    # Extract the aggregate emotion from the response
    aggregate = response
    # Check if the aggregate is None, indicating an error or invalid input
    dominant_emotion = aggregate["dominant_emotion"]

    if dominant_emotion is None:
        return "Invalid text! Please try again!"

    return (
        f"For the given statement, the system response is "
        f"'anger': {aggregate['anger']}, "
        f"'disgust': {aggregate['disgust']}, "
        f"'fear': {aggregate['fear']}, "
        f"'joy': {aggregate['joy']} and "
        f"'sadness': {aggregate['sadness']}. "
        f"The dominant emotion is {dominant_emotion}."
    )

@app.route("/")
def render_index_page():
    """makes home page"""
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
