from flask import Flask, render_template

app = Flask(__name__, template_folder='templates', static_folder='static')

@app.route('/')
def home():
    return render_template('index.html')  # Flask will use UTF-8 to read HTML

if __name__ == "__main__":
    app.run(debug=True)
