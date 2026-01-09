from flask import Flask, render_template
app = Flask(__name__)

my_info = {
    "name": "你的名字",
    "title": "你的头衔",
    "bio": "你的个人介绍...",
    "email": "your.email@example.com",
    "github": "https://github.com/yourusername",
}

@app.route('/')
def home():
    return render_template('index.html', info=my_info)

if __name__ == '__main__':
    app.run(debug=True)