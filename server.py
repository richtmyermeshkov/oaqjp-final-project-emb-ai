from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)

@app.route("/")
def render_index_page():
    return render_template("index.html")

@app.route("/emotionDetector")
def sent_detector():
    text_to_analyze = request.args.get('textToAnalyze')
    print(text_to_analyze)

    emotions = emotion_detector(text_to_analyze)
    print(emotions)
    
    de = emotions['dominant_emotion']
    print(de)

    return f"For the given statement, the system response is {emotions}. The dominant emotion is {de}."


if __name__ == "__main__":
    app.run(debug=True)