from flask import Flask, render_template

app = Flask(__name__)
# Página principal
@app.route('/')
def index():
    return render_template('index.html')

# Segunda página
@app.route('/matematicas.html')
def matematicas():
    return render_template('matematicas.html')
# Tercera página
@app.route('/humanidades.html')
def humanidades():
    return render_template('humanidades.html')
# Cuarta página
@app.route('/ingles.html')
def ingles():
    return render_template('ingles.html')

@app.route('/organizacion.html')
def organizacion():
    return render_template('organizacion.html')

@app.route('/tecnicas.html')
def tecnicas():
    return render_template('tecnicas.html')

@app.route('/recursos.html')
def recursos():
    return render_template('recursos.html')

@app.route('/concentracion.html')
def concentracion():
    return render_template('concentracion.html')

if __name__=='__main__':
    app.run(debug=True)

