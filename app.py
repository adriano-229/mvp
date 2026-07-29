from flask import Flask

app = Flask(__name__)

visits = 0

@app.get("/")
def home():
    global visits
    visits += 1
    return f"""
    <h1>Hello from my server!</h1>
    <p>Visits since the application started: {visits}</p>
    """

app.run(host="0.0.0.0", port=8000)
