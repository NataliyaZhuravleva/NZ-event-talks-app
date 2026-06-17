from flask import Flask, render_template, jsonify, request
import requests
import xmltodict
import os
import tweepy

app = Flask(__name__)

BIGQUERY_RELEASE_URL = "https://docs.cloud.google.com/feeds/bigquery-release-notes.xml"

def fetch_release_notes():
    resp = requests.get(BIGQUERY_RELEASE_URL)
    resp.raise_for_status()
    data = xmltodict.parse(resp.content)
    entries = data.get('feed', {}).get('entry', [])
    if isinstance(entries, dict):
        entries = [entries]
    notes = []
    for e in entries:
        title = e.get('title', '')
        updated = e.get('updated', '')
        content = e.get('content', '')
        notes.append({"title": title, "updated": updated, "content": content})
    return notes

def get_twitter_api():
    auth = tweepy.OAuth1UserHandler(
        os.getenv('TWITTER_API_KEY'),
        os.getenv('TWITTER_API_SECRET'),
        os.getenv('TWITTER_ACCESS_TOKEN'),
        os.getenv('TWITTER_ACCESS_SECRET')
    )
    return tweepy.API(auth)

@app.route('/')
def index():
    notes = fetch_release_notes()
    return render_template('index.html', notes=notes)

@app.route('/tweet', methods=['POST'])
def tweet():
    data = request.get_json()
    text = data.get('text') if data else None
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    try:
        api = get_twitter_api()
        api.update_status(status=text)
        return jsonify({'status': 'Tweeted'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
