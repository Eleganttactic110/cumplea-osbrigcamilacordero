import os
import webbrowser

archivo_html = "index.html"

html = """
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>🌹Feliz Cumpleaños Señorita Camila🌹</title>
  <style>
    body {
      margin: 0;
      font-family: Arial, sans-serif;
      text-align: center;
      position: relative;
    }
    body::before {
      content: "";
      position: fixed;
      top: 0; left: 0; right: 0; bottom: 0;
      background: url('https://i.makeagif.com/media/2-14-2021/MAfEOC.gif') center center fixed;
      background-size: cover;
      opacity: 0.35;
      z-index: -1;
    }
    .corner {
      position: fixed;
      width: 100px;
      height: 100px;
      z-index: 10;
    }
    .top-left { top: 10px; left: 10px; }
    .top-right { top: 10px; right: 10px; }
    .bottom-left { bottom: 10px; left: 10px; }
    .bottom-right { bottom: 10px; right: 10px; }

    .back-button {
      position: fixed;
      top: 15px;
      left: 110px;
      background-color: #ff6699;
      color: white;
      padding: 8px 14px;
      border: none;
      border-radius: 6px;
      cursor: pointer;
      font-weight: bold;
      z-index: 9;
    }

    h1 {
      margin-top: 80px;
      color: #cc3366;
      font-size: 2.5em;
      text-shadow: 1px 1px 2px #fff;
    }

    .phrase {
      font-size: 1.2em;
      color: #000;
      background-color: transparent;
      display: inline;
      padding: 0;
      border-radius: 0;
    }

    .envelope {
      width: 150px;
      margin-top: 25px;
      cursor: pointer;
    }

    .menu {
      display: none;
      margin-top: 30px;
    }

    .menu-item {
      display: inline-block;
      margin: 10px 30px;
      text-align: center;
    }

    .menu-item img {
      width: 120px;
      cursor: pointer;
    }

    .menu-item span {
      display: block;
      margin-top: 8px;
      font-weight: bold;
      color: #cc3366;
    }

    .section {
      display: none;
      position: relative;
      margin: 40px auto;
      padding: 20px;
      background: rgba(255,255,255,0.9);
      border-radius: 10px;
      max-width: 600px;
      color: #000;
      box-shadow: 0 0 10px rgba(0,0,0,0.1);
      z-index: 1;
    }

    .side-img {
      position: absolute;
      width: 160px;
      top: 50%;
      transform: translateY(-50%);
      z-index: 0;
    }

    .section#video .side-img.left,
    .section#carta .side-img.left,
    .section#acrostico .side-img.left { left: -180px; }

    .section#video .side-img.right,
    .section#carta .side-img.right,
    .section#acrostico .side-img.right { right: -180px; }

    @media (max-width: 600px) {
      .side-img { display: none; }
    }

    video {
      width: 100%;
      border-radius: 10px;
    }
  </style>
</head>
<body>
  <button class="back-button" onclick="goBack()">Regresar</button>

  <a href="https://www.google.com"><img src="https://www.gifsanimados.org/data/media/527/corazon-con-cara-imagen-animada-0079.gif" class="corner top-left" /></a>
  <a href="https://www.google.com"><img src="https://www.gifsanimados.org/data/media/527/corazon-con-cara-imagen-animada-0079.gif" class="corner top-right" /></a>
  <a href="https://www.google.com"><img src="https://www.gifsanimados.org/data/media/527/corazon-con-cara-imagen-animada-0079.gif" class="corner bottom-left" /></a>
  <a href="https://www.google.com"><img src="https://www.gifsanimados.org/data/media/527/corazon-con-cara-imagen-animada-0079.gif" class="corner bottom-right" /></a>

  <h1>🌹Querida Brigadier Camila, Feliz Cumpleaños y Feliz Vida🌹</h1>
  <p><strong>❤Gracias por ser una mujer maravillosa que ilumina la vida de todos los que la conocemos, siga adelante luchando por sus sueños y nunca olvide que hay personas que la queremos y apoyamos siempre, recuerde lo valiosa y talentosa que es y que nunca esta sola, ahi estaré siempre queme lo permita y me necesite❤</div>
  <br />
  <p><strong>🌹Porfavor de clic en la "ROSA" para empezar🌹</strong></p>
  <br />
  <img src="https://i.pinimg.com/originals/a0/5a/cf/a05acf4dc41f3d94dea2703003c29359.gif" class="envelope" onclick="document.getElementById('menu').style.display='block'" />
  
  <p>🌹Ninguna flor se compara con la belleza que tiene tanto en su interior como en el exterior, porque ser una buena persona es lo mas importante asi como usted es, llena de valores y principios, nadie se compara con usted, es unica en el mundo y eso la hace aun mas valiosa. Asi mismo le pido perdón y espero le guste este detalle🌹</p>
  <div id="menu" class="menu">
    <p><strong>Porfavor da clic en cada imagen para abrir tu sorpresa 🎁, el contenido se vera debajo de cada imagen</strong></p>
    <p>💌1.El primero es una carta la cual te pido la leas detenidamente y te pido porfavor me digas que piensas de ella 💌</p>
    <p>🎶2.Es el video de una canción la cual te la dedico🎶</p>
    <p>🌹3.Es una sopresa o bueno un poema corto de mi autoria que espero te guste🌹</p>
    <div class="menu-item">
      <img src="https://i.pinimg.com/originals/ca/7c/7a/ca7c7a089784e8f02ca4d81d9ae008ab.gif" onclick="show('carta')" />
      <span>Carta</span>
    </div>
    <div class="menu-item">
      <img src="https://media4.giphy.com/media/v1.Y2lkPTZjMDliOTUycncwaXFtYWIxa3MybnA1N3JzYTVweWR6d2JuMWp0bG91M2RrazFuayZlcD12MV9naWZzX3NlYXJjaCZjdD1n/mcsPU3SkKrYDdW3aAU/source.gif" onclick="show('video')" />
      <span>Video</span>
    </div>
    <div class="menu-item">
      <img src="https://i.pinimg.com/originals/21/ff/f6/21fff6cddb4f2fe9744b3b4fecd1f141.gif" onclick="show('acrostico')" />
      <span>Sorpresa</span>
    </div>
  </div>

  <div id="carta" class="section">
    <img src="mi_imagen1.jpg" class="side-img left">
    <img src="https://media.tenor.com/JlLG6zqa1yYAAAAM/meper-donas.gif" class="side-img right">
    <h2>💌 Carta para Camila 💌</h2>
    <p>Mi Querida Brigadier Camila Cordero,<br />Estimada Camila,

Reciba usted un cordial saludo. En esta fecha tan especial, me permito escribirle con el más profundo respeto y cariño, para expresarle mis más sinceras felicitaciones por su cumpleaños. Que este nuevo año de vida le traiga abundantes bendiciones, salud, alegría y éxitos en cada uno de sus proyectos.

Aprovecho esta ocasión para manifestarle algo que guardo en mi corazón desde hace tiempo: mi aprecio y admiración por usted han crecido de manera significativa, al punto de poder decir con certeza que le amo. No se trata de palabras impulsivas, sino de un sentimiento que ha madurado con el tiempo, basado en lo que usted representa: una mujer íntegra, inteligente, fuerte y profundamente valiosa.

Sé que sus días están llenos de responsabilidades y compromisos, y comprendo que su tiempo es limitado. Por ello, no pretendo interrumpir ni presionar. Solo quiero que sepa que aquí estaré, con paciencia y respeto, esperando el momento en que usted considere oportuno permitirme compartir una salida, una conversación o simplemente un instante de su compañía.

No busco apresurar nada, ni imponer sentimientos. Mi intención es simplemente estar presente, con discreción y afecto, y hacerle saber que cuenta con alguien que la estima sinceramente y que desea lo mejor para usted, hoy y siempre.

Feliz cumpleaños, Camila. Que este día sea tan hermoso como usted merece.

Con todo mi respeto y cariño, 

Feliz cumpleaños Melegim.
</p>
  <br />Att: Anthony.R</p> 
  </div>

  <div id="video" class="section">
    <img src="mi_imagen2.jpg" class="side-img left">
    <img src="https://gifs.org.es/gifs/2022/10/feliz-cumple-tarta-animada.gif" class="side-img right">
    <h2>🎶Canción🎶</h2>
    <video controls>
      <source src="mi_video.mp4" type="video/mp4" />
      Tu navegador no admite la reproducción de video.
    </video>
    <p><br /> 🎶🌹Camila, esta canción se la dedico porque desde que la conocí sentí que usted es una mujer maravillosa de la cual me enamore perdidamente y ademas por quien vale la pena esperar. Me cautivó con su forma de ser, su belleza y su autenticidad, y aunque sé que no todo ha sido fácil y talvez la molesto en mi intento de demostrarle mi amor, esta canción expresa lo que muchas veces no supe decirle en los mensajes o llamadas. 
    Si el ritmo no es de su agrado, solo te pido que escuche la letra con atención, porque ahí está el mensaje que quiero transmitirle. Gracias por existir.🌹🎶</div>

  <div id="acrostico" class="section">
    <img src="mi_imagen3.jpg" class="side-img left">
    <img src="https://i.pinimg.com/originals/7f/3c/bb/7f3cbb89a91d158168ab89594825e375.gif" class="side-img right">
    <h2> Acróstico - 🌹 Camila 🌹</h2>
    <p style="text-align: left;">
      <strong>💌C</strong> - Cada gesto suyo es un regalo de ternura,<br />
      <strong>💌A</strong> - A su lado la vida se llena de dulzura,<br />
      <strong>💌M</strong> - Mil razones tengo para admirarla sin medida,<br />
      <strong>💌I</strong> - Inspira ternura, fuerza y alegría compartida,<br />
      <strong>💌L</strong> - La vida con su presencia se vuelve más bonita,<br />
      <strong>💌A</strong> - Agradezco al destino por cruzarla en mi vida. 💌
      <p>🌹Le deseo lo mejor en este nuevo año de vida que cumple que sea lleno de bendiciones y exitos para usted, la quiero mucho y espero le haya gustado este detalle🌹</p>
    </p>
  </div>

  <script>
    function show(id) {
      document.querySelectorAll('.section').forEach(el => el.style.display = 'none');
      document.getElementById(id).style.display = 'block';
    }
    function goBack() {
      document.querySelectorAll('.section').forEach(el => el.style.display = 'none');
      document.getElementById('menu').style.display = 'none';
    }
  </script>
</body>
</html>
"""

with open(archivo_html, "w", encoding="utf-8") as f:
    f.write(html)

webbrowser.open("file://" + os.path.abspath(archivo_html))

print("✅ Página completamente actualizada con video local, acróstico alineado, títulos del menú y estilo refinado.")
