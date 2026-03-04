from flask import Flask, request, jsonify
import json, os, time

app = Flask(__name__)
STORE = "/data/callbacks.json"

def load():
    if os.path.exists(STORE):
        with open(STORE) as f:
            return json.load(f)
    return []

def save(data):
    os.makedirs("/data", exist_ok=True)
    with open(STORE, "w") as f:
        json.dump(data, f)

@app.route("/callback")
def callback():
    params = dict(request.args)
    params["_ts"] = int(time.time())
    entries = load()
    entries.append(params)
    save(entries)
    return f"""<!DOCTYPE html><html><body>
<h2>✅ Auth callback received</h2>
<pre>{json.dumps(params, indent=2)}</pre>
<p>You can close this tab.</p>
</body></html>"""

@app.route("/callbacks")
def list_callbacks():
    return jsonify(load())

@app.route("/callbacks/latest")
def latest():
    entries = load()
    return jsonify(entries[-1] if entries else {})

@app.route("/")
def index():
    return "callback server ok"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
