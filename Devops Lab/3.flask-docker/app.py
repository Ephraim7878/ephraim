from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>My Flask App</title>
    </head>
    <body>
        <h1>Welcome to My Flask App!</h1>
        <p>This is running in Kubernetes via Minikube.</p>
    </body>
    </html>
    '''

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)