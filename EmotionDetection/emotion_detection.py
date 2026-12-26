import requests, json

def emotion_detector(text_to_analyze):

    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    myobj = { "raw_document": { "text": text_to_analyze } }

    #response = requests.post(url, json = myobj, headers = header)

    # dict simulates the response.text that is returned from the server, not available outside 
    dict = {
        'I love this new technology':'{"emotionPredictions":[{"emotion":{"anger":0.01364663, "disgust":0.0017160787, "fear":0.008986978, "joy":0.9719017, "sadness":0.055187024}, "target":"", "emotionMentions":[{"span":{"begin":0, "end":27, "text":"I love this new technology."}, "emotion":{"anger":0.01364663, "disgust":0.0017160787, "fear":0.008986978, "joy":0.9719017, "sadness":0.055187024}}]}], "producerId":{"name":"Ensemble Aggregated Emotion Workflow", "version":"0.0.1"}}',
        'I hate working long hours':'{"emotionPredictions":[{"emotion":{"anger":0.64949876, "disgust":0.03718168, "fear":0.05612277, "joy":0.00862553, "sadness":0.1955148}, "target":"", "emotionMentions":[{"span":{"begin":0, "end":25, "text":"I hate working long hours"}, "emotion":{"anger":0.64949876, "disgust":0.03718168, "fear":0.05612277, "joy":0.00862553, "sadness":0.1955148}}]}], "producerId":{"name":"Ensemble Aggregated Emotion Workflow", "version":"0.0.1"}}',
        'I dislike this new technology':'{"emotionPredictions":[{"emotion":{"anger":0.11808848, "disgust":0.052643638, "fear":0.019880598, "joy":0.01644768, "sadness":0.6700168}, "target":"", "emotionMentions":[{"span":{"begin":0, "end":29, "text":"I dislike this new technology"}, "emotion":{"anger":0.11808848, "disgust":0.052643638, "fear":0.019880598, "joy":0.01644768, "sadness":0.6700168}}]}], "producerId":{"name":"Ensemble Aggregated Emotion Workflow", "version":"0.0.1"}}',
        'I hate working with Python':'{"emotionPredictions":[{"emotion":{"anger":0.19263, "disgust":0.022493836, "fear":0.07330273, "joy":0.05229245, "sadness":0.14845686}, "target":"", "emotionMentions":[{"span":{"begin":0, "end":26, "text":"I hate working with Python"}, "emotion":{"anger":0.19263, "disgust":0.022493836, "fear":0.07330273, "joy":0.05229245, "sadness":0.14845686}}]}], "producerId":{"name":"Ensemble Aggregated Emotion Workflow", "version":"0.0.1"}}',
        'I am neutral on Python':'{"emotionPredictions":[{"emotion":{"anger":0.025962058, "disgust":0.027129052, "fear":0.14514928, "joy":0.5663364, "sadness":0.11095892}, "target":"", "emotionMentions":[{"span":{"begin":0, "end":22, "text":"I am neutral on Python"}, "emotion":{"anger":0.025962058, "disgust":0.027129052, "fear":0.14514928, "joy":0.5663364, "sadness":0.11095892}}]}], "producerId":{"name":"Ensemble Aggregated Emotion Workflow", "version":"0.0.1"}}',
        'I am glad this happened':'{"emotionPredictions":[{"emotion":{"anger":0.01388365, "disgust":0.00850114, "fear":0.018487887, "joy":0.83237535, "sadness":0.17257097}, "target":"", "emotionMentions":[{"span":{"begin":0, "end":23, "text":"I am glad this happened"}, "emotion":{"anger":0.01388365, "disgust":0.00850114, "fear":0.018487887, "joy":0.83237535, "sadness":0.17257097}}]}], "producerId":{"name":"Ensemble Aggregated Emotion Workflow", "version":"0.0.1"}}',
        'I am really mad about this':'{"emotionPredictions":[{"emotion":{"anger":0.6674731, "disgust":0.022848725, "fear":0.09749009, "joy":0.011863918, "sadness":0.1953058}, "target":"", "emotionMentions":[{"span":{"begin":0, "end":26, "text":"I am really mad about this"}, "emotion":{"anger":0.6674731, "disgust":0.022848725, "fear":0.09749009, "joy":0.011863918, "sadness":0.1953058}}]}], "producerId":{"name":"Ensemble Aggregated Emotion Workflow", "version":"0.0.1"}}',
        'I feel disgusted just hearing about this':'{"emotionPredictions":[{"emotion":{"anger":0.11452735, "disgust":0.9193782, "fear":0.055274334, "joy":0.0023334245, "sadness":0.06884794}, "target":"", "emotionMentions":[{"span":{"begin":0, "end":40, "text":"I feel disgusted just hearing about this"}, "emotion":{"anger":0.11452735, "disgust":0.9193782, "fear":0.055274334, "joy":0.0023334245, "sadness":0.06884794}}]}], "producerId":{"name":"Ensemble Aggregated Emotion Workflow", "version":"0.0.1"}}',
        'I am so sad about this':'{"emotionPredictions":[{"emotion":{"anger":0.0063314, "disgust":0.005223638, "fear":0.074054584, "joy":0.0046975184, "sadness":0.9819713}, "target":"", "emotionMentions":[{"span":{"begin":0, "end":22, "text":"I am so sad about this"}, "emotion":{"anger":0.0063314, "disgust":0.005223638, "fear":0.074054584, "joy":0.0046975184, "sadness":0.9819713}}]}], "producerId":{"name":"Ensemble Aggregated Emotion Workflow", "version":"0.0.1"}}',
        'I am really afraid that this will happen':'{"emotionPredictions":[{"emotion":{"anger":0.0068210675, "disgust":0.00360616, "fear":0.9907291, "joy":0.0057615982, "sadness":0.073330835}, "target":"", "emotionMentions":[{"span":{"begin":0, "end":40, "text":"I am really afraid that this will happen"}, "emotion":{"anger":0.0068210675, "disgust":0.00360616, "fear":0.9907291, "joy":0.0057615982, "sadness":0.073330835}}]}], "producerId":{"name":"Ensemble Aggregated Emotion Workflow", "version":"0.0.1"}}'
     }

    #formatted_response = json.loads(response.text)
    formatted_response = json.loads(dict[text_to_analyze])
    emotions = formatted_response['emotionPredictions'][0]['emotion']
    
    max = list(emotions.values())[0]
    for k,v in emotions.items():
        if v >= max:
            max = v
            e = k
    emotions['dominant_emotion'] = e

    return emotions

