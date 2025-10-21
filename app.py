from flask import Flask, request, render_template, redirect
from flask_sqlalchemy import SQLAlchemy
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

db = SQLAlchemy(app)

class Pet(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False)
    raça = db.Column(db.String(50), nullable=False)
    idade = db.Column(db.Integer)
    porte = db.Column(db.String(50), nullable=False)
    especie = db.Column(db.String(50), nullable=False)
    peso = db.Column(db.Integer)

    def __repr__(self):
        return f'<Pet {self.nome}>' 

@app.route('/')
def listar():
    pets = Pet.query.all()
    return render_template('lista.html', pets=pets)

@app.route('/cadastrar', methods=['POST'])
def cadastrar():
    nome = request.form.get('nome')
    raça = request.form.get('raça')
    idade = request.form.get('idade')
    porte = request.form.get('porte')
    especie = request.form.get('especie')
    peso = request.form.get('peso')

    novo_pet = Pet(nome=nome, raça=raça, idade=idade, porte=porte, especie=especie, peso=peso)
    db.session.add(novo_pet)
    db.session.commit()

    return redirect('/')

<<<<<<< HEAD
<<<<<<< HEAD
=======
=======
>>>>>>> a0b545c (TIRANDO A BOSTA DE HEAD DAS PORRAS DOS ARQUIVOS)
@app.route('/pets')
def pets():
    pets = Pet.query.all()
    return render_template('pets.html', pets=pets)

<<<<<<< HEAD

>>>>>>> ef6d2e5 (update: pets cadastrados)
=======
>>>>>>> a0b545c (TIRANDO A BOSTA DE HEAD DAS PORRAS DOS ARQUIVOS)
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)