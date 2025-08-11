from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

# Replace with your own Google CSE API key and CX (Search Engine ID)
API_KEY = "AIzaSyAqnKqSDuZdvlj-Te4tTILYTaZ1I-Clt50"
CSE_ID = "f262f64b73d104d5b"

def google_search(query):
    url = f"https://www.googleapis.com/customsearch/v1?q={query}&key={API_KEY}&cx={CSE_ID}"
    response = requests.get(url)
    data = response.json()
    return data.get("items", [])

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    query = request.form['query']
    results = google_search(query)
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)