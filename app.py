from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    features = [
        {"title": "Jinja2", "description": "Гибкий и мощный шаблонизатор."},
        {"title": "Flask", "description": "Лёгкий веб-фреймворк для Python."},
        {"title": "HTML/CSS", "description": "Красивый интерфейс без лишнего."}
    ]
    user = {"name": "Алексей"}  # Закомментируй или удали, чтобы проверить else-ветку
    return render_template(
        'home.html',
        current_year=datetime.now().year,
        features=features,
        user=user
    )

@app.route('/about')
def about():
    technologies = ["Python", "Jinja2", "Flask", "HTML5", "CSS3"]
    return render_template(
        'about.html',
        current_year=datetime.now().year,
        technologies=technologies
    )

if __name__ == '__main__':
    app.run(debug=True)