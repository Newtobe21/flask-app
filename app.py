from flask import Flask
import sqlite3
import os
app = Flask(__name__)
DB_PATH = '/data/app.db' # chemin dans le volume persistant
def init_db():
if not os.path.exists(DB_PATH):
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY, content TEXT)')
conn.commit()
conn.close()
@app.route('/')
def index():
return "Bienvenue sur l'app Flask avec stockage persistant!"
@app.route('/messages', methods=['GET', 'POST'])
def messages():
init_db()
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()
if __name__ == '__main__':
app.run(host='0.0.0.0', port=5000)
