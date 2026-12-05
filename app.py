from flask import Flask, render_template, url_for, redirect

app = Flask(__name__)

@app.route('/')
def index():
  return redirect(url_for('dashboard'))


@app.route('/dashboard')
def dashboard():
  return render_template('dashboard.html')

if __name__ == '__main__':
  app.run()