from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def calculator():
    result = None

    if request.method == "POST":
        num1 = float(request.form["num1"])
        num2 = float(request.form["num2"])
        choice = request.form["choice"]

        if choice == "add":
            result = num1 + num2
        elif choice == "sub":
            result = num1 - num2
        elif choice == "mul":
            result = num1 * num2
        elif choice == "div":
            if num2 != 0:
                result = num1 / num2
            else:
                result = "Division by zero not allowed"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
