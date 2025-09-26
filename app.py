from flask import Flask, request
import requests, os

app = Flask(__name__)

DIAFLOW_WEBHOOK = "https://api.diaflow.io/api/v1/builders/lEdUGs1aKH/webhook"
HEADERS = {
    "Content-Type": "application/json"
}
API_KEY = os.environ.get("DIAFLOW_API_KEY") 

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

    resp = requests.post(
        f"{DIAFLOW_WEBHOOK}?api_key={API_KEY}",
        headers=HEADERS,
        json=payload
    )

    print("Slack payload:", form_data)
    print("Forwarding:", payload)
    print("Diaflow resp:", resp.status_code, resp.text)

    return "Processing your request…", 200
