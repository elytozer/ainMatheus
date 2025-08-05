from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Veiculo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    tipo = db.Column(db.String(50), nullable=False)
    cor = db.Column(db.String(50), nullable=False)
    modelo = db.Column(db.String(100), nullable=False)
    ano_fabricacao = db.Column(db.Integer, nullable=False)
    ano_emplacamento = db.Column(db.Integer, nullable=False)
    marca = db.Column(db.String(50), nullable=False)
    quilometragem = db.Column(db.Integer, nullable=False)

class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), nullable=False)
    senha = db.Column(db.String(120), nullable=False)

    def __repr__(self):
        return f"<Usuario {self.nome}>"