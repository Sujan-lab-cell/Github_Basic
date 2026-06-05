from flask import Flask

app = Flask(__name__)

@app.route("/abc")
def abc():
    return "This the ABC route"

if __name__ == "__main__":
    app.run(debug=True)