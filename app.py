from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    num1 = ""
    num2 = ""
    operation = ""
    expression = ""

    if request.method == "POST":
        try:
            num1 = request.form["num1"]
            num2 = request.form["num2"]
            operation = request.form["operation"]

            n1 = float(num1)
            n2 = float(num2)

            if operation == "add":
                result = n1 + n2
                expression = f"{n1} + {n2} = {result}"
            elif operation == "subtract":
                result = n1 - n2
                expression = f"{n1} - {n2} = {result}"
            elif operation == "multiply":
                result = n1 * n2
                expression = f"{n1} × {n2} = {result}"
            elif operation == "divide":
                if n2 != 0:
                    result = n1 / n2
                    expression = f"{n1} ÷ {n2} = {result}"
                else:
                    expression = "Error: Division by zero!"
        except:
            expression = "Invalid input!"

    return render_template("index.html", result=expression, num1=num1, num2=num2, operation=operation)

if __name__ == "__main__":
    app.run(debug=True)
