from flask import Flask, render_template, request
import emoji

app = Flask(__name__)

lista_respuestas = []

@app.route('/', methods=['GET', 'POST'])
def formulario():
    if request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form['email']
        sector = request.form['sector']
        edad = request.form['edad']
        opcion = request.form['opcion']
        opcional = 'opcional' in request.form
        comentarios = request.form['comentarios']
        
        respuesta = {
            'nombre': nombre,
            'email': email,
            'sector': sector,
            'edad': edad,
            'opcion': opcion,
            'opcional': opcional,
            'comentarios': comentarios
        }
        
        # Agregar a la lista global
        lista_respuestas.append(respuesta)


        return render_template('resultado.html', 
                             nombre=nombre, 
                             email=email, 
                             sector=sector, 
                             edad=edad, 
                             opcion=opcion, 
                             opcional=opcional, 
                             comentarios=comentarios,
                             respuesta=respuesta)
    
    return render_template('formulario.html')

@app.route('/resultado')
def resultado():
    return render_template('resultado.html')

@app.route('/', methods=['GET'])
def index():
    return render_template('formulario.html')

@app.route('/lista', methods=['GET'])
def lista():
    # ✅ Simplemente pasamos la lista completa
    return render_template('lista.html', items=lista_respuestas)

app.static_folder = 'static'
app.template_folder = 'templates'


@app.template_filter('emojify')
def emoji_filter(s):
    return emoji.emojize(s)

@app.template_filter('edadify')
def edad_filter(edad):
    return f"{edad} años"


if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0')