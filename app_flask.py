from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/soma")
def soma():
    valor1 = float(requests.args.get("valor1"))
    valor2 = float(requests.args.get("valor2"))

    resultado = valor1 + valor2

    return {"resultado": resultado}

@app.route("/subtrair")
def subtrair():
    valor1 = float(requests.args.get("valor1"))
    valor2 = float(requests.args.get("valor2"))

    resultado = valor1 - valor2

    return {"resultado": resultado}

@app.route("/multiplicar")
def multiplicar():
    valor1 = float(requests.args.get("valor1"))
    valor2 = float(requests.args.get("valor2"))

    resultado = valor1 * valor2

@app.route("/dividir")
def dividir():
    valor1 = float(requests.args.get("valor1"))
    valor2 = float(requests.args.get("valor2"))   

    if valor==0:
        return {"erro": "Divisão por zero não é permitida"}

    resultado = valor1 / valor2

    return {"resultado": resultado}

if __name__ == "__main__":
    app.run(debug=True)


 
