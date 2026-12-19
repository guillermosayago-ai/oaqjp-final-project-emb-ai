from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detection")

@app.route("/emotionDetector")
def sent_detector():
    # Recuperar el texto a analizar de los argumentos de la solicitud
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
        "For the given statement, the system response is "
        "'anger': {}, 'disgust': {}, "
        "'fear': {}, 'joy': {} and "
        "'sadness': {}. The dominant emotion is <b>{}</b>."
        ).format(
            anger_score,
            disgust_score,
            fear_score,
            joy_score,
            sadness_score,
            dominant_emotion,
        )
    return response_text
 
@app.route("/")
def render_index_page():
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
