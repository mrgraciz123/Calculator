from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', result=None)

@app.route('/add', methods=['POST'])
def add():
    num1 = float(request.form['num1'])
    num2 = float(request.form['num2'])
    result = num1 + num2
    return render_template('index.html', result=f"Result: {result}")

@app.route('/subtract', methods=['POST'])
def subtract():
    num1 = float(request.form['num1'])
    num2 = float(request.form['num2'])
    result = num1 - num2
    return render_template('index.html', result=f"Result: {result}")

@app.route('/multiply', methods=['POST'])
def multiply():
    num1 = float(request.form['num1'])
    num2 = float(request.form['num2'])
    result = num1 * num2
    return render_template('index.html', result=f"Result: {result}")

@app.route('/divide', methods=['POST'])
def divide():
    num1 = float(request.form['num1'])
    num2 = float(request.form['num2'])
    if num2 == 0:
        result = "Error: Division by zero"
    else:
        result = num1 / num2
    return render_template('index.html', result=f"Result: {result}")

if __name__ == '__main__':
    app.run(debug=True)
