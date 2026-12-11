from flask import Flask, render_template

app = Flask(__name__)

@app.route("/dating")
def dating_coach():
    return render_template("約會達人.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
