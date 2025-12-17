from flask import Flask, render_template_string, request

app = Flask(__name__)

# ---------------- PRODUCTOS ----------------
productos = [
    {
        "nombre": "Vela Pequeña",
        "precio": 5,
        "imagen": "https://www.bodina.pe/cdn/shop/files/image00004.jpg?crop=region&crop_height=1492&crop_left=0&crop_top=3&crop_width=1000&v=1753485305&width=1000",
        "descripcion": "Hecha de cera natural con esencia de lavanda."
    },
    {
        "nombre": "Vela Mediana",
        "precio": 3,
        "imagen": "https://cdn.assets-casacor.tec.br/file/casacor-images-news/2025/03/cozy-composition-with-candles-knitted-element-garland.webp",
        "descripcion": "Ideal para decorar tu hogar y crear ambiente acogedor."
    }
]

# ---------------- PORTADA ----------------
PORTADA_HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Velas que Inspiran</title>
<style>
body { margin:0; font-family: Arial, sans-serif; }
.portada {
    height: 100vh;
    background-image: url('https://s.yimg.com/ny/api/res/1.2/YhZaEpA.SucB7zGJ2amVDw--/YXBwaWQ9aGlnaGxhbmRlcjt3PTEyNDI7aD04Mjg7Y2Y9d2VicA--/https://s.yimg.com/os/creatr-uploaded-images/2023-03/04f15390-c422-11ed-bf53-045caf7849fd');
    background-size: cover;
    background-position: center;
    display:flex;
    justify-content:center;
    align-items:center;
}
.boton {
    background: rgba(255,255,255,0.85);
    color: #8a5a2b;
    padding: 25px 50px;
    font-size: 28px;
    border-radius: 15px;
    text-decoration: none;
    border: 3px solid #fff;
    font-weight:bold;
    transition: 0.3s;
}
.boton:hover {
    background: #8a5a2b;
    color: white;
}
</style>
</head>
<body>
<div class="portada">
    <a href="/tienda" class="boton">INGRESAR A LA TIENDA</a>
</div>
</body>
</html>
"""

# ---------------- TIENDA ----------------
TIENDA_HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Tienda - Velas</title>
<style>
body { margin:0; font-family: Arial; background:#f6efe8; }
header { background:#caa472; color:white; padding:20px; text-align:center; }
.productos { display:grid; grid-template-columns:repeat(auto-fit, minmax(250px, 1fr)); gap:25px; padding:30px; }
.card { background:white; border-radius:12px; padding:15px; text-align:center; box-shadow: 0 4px 15px rgba(0,0,0,0.1); transition:0.3s; }
.card:hover { transform: scale(1.03); }
.card img { width:100%; border-radius:10px; cursor:pointer; }
.precio { font-size:18px; font-weight:bold; color:#8a5a2b; margin:10px 0;}
</style>
</head>
<body>
<header>
    <h1>Velas que Inspiran</h1>
    <p>Velas artesanales hechas con amor</p>
</header>

<div class="productos">
{% for p in productos %}
<div class="card">
    <a href="/producto/{{ p.nombre|replace(' ', '_') }}">
        <img src="{{ p.imagen }}" alt="{{ p.nombre }}">
    </a>
    <h3>{{ p.nombre }}</h3>
    <p class="precio">S/ {{ p.precio }}</p>
</div>
{% endfor %}
</div>
</body>
</html>
"""

