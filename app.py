import os
from flask import Flask, request
from android_sms_gateway import client, domain

app = Flask(__name__)

# إعدادات الدخول من متغيرات البيئة في ريندر
LOGIN = os.environ.get("AG_LOGIN")
PASSWORD = os.environ.get("AG_PASSWORD")

@app.route('/')
def home():
    return "SMS Server is Running!"

@app.route('/send', methods=['GET'])
def send_sms():
    # هذا الرابط يسمح لك بإرسال رسالة عبر المتصفح
    # مثال: /send?phone=+213660000000&msg=Hello
    phone = request.args.get('phone')
    text = request.args.get('msg')

    if not phone or not text:
        return "Error: Please provide phone and msg parameters"

    try:
        message = domain.Message(text=text, phone_numbers=[phone])
        with client.APIClient(LOGIN, PASSWORD) as c:
            result = c.send(message)
            return f"Sent! ID: {result.id}"
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))
