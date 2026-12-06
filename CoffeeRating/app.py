from flask import Flask, render_template, jsonify, g
import sqlite3
from pathlib import Path
app = Flask(__name__)
DB = Path(__file__).with_name('coffee.db')
COFFEES = [('Espresso','Bold and intense','☕'),('Cappuccino','Silky foam and espresso','🥛'),('Latte','Smooth and creamy','☕'),('Mocha','Chocolate meets coffee','🍫'),('Americano','Classic and refreshing','☕'),('Cold Brew','Slow brewed and chilled','🧊')]
def db():
    if 'db' not in g:
        g.db = sqlite3.connect(DB, timeout=10)
        g.db.row_factory = sqlite3.Row
    return g.db
@app.teardown_appcontext
def close(error):
    if 'db' in g: g.db.close()
def init():
    con = db()
    con.execute('CREATE TABLE IF NOT EXISTS coffee (id INTEGER PRIMARY KEY, name TEXT, description TEXT, icon TEXT, votes INTEGER NOT NULL DEFAULT 0)')
    con.executemany('INSERT OR IGNORE INTO coffee(id,name,description,icon) VALUES(?,?,?,?)', [(i,*c) for i,c in enumerate(COFFEES,1)])
    con.commit()
def results():
    return [dict(r) for r in db().execute('SELECT * FROM coffee ORDER BY id')]
@app.get('/')
def home():
    return render_template('index.html', coffees=results())
@app.get('/api/results')
def get_results():
    return jsonify(results())
@app.post('/api/vote/<int:coffee_id>')
def vote(coffee_id):
    con = db()
    cur = con.execute('UPDATE coffee SET votes=votes+1 WHERE id=?',(coffee_id,))
    if cur.rowcount == 0: return jsonify(error='Coffee not found'),404
    con.commit()
    return jsonify(results())
with app.app_context(): init()
if __name__ == '__main__': app.run(port=5000)
