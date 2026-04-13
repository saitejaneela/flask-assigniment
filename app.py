from flask import Flask, render_template

app = Flask(__name__)

# Landing page
@app.route('/')
def home():
    return render_template('landing.html')

# Task Master page
@app.route('/assignment/')
def assignment():
    return render_template('assignment/index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)