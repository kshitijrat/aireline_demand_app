from flask import Flask, render_template, jsonify
import requests
from collections import Counter

app = Flask(__name__)

OPENSKY_API_URL = "https://opensky-network.org/api/states/all"

def fetch_data():
    try:
        response = requests.get(OPENSKY_API_URL, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data.get("states", [])
    except Exception as e:
        print(f"Error fetching data: {e}")
        return []

def process_flight_data(states):
    countries = [state[2] for state in states if state[2]]
    counter = Counter(countries)
    top_countries = counter.most_common(10)
    return top_countries

@app.route("/")
def index():
    states = fetch_data()
    top_countries = process_flight_data(states)
    countries = [item[0] for item in top_countries]
    counts = [item[1] for item in top_countries]
    zipped_data = list(zip(countries, counts))
    return render_template("index.html", top_countries=zipped_data, countries=countries, counts=counts)

@app.route("/api/data")
def api_data():
    states = fetch_data()
    top_countries = process_flight_data(states)
    return jsonify(top_countries)

if __name__ == "__main__":
    app.run(debug=True)
