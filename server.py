"""
Executing this function initiates the application of emotion
detection to be executed over the Flask channel and deployed on
localhost:5000.
"""
from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detection")

@app.route("/emotionDetector")
def sent_detector():
    """
    Analyzes the text provided via GET request and returns
    the emotion scores along with the dominant emotion.
    """
    text_to_analyze = request.args.get('textToAnalyze')
    # Pasar el texto a la función emotion detector y almacenar la respuesta
    emotions = emotion_detector(text_to_analyze)
    # Extraer la etiqueta y la puntuación de la respuesta
    anger_score = emotions['anger']
    disgust_score = emotions['disgust']
    fear_score = emotions['fear']
    joy_score = emotions['joy']
    sadness_score = emotions['sadness']
    dominant_emotion = emotions['dominant_emotion']
    # Devolver una cadena formateada
    if dominant_emotion is None:
        response_text = "Invalid text! Please try again!"
    else:
        response_text = (
        f"For the given statement, the system response is "
        f"'anger': {anger_score}, 'disgust': {disgust_score}, "
        f"'fear': {fear_score}, 'joy': {joy_score} and "
        f"'sadness': {sadness_score}. The dominant emotion is "
        f"<b>{dominant_emotion}</b>."
        )

    return response_text

@app.route("/")
def render_index_page():
    """
    Renders the main HTML interface of the application.
    """
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
