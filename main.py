from flask import Flask

app = Flask(__name__)

@app.get("/")
def home():
    return "NYX BOT service is running."

@app.get("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
