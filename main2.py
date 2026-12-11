from flask import Flask, render_template

# 若原本已有 app = Flask(__name__)，直接加上下面這段路由即可
@app.route("/dating")
def dating_coach():
    return render_template("約會達人.html")
