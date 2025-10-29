from flask import Flask, render_template

web = Flask(__name__, template_folder="kode_html")

@web.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    web.run(debug=True)
