from flask import Flask, request, jsonify
from flask_cors import CORS
import smtplib
import time
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

SENDER_EMAIL = os.getenv("EMAIL")
APP_PASSWORD = os.getenv("PASSWORD")

@app.route("/")
def home():
    return "Server is running"

@app.route("/send", methods=["POST"])
def send_emails():
    data = request.json

    emails = data["emails"]
    subject = data["subject"]
    body = data["message"]
    delay = int(data["delay"])

    try:
        server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
        server.login(SENDER_EMAIL, APP_PASSWORD)

        for email in emails:
            msg = MIMEMultipart()
            msg["From"] = f"United Society Foundation<{SENDER_EMAIL}"
            msg["To"] = email
            msg["Subject"] = subject

            msg.attach(MIMEText(body, "plain"))

            server.sendmail(SENDER_EMAIL, email, msg.as_string())
            time.sleep(delay)

        server.quit()

        return jsonify({"status": "Emails sent"})

    except Exception as e:
        return jsonify({"error": str(e)})

app.run(debug=True)

if __name__ == "__main__" :
    app.run(host="0.0.0.0" , port=5000)