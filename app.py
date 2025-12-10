from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return "Привіт! Це мій перший Flask-додаток."

if __name__ == "__main__":
    app.run()
