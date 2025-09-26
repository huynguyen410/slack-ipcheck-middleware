from flask import Flask, request
import requests
import os

app = Flask(__name__)

# Diaflow API config
DIAFLOW_API = f"https://api.diaflow.io/api/v1/builders/{os.environ.get('DIAFLOW_BUILDER_ID')}/process"
HEADERS = {
    "X-API-Key": os.environ.get("DIAFLOW_API_KEY"),
    "Content-Type": "application/json"
}

@app.route("/slack/ipcheck", methods=["POST"])
def ipcheck():
    form_data = request.form.to_dict()

    payload = {
        "command": form_data.get("command"),
        "text": form_data.get("text"),
        "user_id": form_data.get("user_id"),
        "channel_id": form_data.get("channel_id"),
        "response_url": form_data.get("response_url")
    }

    # Send request to Diaflow
    requests.post(DIAFLOW_API, headers=HEADERS, json=payload)

    # Slack request response <= 3s
    return "Processing your request…", 200
