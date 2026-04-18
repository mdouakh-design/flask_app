from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
  return "Hello devops - Docker CI Pipeline"

@app.route("/mohammed")
def cp():
  return "Bonjour!!!!!!!!!"

if __name__ == "__main__":
  app.run(host="0.0.0.0", port=5000)