from flask import Flask, request, render_template_string
import os

app = Flask(__name__)

PAGE = """
<!doctype html>
<title>Echo</title>
<h1>Type anything random</h1>
<form method="post">
    <input name="message" placeholder="Your Text" autofocus>
    <button type="submit">Send</button>
</form>
{% if message %}
    <p> You wrote: <b>{{ message }}</b></p>
{% endif %}
"""

@app.route('/', methods=['GET', 'POST'])
def home():
    message = ""
    if request.method == 'POST':
            message = request.form.get('message', '')
    return render_template_string(PAGE, message=message)
    
if __name__ == '__main__':
    port = int(os.environ.get('FLASK_PORT') or 8080)
    app.run(port=port,host='0.0.0.0')
