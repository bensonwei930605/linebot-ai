from flask import Flask, request, abort, render_template # 確認有引入 render_template

app = Flask(__name__)  # 必須先有這一行宣告 app！

# 👇 把路由貼在 app = Flask(__name__) 的「下面」
@app.route("/dating")
def dating_coach():
    return render_template("約會達人.html")

# ...你原本的 LINE Bot 程式碼...

if __name__ == "__main__":
    app.run()
