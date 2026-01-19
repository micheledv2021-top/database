from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
# Collegamento con SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///diary.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Creare il DB
db = SQLAlchemy(app)

# --- MODELLO DATABASE ---
class Card(db.Model):
    # Nota: si scrive Integer, non Interger
    id = db.Column(db.Integer, primary_key=True) 
    title = db.Column(db.String(100), nullable=False)
    subtitle = db.Column(db.String(300), nullable=False)
    text = db.Column(db.Text, nullable=False)

    # Metodo per rappresentare l'oggetto (va dentro la classe)
    def _repr_(self):
        return f'<Card {self.id}>'

# Creazione effettiva del database (eseguire una volta)
with app.app_context():
    db.create_all()

# --- ROTTE ---

@app.route('/')
def index():
    # Consegna #2: Recuperiamo tutte le schede dal database
    cards = Card.query.order_by(Card.id.desc()).all()
    return render_template('index.html', cards=cards)

@app.route('/card/<int:id>')
def card(id):
    # Consegna #2: Recuperiamo la scheda specifica tramite ID
    card_item = Card.query.get_or_404(id)
    return render_template('card.html', card=card_item)

@app.route('/create')
def create():
    return render_template('create_card.html')

@app.route('/form_create', methods=['GET','POST'])
def form_create():
    if request.method == 'POST':
        title = request.form['title']
        subtitle = request.form['subtitle']
        text = request.form['text']

        # Creazione e salvataggio nel DB
        new_card = Card(title=title, subtitle=subtitle, text=text)
        db.session.add(new_card)
        db.session.commit()

        return redirect('/')
    return render_template('create_card.html')

if __name__ == "__main__":
    app.run(debug=True)
