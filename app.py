from flask import Flask, redirect, url_for, request, render_template

app = Flask(__name__)


@app.route('/')
def home():
    return redirect(url_for('login'))


@app.route('/success/<name>')
def success(name):
    return f'Welcome, {name}! Login berhasil diproses oleh Flask.'


@app.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'POST':
        user = request.form['nm']
        return redirect(url_for('success', name=user))
    else:
        return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)