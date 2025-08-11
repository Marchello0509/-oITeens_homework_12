from flask import Flask, url_for, redirect, render_template, request
import json
import os
import random

app = Flask(__name__)
data = None

base_dir = os.path.dirname(os.path.abspath(__file__))  
file_path = os.path.join(base_dir, 'movies.json')

with open(file_path, 'r', encoding='utf-8') as file:
    data = json.load(file)

@app.route('/')
def index():
    return render_template('index.html', movies=data)

@app.route('/search', methods=['POST'])
def search():
    moviename = request.form.get('moviename')

    for movie in data:
        if moviename == movie['title']:
            return render_template('search.html', movie=movie)

    return render_template('404.html')

@app.route('/random')
def randomfunction():
    randomid = random.randint(1, 10)

    for movie in data:
        if randomid == movie['id']:
            return render_template('random.html', movie=movie)
        
@app.route('/redirect_to_random')
def redirect_to_random():
    return redirect(url_for('randomfunction'))

@app.route('/redirect_to_home')
def redirect_to_home():
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)