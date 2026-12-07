# instala um programa
# pip install flask

from flask import Flask, render_template

# CRIA UMA VARIÁVEL "app" COM AS FUNCIONALIDADES DO FLASK
app = Flask(__name__)

# FUNÇÃO PARA CHAMAR A FUNÇÃO PRINCIPAL "index.html".
@app.route('/')
def home():
    return render_template('index.html')

# O ENDEREÇO DO SITE MUDOU PARA 127.0.0.1:5000/sobre
@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

# O ENDEREÇO DO SITE MUDOU PARA 127.0.0.1:5000/servico
@app.route('/servico')
def servico():
    return render_template('servico.html')

# FUNÇÃO PARA EXECUTAR O ARQUIVO PYTHON (app.py).
if __name__ == '__main__':
    app.run(debug=True)