# ---------------- DETALLE PRODUCTO ----------------
PRODUCTO_HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>{{ producto.nombre }}</title>
<style>
body { font-family: Arial; background:#fefcf5; text-align:center; padding:50px; color:#4b3621; }
img { max-width:300px; border-radius:12px; margin:20px 0;}
h1 { color:#8a5a2b; font-size:36px; }
.precio { font-size:22px; font-weight:bold; margin:10px 0;}
.descripcion { font-size:18px; margin:20px 0; }
.boton { background:#caa472; color:white; padding:15px 30px; text-decoration:none; border-radius:10px; font-size:18px; margin:10px; display:inline-block; }
.boton:hover { background:#8a5a2b; }
</style>
</head>
<body>
<h1>{{ producto.nombre }}</h1>
<img src="{{ producto.imagen }}" alt="{{ producto.nombre }}">
<p class="precio">S/ {{ producto.precio }}</p>
<p class="descripcion">{{ producto.descripcion }}</p>

<a href="/pagar/{{ producto.nombre|replace(' ', '_') }}" class="boton">Ir a Pagar</a>
<a href="/tienda" class="boton">Volver a la tienda</a>
</body>
</html>
"""

# ---------------- PAGO ----------------
PAGO_HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Pagar {{ producto.nombre }}</title>
<style>
body { font-family: Arial; background:#fefcf5; text-align:center; padding:50px; color:#4b3621;}
h1 { color:#8a5a2b; font-size:36px; }
.metodo { display:inline-block; margin:20px; text-align:center; vertical-align:top;}
.metodo img { width:120px; height:120px; border-radius:12px; transition:0.3s; cursor:pointer; }
.metodo img:hover { transform: scale(1.1); }
.metodo a { display:block; margin-top:10px; text-decoration:none; font-weight:bold; color:#8a5a2b; }
.metodo a:hover { color:#caa472; }
form { background: #fff4e0; padding: 15px; border-radius: 10px; margin-top:10px; text-align:left; display:none; width:250px; }
form input { width: 100%; padding:8px; margin:5px 0; border-radius:5px; border:1px solid #ccc; }
form label { font-weight:bold; }
form .precio { font-weight:bold; margin-top:10px; }
.boton { background:#caa472; color:white; padding:10px 25px; text-decoration:none; border-radius:10px; font-size:16px; margin-top:10px; display:block; text-align:center; cursor:pointer; }
.boton:hover { background:#8a5a2b; }
</style>
<script>
function mostrarFormulario(id) {
    var forms = document.querySelectorAll('form');
    forms.forEach(f => f.style.display = 'none');
    document.getElementById(id).style.display = 'block';
}
</script>
</head>
<body>
<h1>Pagar {{ producto.nombre }}</h1>

<div class="metodo">
    <img src="https://scontent.flim19-1.fna.fbcdn.net/v/t1.6435-9/121128836_1712718212229102_7628081953784337208_n.jpg?_nc_cat=111&ccb=1-7&_nc_sid=833d8c&_nc_ohc=atoeBzdfxBoQ7kNvwG2QuLd&_nc_oc=AdnzdYtR1P-BVo-WppOlgu33cucny6gHVvQLiEVFYD2g2-DLz7aKGB8z7rjjF0F5ki0&_nc_zt=23&_nc_ht=scontent.flim19-1.fna&_nc_gid=tE9GbvD-EbHkwYYS0ZlFsg&oh=00_Afm-lAqAI7g5OcayrK6uP58v8fiyYa51nmoVf3BagU39gA&oe=69693196" alt="Tarjetas" onclick="mostrarFormulario('tarjeta')">
    <a href="javascript:void(0)" onclick="mostrarFormulario('tarjeta')">Tarjetas</a>
    <form id="tarjeta" method="POST">
        <label>Nombre y Apellidos:</label>
        <input type="text" name="nombre" required>
        <label>Número de Tarjeta:</label>
        <input type="text" name="numero" required>
        <label>Tipo de Tarjeta:</label>
        <input type="text" name="tipo" required>
        <label>Contraseña:</label>
        <input type="password" name="contrasena" required>
        <div class="precio">Precio: S/ {{ producto.precio }}</div>
        <input type="submit" value="Pagar" class="boton">
    </form>
</div>

<div class="metodo">
    <img src="https://upload.wikimedia.org/wikipedia/commons/0/08/Icono_de_la_aplicaci%C3%B3n_Yape.png" alt="Yape" onclick="mostrarFormulario('yape')">
    <a href="javascript:void(0)" onclick="mostrarFormulario('yape')">Yape</a>
    <form id="yape" method="POST">
        <label>Número:</label>
        <input type="text" name="numero" required>
        <label>Código de Aprobación:</label>
        <input type="text" name="codigo" required>
        <div class="precio">Precio: S/ {{ producto.precio }}</div>
        <input type="submit" value="Pagar" class="boton">
    </form>
</div>

<div class="metodo">
    <img src="https://images.seeklogo.com/logo-png/38/1/plin-logo-png_seeklogo-386806.png" alt="Plin" onclick="mostrarFormulario('plin')">
    <a href="javascript:void(0)" onclick="mostrarFormulario('plin')">Plin</a>
    <form id="plin" method="POST">
        <label>Número:</label>
        <input type="text" name="numero" required>
        <label>Código de Aprobación:</label>
        <input type="text" name="codigo" required>
        <div class="precio">Precio: S/ {{ producto.precio }}</div>
        <input type="submit" value="Pagar" class="boton">
    </form>
</div>

<br>
<a href="/tienda" class="boton">Volver a la tienda</a>
</body>
</html>
"""

# ---------------- PAGO REALIZADO ----------------
PAGO_REALIZADO_HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>¡Pago Realizado!</title>
<style>
body { 
    font-family: Arial; 
    background: linear-gradient(135deg, #ffecd2, #fcb69f); 
    text-align:center; 
    padding:50px; 
    color:#4b3621; 
    overflow: hidden;
}
h1 { 
    color:#8a5a2b; 
    font-size:48px; 
    margin-bottom:20px; 
    text-shadow: 2px 2px #fff; 
}
img { 
    max-width:300px; 
    border-radius:15px; 
    margin:20px 0;
    box-shadow: 0 8px 20px rgba(0,0,0,0.3);
}
.precio { 
    font-size:28px; 
    font-weight:bold; 
    margin:20px 0; 
    color:#d94e3f;
}
.boton { 
    background:#8a5a2b; 
    color:white; 
    padding:15px 30px; 
    text-decoration:none; 
    border-radius:10px; 
    font-size:20px; 
    margin-top:20px; 
    display:inline-block; 
    transition:0.3s;
}
.boton:hover { 
    background:#caa472; 
}

/* Serpentinas animadas */
@keyframes caer {
    0% { transform: translateY(-100px) rotate(0deg); }
    100% { transform: translateY(800px) rotate(360deg); }
}
.serpentina {
    position: absolute;
    width: 10px;
    height: 30px;
    background: linear-gradient(to right, #fbc2eb, #a6c1ee);
    animation: caer 3s linear infinite;
    opacity: 0.8;
}
</style>
<script>
function crearSerpentinas() {
    for(let i=0;i<50;i++){
        let s = document.createElement('div');
        s.classList.add('serpentina');
        s.style.left = Math.random()*window.innerWidth + 'px';
        s.style.animationDuration = (2+Math.random()*3) + 's';
        s.style.background = 'hsl(' + Math.random()*360 + ', 80%, 60%)';
        document.body.appendChild(s);
    }
}
window.onload = crearSerpentinas;
</script>
</head>
<body>
<h1>¡Pago Realizado!</h1>
<img src="https://anibaldeotero.es/wp-content/uploads/2020/04/Pago-realizado.png" alt="Pago realizado">
<p class="precio">Monto: S/ {{ producto.precio }}</p>
<a href="/tienda" class="boton">Volver a la tienda</a>
<a href="/agradecimiento" class="boton">Agradecimiento</a>
</body>
</html>
"""

# ---------------- AGRADECIMIENTO EMOTIVO ----------------
AGRADECIMIENTO_HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>¡Gracias!</title>
<style>
body {
    font-family: Arial, sans-serif;
    background: linear-gradient(135deg, #ffe6e6, #ffcccc);
    text-align:center;
    padding:50px;
    color:#4b3621;
    position: relative;
    overflow: hidden;
}
@keyframes caer {
    0% { transform: translateY(-50px) rotate(0deg); opacity:1; }
    100% { transform: translateY(800px) rotate(360deg); opacity:0; }
}
.corazon {
    position: absolute;
    width: 20px;
    height: 20px;
    background: red;
    clip-path: polygon(50% 0%, 61% 12%, 75% 12%, 88% 25%, 88% 38%, 75% 50%, 50% 75%, 25% 50%, 12% 38%, 12% 25%, 25% 12%, 39% 12%);
    animation: caer 4s linear infinite;
}
h1 { font-size:40px; margin-bottom:20px; color:#b33a3a; text-shadow: 2px 2px #fff; }
p { font-size:22px; margin:20px 0; }
img { max-width:500px; margin:30px 0; border-radius:12px; box-shadow: 0 8px 20px rgba(0,0,0,0.3); }
.boton { background:#b33a3a; color:white; padding:15px 30px; text-decoration:none; border-radius:10px; font-size:18px; margin-top:20px; display:inline-block; transition:0.3s; }
.boton:hover { background:#ff8080; }
</style>
<script>
function crearCorazones() {
    for(let i=0;i<50;i++){
        let c = document.createElement('div');
        c.classList.add('corazon');
        c.style.left = Math.random()*window.innerWidth + 'px';
        c.style.animationDuration = (3+Math.random()*3)+'s';
        document.body.appendChild(c);
    }
}
window.onload = crearCorazones;
</script>
</head>
<body>
<h1>Gracias profesora Alejandra Vazquez</h1>
<p>y discúlpeme por mi falta de responsabilidad, tenga un buen día.</p>
<img src="https://www.betterteam.com/images/betterteam-thank-you-letter.png?crop=2:1,smart&width=730" alt="Gracias">
<br>
<a href="/tienda" class="boton">Volver a la tienda</a>
</body>
</html>
"""


# ---------------- RUTAS ----------------
@app.route("/")
def inicio():
    return render_template_string(PORTADA_HTML)


@app.route("/tienda")
def tienda():
    return render_template_string(TIENDA_HTML, productos=productos)


@app.route("/producto/<nombre>")
def producto(nombre):
    nombre_real = nombre.replace("_", " ")
    producto = next((p for p in productos if p["nombre"] == nombre_real), None)
    if producto:
        return render_template_string(PRODUCTO_HTML, producto=producto)
    return "Producto no encontrado", 404


@app.route("/pagar/<nombre>", methods=["GET", "POST"])
def pagar(nombre):
    nombre_real = nombre.replace("_", " ")
    producto = next((p for p in productos if p["nombre"] == nombre_real), None)
    if not producto:
        return "Producto no encontrado", 404

    if request.method == "POST":
        return render_template_string(PAGO_REALIZADO_HTML, producto=producto)

    return render_template_string(PAGO_HTML, producto=producto)


@app.route("/agradecimiento")
def agradecimiento():
    return render_template_string(AGRADECIMIENTO_HTML)

# ---------------- SERVIDOR ----------------
if __name__ == "__main__":
    # Modo debug para que no se cierre solo
    app.run(debug=True, host="0.0.0.0", port=8080)
