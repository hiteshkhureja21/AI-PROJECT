from flask import Flask,url_for,redirect,render_template

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello World <h1>WELCOME BACK TO MY NEW WEBSITE<h1>"
@app.route("/n")
def name():
    return "hitesh ki website"

@app.route("/password")
def password():
    return "A1B2W1"

@app.route("/")
def web(name):
    return render_template("index.html",content=name)

@app.route("/a")
def web():
    return render_template("index.html")
@app.route("/admin")
def admin():
    return redirect(url_for("password"))
if __name__ == "__main__":
    app.run()
