from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)

participants_list = []

@app.route('/event_register', methods=['GET', 'POST'])
def event_register():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        date = request.form.get('date', '').strip()

        if not name or not email or not date:
            flash('All fields are required!')
            return redirect(url_for('event_register'))

        participants_list.append({'name': name, 'email': email, 'date': date})
        return redirect(url_for('participants'))

    return render_template('event_register.html')

@app.route('/participants')
def participants():
    return render_template('participants.html', participants=participants_list)

if __name__ == '__main__':
    app.run(debug=True)
