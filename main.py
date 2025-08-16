from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/quiz', methods=['GET'])
def quiz():
    return render_template('quiz.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)