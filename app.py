from flask import Flask, render_template, request
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
RESULT_FOLDER = "static/results"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/tryon", methods=["POST"])
def tryon():

    person = request.files["person"]
    cloth = request.files["cloth"]

    person_path = os.path.join(UPLOAD_FOLDER, person.filename)
    cloth_path = os.path.join(UPLOAD_FOLDER, cloth.filename)

    person.save(person_path)
    cloth.save(cloth_path)

    # write pair dynamically
    with open("dataset/test_pairs.txt", "w") as f:
        f.write(f"{person.filename} {cloth.filename}")

    os.system("python test.py --name web_test")

    result = "static/results/output.jpg"

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)