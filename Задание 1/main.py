from flask import Flask, url_for, redirect, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/countries')
def countries():
    return render_template('countries.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/redirect_to_home')
def redirect_to_home():
    return redirect(url_for('index'))

@app.route('/redirect_to_countries')
def redirect_to_countries():
    return redirect(url_for('countries'))

@app.route('/redirect_to_contact')
def redirect_to_contact():
    return redirect(url_for('contact'))

if __name__ == '__main__':
    app.run(debug=True)