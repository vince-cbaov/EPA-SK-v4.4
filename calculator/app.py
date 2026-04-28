from flask import Flask, render_template, request
from database import SessionLocal
from sqlalchemy import text

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def calculator():
    screen = ""

    if request.method == "POST":
        if "clear" in request.form:
            screen = ""

        elif "equal" in request.form:
            try:
                expression = request.form.get("screen")
                result = str(eval(expression))

                db = SessionLocal()
                db.execute(
                    text(
                        "INSERT INTO calculations (expression, result) "
                        "VALUES (:expression, :result)"
                    ),
                    {"expression": expression, "result": result}
                )
                db.commit()
                db.close()

                screen = result

            except Exception:
                screen = "Error"
        else:
            screen = request.form.get("screen")

    return render_template("index.html", screen=screen)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)