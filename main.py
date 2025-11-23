from flask import Flask, render_template, request

app = Flask(__name__)


# --- RUTA PRINCIPAL (MENÚ) ---
@app.route('/')
def index():
    # Renderiza la página principal con los dos botones
    return render_template('index.html')


# --- EJERCICIO 1: CALCULO DE COMPRAS ---
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1_page():
    resultado = None

    if request.method == 'POST':
        try:
            # Recoger y validar datos
            nombre = request.form.get('nombre')
            edad = int(request.form.get('edad'))
            cantidad = int(request.form.get('cantidad'))

            VALOR_TARRO = 9000  # Valor de cada tarro [cite: 32]
            total_sin_descuento = cantidad * VALOR_TARRO

            descuento_porcentaje = 0.0

            # Lógica de Descuento
            if 18 <= edad <= 30:
                # Descuento 15% para edad entre 18 y 30 (inclusive) [cite: 33]
                descuento_porcentaje = 0.15
            elif edad > 30:
                # Descuento 25% para mayores de 30 [cite: 34]
                descuento_porcentaje = 0.25
            # Menores de 18 no tienen descuento [cite: 34]

            # Cálculos Finales
            descuento_monto = total_sin_descuento * descuento_porcentaje
            total_a_pagar = total_sin_descuento - descuento_monto

            # Preparar el resultado para mostrar [cite: 35]
            resultado = {
                'nombre': nombre,
                'total_sin_descuento': f"${total_sin_descuento:,.0f}",
                'descuento_monto': f"${descuento_monto:,.1f}",
                'total_a_pagar': f"${total_a_pagar:,.1f}"
            }

        except ValueError:
            resultado = {'error': 'Error: La edad y la cantidad deben ser números enteros.'}

    return render_template('ejercicio1.html', resultado=resultado)


# --- EJERCICIO 2: INICIO DE SESIÓN ---
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2_page():
    mensaje = None

    if request.method == 'POST':
        # Recoger datos
        usuario_ingresado = request.form.get('usuario')
        clave_ingresada = request.form.get('contrasena')

        # Verificar Credenciales
        if usuario_ingresado == 'juan' and clave_ingresada == 'admin':
            # Usuario juan, Administrador [cite: 38, 40]
            mensaje = "Bienvenido administrador juan"

        elif usuario_ingresado == 'pepe' and clave_ingresada == 'user':
            # Usuario pepe, Usuario [cite: 39, 41]
            mensaje = "Bienvenido usuario pepe"

        else:
            # Credenciales incorrectas [cite: 44]
            mensaje = "Usuario o contraseña incorrectos"

    return render_template('ejercicio2.html', mensaje=mensaje)


if __name__ == '__main__':

    app.run(debug=True, port=5000)