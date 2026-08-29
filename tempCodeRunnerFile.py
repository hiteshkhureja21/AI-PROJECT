from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello World"
@app.routr("/n")
def name():
    return "hitesh ki website"

@app.route("/password")
def password():
    return "A1B2W1"

if __name__ == "__main__":
    app.run()