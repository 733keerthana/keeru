from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>my first app</title>
    </head>
    <body>
        <h1>Welcome to Docker App</h1>
        <h1>Hi how are you!!!</h1>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)