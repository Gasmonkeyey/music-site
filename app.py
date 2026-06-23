import os
from flask import Flask, render_template
from database import init_db, query_db

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-key-12345')

# Настройка для Render
if os.environ.get('RENDER'):
    app.config['DEBUG'] = False
else:
    app.config['DEBUG'] = True

# Инициализация БД
init_db()

# ---------- МАРШРУТЫ ----------
@app.route('/')
def index():
    news = query_db('SELECT * FROM news ORDER BY date_posted DESC LIMIT 3')
    return render_template('index.html', news=news)

@app.route('/news')
def news():
    all_news = query_db('SELECT * FROM news ORDER BY date_posted DESC')
    return render_template('news.html', news=all_news)

@app.route('/poster')
def poster():
    events = query_db('SELECT * FROM posters ORDER BY date ASC')
    return render_template('poster.html', events=events)

@app.route('/media')
def media():
    items = query_db('SELECT * FROM media ORDER BY date_added DESC')
    return render_template('media.html', items=items)

@app.route('/audio')
def audio():
    tracks = query_db('SELECT * FROM audio ORDER BY release_year DESC')
    return render_template('audio.html', tracks=tracks)

@app.route('/history')
def history():
    hist = query_db('SELECT * FROM history ORDER BY version DESC LIMIT 1', one=True)
    return render_template('history.html', history=hist)

@app.route('/contacts')
def contacts():
    cont = query_db('SELECT * FROM contacts WHERE id = 1', one=True)
    return render_template('contacts.html', contacts=cont)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)