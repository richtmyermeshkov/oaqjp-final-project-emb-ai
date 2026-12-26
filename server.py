'''Server for Emotion Detection Application'''

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)

@app.route("/")
def render_index_page():
    '''Basic route to display index.html'''
    return render_template("index.html")

@app.route("/emotionDetector")
def sent_detector():
    '''Route to respond to XMLHTTPRequest from index.html'''
    text_to_analyze = request.args.get('textToAnalyze')
    emotions = emotion_detector(text_to_analyze)
    de = emotions['dominant_emotion']

    if de is None:
        val = "Invalid text! Please try again!"
    else:
        val = f"For the given statement, the system response is {emotions}. "   \
              f"The dominant emotion is {de}."
    return val

if __name__ == "__main__":
    app.run(debug=True)
