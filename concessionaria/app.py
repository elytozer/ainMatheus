from flask import Flask, render_template, request, redirect, url_for, session, flash
from models import db, Veiculo, Usuario
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Configurações da aplicação
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///veiculos.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'sua_chave_secreta_aqui' # IMPORTANTE: Mude para uma chave secreta real e segura

# Inicializa o banco de dados
db.init_app(app)

# Cria as tabelas do banco de dados
with app.app_context():
    db.create_all()

# --- ROTAS DE AUTENTICAÇÃO ---

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        nome = request.form['nome']
        senha = request.form['senha']
        usuario = Usuario.query.filter_by(nome=nome).first()

        if usuario and check_password_hash(usuario.senha, senha):
            session['usuario_id'] = usuario.id
            session['usuario_nome'] = usuario.nome
            flash('Login realizado com sucesso!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Nome de usuário ou senha inválidos.', 'danger')

    return render_template('login.html')

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        nome = request.form['nome']
        senha = request.form['senha']

        usuario_existente = Usuario.query.filter_by(nome=nome).first()
        if usuario_existente:
            flash('Este nome de usuário já existe.', 'warning')
            return redirect(url_for('cadastro'))

        senha_hash = generate_password_hash(senha)
        novo_usuario = Usuario(nome=nome, senha=senha_hash)
        db.session.add(novo_usuario)
        db.session.commit()

        flash('Cadastro realizado com sucesso! Faça o login.', 'success')
        return redirect(url_for('login'))

    return render_template('cadastro.html')

@app.route('/logout')
def logout():
    session.pop('usuario_id', None)
    session.pop('usuario_nome', None)
    flash('Você saiu do sistema.', 'info')
    return redirect(url_for('login'))


# --- ROTAS DE VEÍCULOS (PROTEGIDAS) ---

@app.route('/', methods=['GET', 'POST'])
def index():
    if 'usuario_id' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        novo_veiculo = Veiculo(
            tipo=request.form['tipo'],
            cor=request.form['cor'],
            modelo=request.form['modelo'],
            ano_fabricacao=int(request.form['ano_fabricacao']),
            ano_emplacamento=int(request.form['ano_emplacamento']),
            marca=request.form['marca'],
            quilometragem=int(request.form['quilometragem'])
        )
        db.session.add(novo_veiculo)
        db.session.commit()
        flash('Veículo cadastrado com sucesso!', 'success')
        return redirect(url_for('index'))
    
    filtro_tipo = request.args.get('tipo', '')
    filtro_marca = request.args.get('marca', '')
    query = Veiculo.query
    if filtro_tipo:
        query = query.filter_by(tipo=filtro_tipo)
    if filtro_marca:
        query = query.filter(Veiculo.marca.ilike(f'%{filtro_marca}%'))
    veiculos = query.all()

    return render_template('index.html', veiculos=veiculos, filtro_tipo=filtro_tipo, filtro_marca=filtro_marca)

@app.route('/delete/<int:veiculo_id>')
def delete_veiculo(veiculo_id):
    if 'usuario_id' not in session:
        return redirect(url_for('login'))
        
    veiculo = Veiculo.query.get_or_404(veiculo_id)
    db.session.delete(veiculo)
    db.session.commit()
    flash('Veículo excluído com sucesso!', 'success')
    return redirect(url_for('index'))

@app.route('/edit/<int:veiculo_id>', methods=['GET', 'POST'])
def edit_veiculo(veiculo_id):
    if 'usuario_id' not in session:
        return redirect(url_for('login'))

    veiculo = Veiculo.query.get_or_404(veiculo_id)
    if request.method == 'POST':
        veiculo.tipo = request.form['tipo']
        veiculo.cor = request.form['cor']
        veiculo.modelo = request.form['modelo']
        veiculo.ano_fabricacao = int(request.form['ano_fabricacao'])
        veiculo.ano_emplacamento = int(request.form['ano_emplacamento'])
        veiculo.marca = request.form['marca']
        veiculo.quilometragem = int(request.form['quilometragem'])
        db.session.commit()
        flash('Veículo atualizado com sucesso!', 'success')
        return redirect(url_for('index'))
    return render_template('edit.html', veiculo=veiculo)


if __name__ == '__main__':
    app.run(debug=True)