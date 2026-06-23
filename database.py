import sqlite3
import os

# Путь к БД
if os.environ.get('RENDER'):
    BASE_DIR = '/opt/render/project/src'
else:
    BASE_DIR = os.getcwd()

DATABASE = os.path.join(BASE_DIR, 'instance', 'music_site.db')


def get_db():
    os.makedirs(os.path.dirname(DATABASE), exist_ok=True)
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def query_db(query, args=(), one=False):
    db = get_db()
    cur = db.execute(query, args)
    rv = cur.fetchall()
    cur.close()
    db.close()
    return (rv[0] if rv else None) if one else rv


def execute_db(query, args=()):
    db = get_db()
    cur = db.execute(query, args)
    db.commit()
    cur.close()
    db.close()


def init_db():
    db = get_db()

    # Создаём таблицы
    db.executescript('''
        CREATE TABLE IF NOT EXISTS news (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            date_posted DATETIME DEFAULT CURRENT_TIMESTAMP,
            image_url TEXT
        );

        CREATE TABLE IF NOT EXISTS posters (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            city TEXT,
            venue TEXT,
            date DATE NOT NULL,
            time TEXT,
            ticket_link TEXT,
            description TEXT
        );

        CREATE TABLE IF NOT EXISTS media (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            media_type TEXT CHECK(media_type IN ('photo', 'video')),
            url TEXT NOT NULL,
            thumbnail TEXT,
            date_added DATETIME DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS audio (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            artist TEXT DEFAULT 'Группа',
            album TEXT,
            duration TEXT,
            file_path TEXT NOT NULL,
            release_year INTEGER
        );

        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            version INTEGER DEFAULT 1,
            content TEXT NOT NULL,
            updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            email TEXT,
            phone TEXT,
            address TEXT,
            social_links TEXT,
            booking_info TEXT
        );
    ''')

    # Добавляем демо-данные
    if not db.execute('SELECT * FROM news').fetchone():
        db.executescript('''
            INSERT INTO news (title, content, date_posted) VALUES 
                ('Новый альбом "Звёздный путь"', 'Мы рады представить наш новый альбом! Релиз состоялся 1 июня.', datetime('now', '-10 days')),
                ('Концерт в Москве', 'Грандиозное шоу прошло с аншлагом! Спасибо всем фанатам!', datetime('now', '-5 days')),
                ('Европейский тур', 'Объявляем европейский тур на осень 2026 года!', datetime('now', '-2 days'));

            INSERT INTO posters (title, city, venue, date, time, ticket_link, description) VALUES 
                ('Летний фестиваль', 'Санкт-Петербург', 'Главная сцена', '2026-07-15', '20:00', '#', 'Выступление на главной сцене'),
                ('Клубный концерт', 'Москва', '16 тонн', '2026-08-01', '19:00', '#', 'Акустический сет'),
                ('Open Air', 'Сочи', 'Пляж', '2026-08-20', '18:00', '#', 'Летний концерт на пляже');

            INSERT INTO media (title, media_type, url) VALUES 
                ('Фото с концерта', 'photo', 'https://via.placeholder.com/400x250?text=Concert+Photo'),
                ('Клип "Новая волна"', 'video', 'https://www.youtube.com/embed/dQw4w9WgXcQ'),
                ('Группа в студии', 'photo', 'https://via.placeholder.com/400x250?text=Studio+Session');

            INSERT INTO audio (title, artist, album, duration, file_path, release_year) VALUES 
                ('Звёздный путь', 'Группа', 'Звёздный путь', '4:30', 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3', 2026),
                ('Дождь', 'Группа', 'Начало', '3:45', 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3', 2025),
                ('Ветер', 'Группа', 'Начало', '4:15', 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3', 2025);

            INSERT INTO history (content) VALUES ('<h3>Наша история</h3><p>Группа "Звёздный путь" была основана в 2020 году в Москве. За это время мы выпустили 2 альбома и дали более 50 концертов по всей России.</p><p>В 2024 году мы выиграли премию "Открытие года" на фестивале "Нашествие". Сейчас мы работаем над третьим альбомом.</p>');

            INSERT INTO contacts (id, email, phone, address, social_links, booking_info) VALUES 
                (1, 'band@starway.com', '+7 999 123-45-67', 'Москва, ул. Арбат, 10', 'Telegram: @starway_band, VK: starway_band, Instagram: @starway_official', 'По вопросам выступлений: booking@starway.com');
        ''')

    db.commit()
    db.close()