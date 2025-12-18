from flask import Flask, render_template
from aviator_logic import generate_multiplier, analysis

app = Flask(__name__)

@app.route("/")
def home():
    x = generate_multiplier()
    message = analysis(x)
    return render_template("index.html",
                           multiplier=x,
                           message=message)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)