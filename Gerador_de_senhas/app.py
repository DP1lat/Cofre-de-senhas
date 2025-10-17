from flask import Flask, render_template, request
import random
import string

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    senha_gerada = ""
    if request.method == "POST":
        tamanho = int(request.form["tamanho"])
        usar_numeros = 'numbers' in request.form
        usar_letras = 'letters' in request.form
        usar_simbolos = 'symbols' in request.form
        
        caracteres = ""
        if usar_numeros:
            caracteres += string.digits
        if usar_letras:
            caracteres += string.ascii_letters
        if usar_simbolos:
            caracteres += string.punctuation
        if not caracteres:
            caracteres = string.ascii_letters
        
        senha_gerada = ''.join(random.choice(caracteres) for _ in range(tamanho))
        
    return render_template("index.html", senha=senha_gerada)

if __name__ == "__main__":
    app.run(debug=True)