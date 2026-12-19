import requests
import json

def emotion_detector(text_to_analyze):
    # URL para la API de análisis de emociones
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'

    # texto a analizar
    myobj = { "raw_document": { "text": text_to_analyze } }

    # encabezados con el ID de modelo requerido para la API
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}

    # Realiza una solicitud POST a la API con el payload y los encabezados
    response = requests.post(url, json=myobj, headers=header)

    # Si el código de estado de la respuesta es 200, extrae el text de la respuesta
    if response.status_code == 200:
        # Analiza la respuesta de la API
        formatted_response = json.loads(response.text)
        emotions = formatted_response['emotionPredictions'][0]['emotion']
        anger_score = emotions['anger']
        disgust_score = emotions['disgust']
        fear_score = emotions['fear']
        joy_score = emotions['joy']
        sadness_score = emotions['sadness']
        dominant_emotion = max(emotions, key=emotions.get)
    # Si el código de estado de la respuesta es 500, establece text en None
    elif response.status_code == 500:
        anger_score = None
        disgust_score = None
        fear_score = None
        joy_score = None
        sadness_score = None
        dominant_emotion = None
    # Para cualquier otro código de estado inesperado, establece text en None
    else:
        anger_score = None
        disgust_score = None
        fear_score = None
        joy_score = None
        sadness_score = None
        dominant_emotion = None
    # Devuelve resultado tarea 3
    return {
'anger': anger_score,
'disgust': disgust_score,
'fear': fear_score,
'joy': joy_score,
'sadness': sadness_score,
'dominant_emotion': dominant_emotion
}

