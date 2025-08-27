import os
from flask import Flask, render_template, request, redirect, url_for, flash
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash

# --- CONFIGURAÇÃO INICIAL ---
basedir = os.path.abspath(os.path.dirname(__file__))
app = Flask(__name__)
app.config['SECRET_KEY'] = 'uma-chave-secreta-muito-dificil'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'database.db')
db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'pagina_login'

# --- FONTE DE DADOS DAS DIETAS ---
DIETAS_DATA = {
    'Clássico': {
        'detalhado': "<b>Café:</b> 2 Ovos mexidos com Bacon.<br><b>Almoço:</b> Peito de frango grelhado (150g). Salada de folhas verdes com tomate cereja à vontade.<br><b>Jantar:</b> Salmão assado (180g). Brócolis cozido.",
        'simplificado': {
            'cafe': 'Ovos com bacon',
            'almoco': 'Frango e salada',
            'jantar': 'Salmão e brócolis'
        }
    },
    'Cetogênico': {
        'detalhado': "<b>Café:</b> 2 omeletes c/ muçarela.<br><b>Almoço:</b> 150g Bife acebolado.<br> Salada grande de folhas escuras com parmesão.<br><b>Jantar:</b> Bisteca suína (200g). Purê de couve-flor cremoso.",
        'simplificado': {
            'cafe': 'Omelete c/ queijo',
            'almoco': 'Bife com salada',
            'jantar': 'Bisteca e purê'
        }
    },
    'Leve': {
        'detalhado': "<b>Café:</b> (1 Pote) Iogurte natural integral com 100g de morangos.<br><b>Almoço:</b> Salada completa com folhas variadas, 1 lata de atum e palmito.<br><b>Jantar:</b> Filé de tilápia com limão siciliano e tomate (180g).",
        'simplificado': {
            'cafe': 'Iogurte c/ morangos',
            'almoco': 'Salada de atum',
            'jantar': 'Tilápia e aspargos'
        }
    }
}


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# --- MODELOS DO BANCO DE DADOS (COM A NOVA COLUNA DE ANOTAÇÃO) ---
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

class Plano(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    dia_semana = db.Column(db.String(20), nullable=False)
    tipo_dieta = db.Column(db.String(50), nullable=False)
    anotacao = db.Column(db.Text, nullable=True) # Nova coluna

# --- ROTAS DA APLICAÇÃO ---
@app.route('/', methods=['GET', 'POST'])
def pagina_login():
    if request.method == 'POST':
        user = User.query.filter_by(username=request.form['username']).first()
        if user and check_password_hash(user.password, request.form['password']):
            login_user(user)
            return redirect(url_for('pagina_calendario'))
        else:
            # 1. Cria a mensagem de erro
            flash('Usuário ou senha incorretos. Tente novamente.', 'error')
            # 2. Redireciona de volta para a página de login
            return redirect(url_for('pagina_login'))
            
    # Se for um acesso normal (GET), apenas mostra a página
    return render_template('login.html')

@app.route('/cadastro', methods=['GET', 'POST'])
def pagina_cadastro():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        # 1. Verifica se o nome de usuário já existe no banco
        user_existente = User.query.filter_by(username=username).first()

        # 2. Se o usuário já existir, cria uma mensagem de erro e recarrega a página
        if user_existente:
            flash('Este nome de usuário já existe. Por favor, escolha outro.', 'error')
            return redirect(url_for('pagina_cadastro'))

        # 3. Se não existir, prossegue com o cadastro normal
        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
        new_user = User(username=username, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()

        # 4. Cria uma mensagem de sucesso antes de redirecionar para o login
        flash('Cadastro realizado com sucesso! Por favor, faça o login.', 'success')
        return redirect(url_for('pagina_login'))
        
    return render_template('cadastro.html')
    
@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('pagina_login'))

# ROTA DO CALENDÁRIO AGORA SALVA E CARREGA AS ANOTAÇÕES
@app.route('/calendario', methods=['GET', 'POST'])
@login_required
def pagina_calendario():
    if request.method == 'POST':
        anotacao_texto = request.form['anotacao']
        # Usamos um registro especial no banco para a anotação
        anotacao_db = Plano.query.filter_by(user_id=current_user.id, dia_semana='anotacao_geral').first()
        if anotacao_db:
            anotacao_db.anotacao = anotacao_texto
        else:
            nova_anotacao = Plano(user_id=current_user.id, dia_semana='anotacao_geral', tipo_dieta='N/A', anotacao=anotacao_texto)
            db.session.add(nova_anotacao)
        db.session.commit()
        return redirect(url_for('pagina_calendario'))

    # Lógica para mostrar os dados (GET)
    planos_usuario = Plano.query.filter_by(user_id=current_user.id).all()
    plano_semanal = {plano.dia_semana: plano.tipo_dieta for plano in planos_usuario if plano.dia_semana != 'anotacao_geral'}
    anotacao_obj = Plano.query.filter_by(user_id=current_user.id, dia_semana='anotacao_geral').first()
    anotacao_salva = anotacao_obj.anotacao if anotacao_obj else ""
    
    return render_template('calendario.html', plano_semanal=plano_semanal, dietas_info=DIETAS_DATA, anotação_salva=anotacao_salva)

@app.route('/dietas', methods=['GET', 'POST'])
@login_required
def pagina_dietas():
    if request.method == 'POST':
        # Apaga apenas o plano de dietas antigo, preservando a anotação
        Plano.query.filter(Plano.user_id==current_user.id, Plano.dia_semana != 'anotacao_geral').delete()
        
        dias = ['domingo', 'segunda', 'terca', 'quarta', 'quinta', 'sexta', 'sabado']
        for dia in dias:
            # Usamos 'radio' no HTML, então o nome do campo é o dia da semana
            dieta_selecionada = request.form.get(dia)
            if dieta_selecionada:
                novo_plano = Plano(user_id=current_user.id, dia_semana=dia, tipo_dieta=dieta_selecionada)
                db.session.add(novo_plano)
        db.session.commit()
        flash('Plano de refeições salvo com sucesso!', 'success')
        return redirect(url_for('pagina_calendario'))

    # SE A PÁGINA FOR APENAS CARREGADA (GET)
    # 1. Busca no banco o plano do usuário logado
    planos_usuario = Plano.query.filter(Plano.user_id==current_user.id, Plano.dia_semana != 'anotacao_geral').all()
    
    # 2. Organiza o plano em um dicionário para o HTML usar
    plano_salvo = {plano.dia_semana: plano.tipo_dieta for plano in planos_usuario}

    # 3. Envia os dados das dietas E o plano salvo para a página
    return render_template('dietas.html', dietas_info=DIETAS_DATA, plano_salvo=plano_salvo)