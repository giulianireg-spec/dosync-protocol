"""Third batch: a pillar page on home automation with just a phone, and the infrared guides.

Same shape as content.py. Checked against the app (src/ir/IrSetup.tsx, src/i18n) and the IR
library index published in dosync-adapters (ir/v1/index.json, 2026-12): 288 AC entries from 111
brands, 51 TV/audio entries from 32 brands, 11 fan entries from 10 brands. Learning a button needs a
Broadlink; the phone's emitter only sends. Learnable buttons: on, off, volume, mute and channel for
TVs; on, off, volume and mute for audio; on and off for the rest.
"""

GUIDES_IR = [
  # ─── Pilar: domótica con el celular ─────────────────────────────────────────
  {
    'key': 'pillar',
    'en': {
      'slug': 'home-automation-with-your-phone',
      'title': 'Home automation with just your phone: how to start without buying a hub',
      'short': 'Home automation with your phone: start here',
      'desc': "Start a smart home with what you already have: your phone, your Wi-Fi and the remotes in the drawer. What you can control, what you need and where to begin.",
      'minutes': 3,
      'body': '''
<p class="lead">Home automation sounds like hubs, wiring and a weekend of setup. It doesn't have to. If you have an Android phone and Wi-Fi, you can start today with what's already in your home, and add things only when you want them.</p>

<h2>What "home automation" really means</h2>
<p>Three things, from simple to advanced:</p>
<ul>
  <li><strong>Control from one place:</strong> lights, AC, TV and plugs from your phone, instead of a remote and an app per brand.</li>
  <li><strong>Things that happen by themselves:</strong> the porch light at sunset, everything off when you leave, an alert if the fridge warms up.</li>
  <li><strong>Talking to your home:</strong> "turn off everything in the living room", "is any light still on?".</li>
</ul>

<h2>What you already have (and probably didn't know)</h2>
<ul>
  <li><strong>Your phone may be a universal remote.</strong> Many Xiaomi, Redmi and POCO phones have an infrared emitter: they control the AC, the TV and the fan that came with a remote. <a href="../phone-as-universal-remote/">Your phone as a universal remote</a>.</li>
  <li><strong>Your TV is probably already connected.</strong> Samsung, LG, Sony, Philips and Android TVs can be controlled over Wi-Fi. <a href="../control-tv-from-phone/">Control your TV from your phone</a>.</li>
  <li><strong>Many cheap smart devices are Tuya inside.</strong> That Wi-Fi plug or bulb from an online store usually works with Smart Life. <a href="../smart-life-wiz-shelly-hue-one-app/">Smart Life, WiZ, Shelly and Hue in one app</a>.</li>
</ul>

<h2>Where to start: three steps</h2>
<ol class="steps">
  <li><strong>Install DoSync</strong> (free, no account) and tap <em>Devices → Search everything on my WiFi</em>. See what shows up by itself.</li>
  <li><strong>Add what has a remote</strong>: the AC and the TV, through the phone's infrared or over Wi-Fi.</li>
  <li><strong>Make one scene and one routine</strong>: "night" that turns everything off, at 11 PM. <a href="../smart-home-scenes-and-routines-explained/">Scenes and routines, explained</a>.</li>
</ol>
<p>That alone covers most of what people want from a smart home. There's a demo home in the app if you want to try it before touching anything. Step by step, with names and your first order: <a href="../getting-started-with-dosync/">your first hour with DoSync</a>.</p>

<h2>If you want to buy something, what's worth it</h2>
<ul>
  <li><strong>Wi-Fi bulbs</strong> (WiZ, Tuya/Smart Life): the cheapest way to start, no hub needed.</li>
  <li><strong>A Wi-Fi plug</strong> (Shelly, Tapo): turns a "dumb" device smart, like a floor lamp or a fan.</li>
  <li><strong>A Broadlink</strong>, if your phone has no infrared: one small box covers every remote in the room. <a href="../broadlink-learn-any-remote/">Broadlink guide</a>.</li>
  <li><strong>Door, motion or temperature sensors</strong>, when you want routines that react: Zigbee (with a USB adapter on the DoSync hub, or Zigbee2MQTT), Shelly BLU or SwitchBot. <a href="../door-motion-temperature-sensors/">Sensors guide</a>.</li>
</ul>
<p>Before buying, type the brand in the app, under "Which brand is it?" on the Devices screen: it tells you whether it works and how it connects.</p>

<h2>When a hub makes sense</h2>
<p>Your phone is the hub as long as it's home. If you want routines to run and alerts to reach you while you're out, leave an <a href="../old-phone-smart-home-hub/">old phone at home as a hub</a>: no server, no monthly fee. And if you already run Home Assistant, DoSync connects to it: <a href="../home-assistant-alternative-on-your-phone/">a Home Assistant alternative on your phone</a>.</p>

<h2>What stays private</h2>
<p>DoSync has no account. Your keys and passwords are stored encrypted on your phone; your devices and history stay in the app's private space, which other apps can't read. Simple commands are understood on the phone itself, offline. Nothing about your home is sent to us.</p>
''',
    },
    'es': {
      'slug': 'domotica-con-el-celular',
      'title': 'Domótica con el celular: cómo empezar sin comprar un hub',
      'short': 'Domótica con el celular: empieza aquí',
      'desc': 'Empieza tu casa inteligente con lo que ya tienes: el celular, el WiFi y los controles remotos del cajón. Qué puedes manejar, qué necesitas y por dónde empezar.',
      'minutes': 3,
      'body': '''
<p class="lead">La domótica suena a hubs, cables y un fin de semana configurando. No tiene por qué. Si tienes un celular Android y WiFi, puedes empezar hoy con lo que ya hay en tu casa, y sumar cosas solo cuando quieras.</p>

<h2>Qué es de verdad la domótica</h2>
<p>Tres cosas, de lo simple a lo avanzado:</p>
<ul>
  <li><strong>Manejar todo desde un lugar:</strong> luces, aire, tele y enchufes desde el celular, en vez de un control y una app por marca.</li>
  <li><strong>Que las cosas pasen solas:</strong> la luz del frente al atardecer, todo apagado al salir, un aviso si se calienta el refrigerador.</li>
  <li><strong>Hablarle a tu casa:</strong> "apaga todo en el living", "¿quedó alguna luz prendida?".</li>
</ul>

<h2>Lo que ya tienes (y quizás no sabías)</h2>
<ul>
  <li><strong>Tu celular puede ser un control remoto universal.</strong> Muchos Xiaomi, Redmi y POCO tienen emisor infrarrojo: manejan el aire, la tele y el ventilador que vinieron con control. <a href="../celular-como-control-remoto-universal/">Tu celular como control remoto universal</a>.</li>
  <li><strong>Tu tele probablemente ya está conectada.</strong> Las Samsung, LG, Sony, Philips y las Android TV se manejan por WiFi. <a href="../controlar-la-tele-desde-el-celular/">Controla la tele desde el celular</a>.</li>
  <li><strong>Muchos aparatos inteligentes baratos son Tuya por dentro.</strong> Ese enchufe o esa lámpara WiFi de Mercado Libre suele funcionar con Smart Life. <a href="../smart-life-wiz-shelly-hue-una-app/">Smart Life, WiZ, Shelly y Hue en una app</a>.</li>
</ul>

<h2>Por dónde empezar: tres pasos</h2>
<ol class="steps">
  <li><strong>Instala DoSync</strong> (gratis, sin cuenta) y toca <em>Aparatos → Buscar todo en mi WiFi</em>. Mira qué aparece solo.</li>
  <li><strong>Agrega lo que tiene control remoto</strong>: el aire y la tele, por el infrarrojo del celular o por WiFi.</li>
  <li><strong>Arma una escena y una rutina</strong>: "noche", que apaga todo, a las 23. <a href="../escenas-y-rutinas-explicado-facil/">Escenas y rutinas, explicado fácil</a>.</li>
</ol>
<p>Con eso ya tienes lo que la mayoría busca en una casa inteligente. La app tiene una casa de demostración si quieres probarla antes de tocar nada. Paso a paso, con los nombres y la primera orden: <a href="../primeros-pasos-con-dosync/">tu primera hora con DoSync</a>.</p>

<h2>Si vas a comprar algo, qué conviene</h2>
<ul>
  <li><strong>Lámparas WiFi</strong> (WiZ, Tuya/Smart Life): la forma más barata de empezar, sin hub.</li>
  <li><strong>Un enchufe WiFi</strong> (Shelly, Tapo): vuelve inteligente un aparato "tonto", como una lámpara de pie o un ventilador.</li>
  <li><strong>Un Broadlink</strong>, si tu celular no tiene infrarrojo: una cajita cubre todos los controles del cuarto. <a href="../broadlink-aprender-cualquier-control/">Guía de Broadlink</a>.</li>
  <li><strong>Sensores de puerta, movimiento o temperatura</strong>, cuando quieras rutinas que reaccionen: Zigbee (con un adaptador USB en el hub DoSync, o Zigbee2MQTT), Shelly BLU o SwitchBot. <a href="../sensores-puerta-movimiento-temperatura/">Guía de sensores</a>.</li>
</ul>
<p>Antes de comprar, escribe la marca en la app, en "¿Qué marca es?" de la pantalla de aparatos: te dice si funciona y cómo se conecta.</p>

<h2>Cuándo conviene un hub</h2>
<p>Tu celular es el hub mientras está en casa. Si quieres que las rutinas corran y los avisos te lleguen cuando sales, deja un <a href="../telefono-viejo-hub-domotica/">teléfono viejo en casa como hub</a>: sin servidor y sin cuota mensual. Y si ya usas Home Assistant, DoSync se conecta: <a href="../alternativa-home-assistant-en-el-telefono/">alternativa a Home Assistant en el teléfono</a>.</p>

<h2>Qué queda privado</h2>
<p>DoSync no tiene cuenta. Tus claves y contraseñas se guardan cifradas en tu teléfono; tus aparatos y el historial quedan en el espacio privado de la app, que las demás apps no pueden leer. Las órdenes simples se entienden en el mismo teléfono, sin internet. Nada de tu casa nos llega.</p>
''',
    },
  },

  # ─── Celular como control remoto universal ──────────────────────────────────
  {
    'key': 'irremote',
    'en': {
      'slug': 'phone-as-universal-remote',
      'title': 'Use your phone as a universal remote: TV, AC, fan and audio by infrared',
      'short': 'Your phone as a universal remote',
      'desc': "If your phone has an infrared emitter, it can replace the remotes for your TV, AC, fan and sound system, and you can control them by voice or with routines.",
      'minutes': 3,
      'body': '''
<p class="lead">Many phones have a small infrared emitter on top, the same kind of light a remote uses. With it, your phone can replace the remotes for the TV, the AC, the fan and the sound system. And unlike a plain remote app, you can also say what you want, or let a routine do it.</p>

<h2>Does my phone have infrared?</h2>
<p>Many do, especially Xiaomi, Redmi and POCO, and some Huawei and Honor. Look for a small dark window on the top edge, or just try: when you add a remote, DoSync tells you if the phone has no emitter. Most Samsung and Pixel phones don't have one; for those, a Broadlink does the same job over Wi-Fi.</p>

<h2>What you can control</h2>
<ul>
  <li><strong>Air conditioners:</strong> 288 models from 111 brands in the code library, with temperature, mode and fan speed. <a href="../control-air-conditioner-from-phone/">AC guide</a>.</li>
  <li><strong>TVs, sound bars, receivers and projectors:</strong> 51 models from 32 brands (Samsung, LG, Sony, TCL, Philips, Noblex, Xiaomi, JBL, Yamaha, Epson and more): on/off, volume, mute and, on many, channels.</li>
  <li><strong>Fans:</strong> a library for 10 brands, and any other one by learning its buttons.</li>
  <li><strong>Anything else with a remote</strong> (lights, heaters, some speakers): as on/off, by learning or pasting the codes.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
  <li>In DoSync: <em>Devices → Add a device</em>, type "remote" and pick the kind (<strong>Any TV with a remote</strong>, <strong>Air conditioners with a remote</strong>, <strong>Fans with a remote</strong>). For anything else, open any of them and change it in the next step.</li>
  <li>Under <em>What is it</em> choose TV, AC, Fan, Light, Audio or Other. Give it a name and a room.</li>
  <li>Under <em>The signal goes out through</em>, pick <strong>This phone</strong>.</li>
  <li>Tap <em>Find brand and model</em>, type the brand and pick it. Point at the device and tap <em>Test</em>; if it doesn't respond, try the next model.</li>
  <li>When it responds, tap <strong>Use</strong> on that model and then <strong>Create</strong>.</li>
  <li>Is your TV a Samsung, LG, Sony or Philips? You can tap the brand directly and then <strong>Create</strong>; test it afterwards from its card.</li>
  <li>Brand not listed? Tap <strong>Create</strong> without picking one (for TV and Audio, leave <strong>Other (learn)</strong> selected). Then open its card under <em>My devices</em>: each button has <strong>Paste</strong> there and, with a Broadlink, <strong>Learn</strong>.</li>
</ol>

<h2>Then, more than a remote</h2>
<ul>
  <li>Say it: <span class="say">turn off the TV</span> <span class="say">bedroom AC to 22</span> <span class="say">lower the TV volume</span></li>
  <li>Put it in scenes: "movie" dims the lights and turns on the TV and the sound bar.</li>
  <li>Routines: the fan off at 2 AM, the AC on when you get home. Whatever sends the signal has to face the device at that moment: a Broadlink, or an old phone as a hub. With your phone in your pocket, the signal won't get there.</li>
</ul>

<h2>Good to know</h2>
<ul>
  <li>Infrared needs line of sight: point the phone at the device, like the original remote.</li>
  <li>It doesn't respond? <a href="../smart-home-troubleshooting/#infrared">What to check</a>.</li>
  <li>The phone's emitter only sends: to <em>learn</em> a button from a remote you need a Broadlink.</li>
  <li>Infrared devices don't report their state. If someone uses the original remote, the app doesn't know.</li>
  <li>Sending from the phone's emitter is tested with a real AC and real TVs.</li>
</ul>
''',
    },
    'es': {
      'slug': 'celular-como-control-remoto-universal',
      'title': 'Usa tu celular como control remoto universal: tele, aire, ventilador y audio por infrarrojo',
      'short': 'Tu celular como control remoto universal',
      'desc': 'Si tu celular tiene emisor infrarrojo, puede reemplazar los controles de la tele, el aire, el ventilador y el equipo de música, y los manejas por voz o con rutinas.',
      'minutes': 3,
      'body': '''
<p class="lead">Muchos celulares tienen arriba un pequeño emisor infrarrojo, la misma luz que usa un control remoto. Con él, tu celular puede reemplazar los controles de la tele, el aire, el ventilador y el equipo de música. Y, a diferencia de una app de control remoto común, también puedes decir lo que quieres, o dejar que una rutina lo haga.</p>

<h2>¿Mi celular tiene infrarrojo?</h2>
<p>Muchos lo tienen, sobre todo Xiaomi, Redmi y POCO, y algunos Huawei y Honor. Busca una ventanita oscura en el borde de arriba, o prueba directamente: al agregar un control, DoSync te avisa si el teléfono no tiene emisor. La mayoría de los Samsung y Pixel no tienen; para esos, un Broadlink hace lo mismo por WiFi.</p>

<h2>Qué puedes manejar</h2>
<ul>
  <li><strong>Aires acondicionados:</strong> 288 modelos de 111 marcas en la biblioteca de códigos, con temperatura, modo y ventilación. <a href="../controlar-aire-acondicionado-desde-el-celular/">Guía del aire</a>.</li>
  <li><strong>Teles, barras de sonido, receptores y proyectores:</strong> 51 modelos de 32 marcas (Samsung, LG, Sony, TCL, Philips, Noblex, Xiaomi, JBL, Yamaha, Epson y más): prender y apagar, volumen, silencio y, en muchos, canales.</li>
  <li><strong>Ventiladores:</strong> biblioteca para 10 marcas, y cualquier otro aprendiendo sus botones.</li>
  <li><strong>Cualquier otra cosa con control</strong> (luces, estufas, algunos parlantes): como prender y apagar, aprendiendo o pegando los códigos.</li>
</ul>

<h2>Paso a paso</h2>
<ol class="steps">
  <li>En DoSync: <em>Aparatos → Agregar un aparato</em>, escribe "control" y elige el tipo (<strong>Cualquier tele con control remoto</strong>, <strong>Aires con control remoto</strong>, <strong>Ventiladores con control remoto</strong>). Para otra cosa, abre cualquiera y cámbialo en el paso siguiente.</li>
  <li>En <em>Qué es</em> elige Tele, Aire, Ventilador, Luz, Audio u Otro. Ponle nombre y lugar.</li>
  <li>En <em>La señal sale por</em>, elige <strong>Este teléfono</strong>.</li>
  <li>Toca <em>Buscar marca y modelo</em>, escribe la marca y elígela. Apunta al aparato y toca <em>Probar</em>; si no responde, prueba el modelo siguiente.</li>
  <li>Cuando responda, toca <strong>Usar</strong> en ese modelo y después <strong>Crear</strong>.</li>
  <li>¿Tu tele es Samsung, LG, Sony o Philips? Puedes tocar la marca directamente y <strong>Crear</strong>; la pruebas después, desde su tarjeta.</li>
  <li>¿No está la marca? Toca <strong>Crear</strong> sin elegir ninguna (en Tele y Audio, deja <strong>Otra (aprender)</strong>). Después abre su tarjeta en <em>Mis aparatos</em>: ahí está <strong>Pegar</strong> en cada botón y, si usas un Broadlink, <strong>Aprender</strong>.</li>
</ol>

<h2>Después, más que un control</h2>
<ul>
  <li>Dilo: <span class="say">apaga la tele</span> <span class="say">aire del cuarto a 22</span> <span class="say">baja el volumen de la tele</span></li>
  <li>Ponlo en escenas: "cine" baja las luces y prende la tele y la barra de sonido.</li>
  <li>Rutinas: el ventilador apagado a las 2, el aire prendido al llegar a casa. Lo que manda la señal tiene que estar frente al aparato a esa hora: un Broadlink, o un teléfono viejo como hub. Con tu teléfono en el bolsillo, la señal no llega.</li>
</ul>

<h2>Bueno saber</h2>
<ul>
  <li>El infrarrojo necesita "ver" el aparato: apunta el celular, como con el control original.</li>
  <li>¿No responde? <a href="../problemas-y-soluciones-casa-inteligente/#infrarrojo">Qué revisar</a>.</li>
  <li>El emisor del celular solo envía: para <em>aprender</em> un botón de un control hace falta un Broadlink.</li>
  <li>Los aparatos por infrarrojo no informan su estado. Si alguien usa el control original, la app no se entera.</li>
  <li>El envío desde el emisor del celular está probado con un aire y teles reales.</li>
</ul>
''',
    },
  },

  # ─── La tele desde el celular ───────────────────────────────────────────────
  {
    'key': 'tv',
    'en': {
      'slug': 'control-tv-from-phone',
      'title': 'Control your TV from your phone: over Wi-Fi or by infrared',
      'short': 'Your TV from your phone',
      'desc': 'Samsung, LG, Sony, Philips, Android TV, Roku and Fire TV over Wi-Fi, and any TV with a remote by infrared. Volume, apps, inputs, typing a search, and turning it on.',
      'minutes': 2,
      'body': '''
<p class="lead">Your TV can be controlled from your phone in two ways: over <strong>Wi-Fi</strong>, if it's a smart TV, or by <strong>infrared</strong>, like its remote. The best setup often uses both.</p>

<h2>Over Wi-Fi: smart TVs</h2>
<p>Samsung, LG, Sony Bravia, Philips, TVs with Android TV or Google TV (TCL, Hisense, Xiaomi, Noblex, BGH and others), Roku, Amazon Fire TV, Chromecast, Vizio and Panasonic up to 2018.</p>
<ol class="steps">
  <li>Turn the TV on and make sure it's on the same Wi-Fi as your phone.</li>
  <li>In DoSync: <em>Devices → <strong>Search everything on my WiFi</strong></em>.</li>
  <li>Samsung and LG show a prompt: accept it with the remote. Philips shows a 4-digit PIN and Android TVs a 6-character code: on the TV's card tap <em>Pair</em> and type it. It's only once.</li>
</ol>
<p>Over Wi-Fi you get more than a remote: volume to an exact number, opening apps, switching sources (HDMI) and, on Samsung, LG, Sony and Android, typing in the TV's search box from your phone.</p>

<h2>Turning it on: where infrared helps</h2>
<p>A TV in standby often stops listening to the network. Samsung can be woken up over Wi-Fi if you turn on <em>Power on with Wi-Fi (WoWLAN)</em> in its network settings. LG can't be turned on over the network from Android. The fix is simple: add an infrared remote for the same TV and use it to turn it on. <a href="../phone-as-universal-remote/">Your phone as a universal remote</a>.</p>

<h2>By infrared: any TV with a remote</h2>
<p>If the TV isn't smart (or isn't on Wi-Fi), add it as <em>Any TV with a remote</em>, pick its brand and tap <strong>Create</strong>: on/off, volume, mute and, on most, channels, from the phone's emitter or a Broadlink.</p>

<h2>Then</h2>
<ul>
  <li>Say it: <span class="say">turn on the TV</span> <span class="say">set the TV volume to 15</span> <span class="say">mute the TV</span></li>
  <li>A "movie" scene: lights down, TV on.</li>
  <li>A "night" routine that turns it off at 1 AM if someone fell asleep watching.</li>
</ul>
<p>An exact volume works over Wi-Fi, on TVs that report theirs. By infrared, say <span class="say">raise the TV volume</span></p>
<p class="note">Tested with real Samsung and Philips TVs, and with infrared TVs. LG, Sony, Android TV and the rest are marked "beta" in the app: if you have one, tell us how it went.</p>
''',
    },
    'es': {
      'slug': 'controlar-la-tele-desde-el-celular',
      'title': 'Controla la tele desde el celular: por WiFi o por infrarrojo',
      'short': 'La tele desde el celular',
      'desc': 'Samsung, LG, Sony, Philips, Android TV, Roku y Fire TV por WiFi, y cualquier tele con control por infrarrojo. Volumen, apps, entradas, escribir en el buscador y prenderla.',
      'minutes': 2,
      'body': '''
<p class="lead">Tu tele se puede manejar desde el celular de dos formas: por <strong>WiFi</strong>, si es una smart TV, o por <strong>infrarrojo</strong>, como su control. Muchas veces lo mejor es usar las dos.</p>

<h2>Por WiFi: las smart TV</h2>
<p>Samsung, LG, Sony Bravia, Philips, las teles con Android TV o Google TV (TCL, Hisense, Xiaomi, Noblex, BGH y otras), Roku, Amazon Fire TV, Chromecast, Vizio y Panasonic hasta 2018.</p>
<ol class="steps">
  <li>Prende la tele y fíjate que esté en el mismo WiFi que tu celular.</li>
  <li>En DoSync: <em>Aparatos → <strong>Buscar todo en mi WiFi</strong></em>.</li>
  <li>Samsung y LG muestran un aviso: acéptalo con su control. Philips muestra un PIN de 4 números y las Android TV un código de 6 caracteres: en la tarjeta de la tele toca <em>Emparejar</em> y escríbelo. Es una sola vez.</li>
</ol>
<p>Por WiFi tienes más que un control: el volumen a un número exacto, abrir apps, cambiar de fuente (HDMI) y, en Samsung, LG, Sony y Android, escribir en el buscador de la tele desde el celular.</p>

<h2>Prenderla: donde ayuda el infrarrojo</h2>
<p>Una tele en espera muchas veces deja de escuchar la red. A las Samsung se las puede despertar por WiFi si activas <em>Encender con Wi-Fi (WoWLAN)</em> en sus ajustes de red. Las LG no se pueden prender por la red desde Android. La solución es simple: agrega también un control infrarrojo de la misma tele y úsalo para prenderla. <a href="../celular-como-control-remoto-universal/">Tu celular como control remoto universal</a>.</p>

<h2>Por infrarrojo: cualquier tele con control</h2>
<p>Si la tele no es smart (o no está en el WiFi), agrégala como <em>Cualquier tele con control remoto</em>, elige su marca y toca <strong>Crear</strong>: prender y apagar, volumen, silencio y, en la mayoría, canales, desde el emisor del celular o un Broadlink.</p>

<h2>Después</h2>
<ul>
  <li>Dilo: <span class="say">prende la tele</span> <span class="say">volumen de la tele en 15</span> <span class="say">silencia la tele</span></li>
  <li>Una escena "cine": luces bajas, tele prendida.</li>
  <li>Una rutina "noche" que la apaga a la 1, por si alguien se durmió mirando.</li>
</ul>
<p>El volumen exacto funciona por WiFi, en las teles que informan el suyo. Por infrarrojo, di <span class="say">sube el volumen de la tele</span></p>
<p class="note">Probado con teles Samsung y Philips reales, y con teles por infrarrojo. LG, Sony, Android TV y el resto figuran como "beta" en la app: si tienes una, cuéntanos cómo te fue.</p>
''',
    },
  },

  # ─── Broadlink ──────────────────────────────────────────────────────────────
  {
    'key': 'broadlink',
    'en': {
      'slug': 'broadlink-learn-any-remote',
      'title': 'Broadlink: control every remote in the room over Wi-Fi, without its app',
      'short': 'Broadlink: every remote over Wi-Fi',
      'desc': "No infrared on your phone? A Broadlink RM covers the TV, the AC and the fan from anywhere in the house, learns buttons from the original remote, and works with DoSync without its app.",
      'minutes': 2,
      'body': '''
<p class="lead">A Broadlink RM (RM4 mini, RM4 pro and similar) is a small box that sends infrared over Wi-Fi (and, the Pro models, radio for gates and blinds). It's the answer when your phone has no emitter, when you want to control a device from another room, or when you want to teach it buttons from a remote that isn't in any library.</p>

<h2>Why a Broadlink</h2>
<ul>
  <li><strong>Any Android phone:</strong> Samsung, Pixel and the rest don't need infrared of their own.</li>
  <li><strong>From anywhere:</strong> the box sits in the room; you control from the couch, another room or, with a hub, from outside.</li>
  <li><strong>It learns:</strong> point the original remote at it and press a button, and DoSync stores that code.</li>
  <li><strong>Routines that never miss:</strong> it doesn't depend on where you point your phone.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
  <li>Connect the Broadlink to your Wi-Fi once with Broadlink's own app. After that you don't need it.</li>
  <li>In DoSync: <em>Devices → Search everything on my WiFi</em>. The Broadlink shows up as an infrared emitter.</li>
  <li>Add a remote (<em>Any TV with a remote</em>, <em>Air conditioners with a remote</em>…) and under <em>The signal goes out through</em> pick the Broadlink.</li>
  <li>Tap <em>Find brand and model</em>, type the brand and tap <em>Test</em>. When it responds, tap <strong>Use</strong> and <strong>Create</strong>. Not listed? Tap <strong>Create</strong> without picking a brand and teach it the buttons (below).</li>
</ol>

<h2>Learning a remote</h2>
<p>Create the remote and open its card under <em>My devices</em>. Each button has <strong>Learn</strong>: tap it, point the original remote at the Broadlink and press that button. You can teach: on, off, volume, mute and channels for TVs; on, off, volume and mute for audio; on, off and each temperature for ACs; on and off for anything else. If you already have codes (Pronto or Broadlink format), use <strong>Paste</strong> instead.</p>
<h2>Radio remotes: gates and blinds</h2>
<p>Many gates, garage doors, blinds and awnings use a radio remote (433 or 315 MHz), not infrared. A Broadlink with radio (RM Pro, RM4 Pro) learns those too:</p>
<ol class="steps">
  <li>In <em>Add infrared remote</em>, choose <em>Gate</em> or <em>Blind</em> and, under <em>The signal goes out through</em>, the Broadlink.</li>
  <li>On its card, tap <strong>Learn</strong> next to <em>Open</em>, and <strong>hold</strong> the remote's button close to the Broadlink until it says it found it. Then let go and press it once more. Do the same with <em>Close</em>.</li>
  <li>Tap <strong>Test</strong>.</li>
</ol>
<ul>
  <li>The same <strong>Learn</strong> button works for infrared and radio: you don't have to choose.</li>
  <li>If your remote has a single button that opens and closes, the app notices: "open" and "close" toggle, and a gate shows one button, <em>Operate</em>.</li>
  <li>Opening a gate always asks to confirm, as with any gate.</li>
  <li>Some remotes change their code on every press (rolling code), common in modern gates and cars. Those can't be copied: the app tells you when it looks like one.</li>
</ul>

<h2>Good to know</h2>
<ul>
  <li>Place it where it "sees" the devices: infrared bounces off walls a little, but not through them.</li>
  <li>One Broadlink per room is usually enough.</li>
  <li>Another option with no phone emitter: a Tasmota-IR board over Wi-Fi, also supported.</li>
</ul>
<p class="note">Broadlink is marked "beta" in the app. If you use one, tell us how it went: <a href="mailto:rgiuliani@dosync.dev">rgiuliani@dosync.dev</a>.</p>
''',
    },
    'es': {
      'slug': 'broadlink-aprender-cualquier-control',
      'title': 'Broadlink: maneja todos los controles del cuarto por WiFi, sin su app',
      'short': 'Broadlink: todos los controles por WiFi',
      'desc': '¿Tu celular no tiene infrarrojo? Un Broadlink RM cubre la tele, el aire y el ventilador desde cualquier parte de la casa, aprende botones del control original y funciona con DoSync sin su app.',
      'minutes': 2,
      'body': '''
<p class="lead">Un Broadlink RM (RM4 mini, RM4 pro y similares) es una cajita que manda infrarrojo por WiFi (y los Pro, también radio para portones y persianas). Es la respuesta cuando tu celular no tiene emisor, cuando quieres manejar un aparato desde otro cuarto, o cuando quieres enseñarle botones de un control que no está en ninguna biblioteca.</p>

<h2>Por qué un Broadlink</h2>
<ul>
  <li><strong>Cualquier Android:</strong> Samsung, Pixel y los demás no necesitan infrarrojo propio.</li>
  <li><strong>Desde donde sea:</strong> la cajita queda en el cuarto; manejas desde el sillón, otro cuarto o, con un hub, desde afuera.</li>
  <li><strong>Aprende:</strong> apuntas el control original, aprietas un botón, y DoSync guarda ese código.</li>
  <li><strong>Rutinas que no fallan:</strong> no dependen de adónde apuntes el celular.</li>
</ul>

<h2>Paso a paso</h2>
<ol class="steps">
  <li>Conecta el Broadlink a tu WiFi una vez con la app de Broadlink. Después ya no la necesitas.</li>
  <li>En DoSync: <em>Aparatos → Buscar todo en mi WiFi</em>. El Broadlink aparece como emisor infrarrojo.</li>
  <li>Agrega un control (<em>Cualquier tele con control remoto</em>, <em>Aires con control remoto</em>…) y en <em>La señal sale por</em> elige el Broadlink.</li>
  <li>Toca <em>Buscar marca y modelo</em>, escribe la marca y toca <em>Probar</em>. Cuando responda, toca <strong>Usar</strong> y <strong>Crear</strong>. ¿No está? Toca <strong>Crear</strong> sin elegir marca y enséñale los botones (abajo).</li>
</ol>

<h2>Aprender un control</h2>
<p>Crea el control y abre su tarjeta en <em>Mis aparatos</em>. Cada botón tiene <strong>Aprender</strong>: lo tocas, apuntas el control original al Broadlink y aprietas ese botón. Se pueden enseñar: prender, apagar, volumen, silencio y canales en las teles; prender, apagar, volumen y silencio en el audio; prender, apagar y cada temperatura en los aires; prender y apagar en todo lo demás. Si ya tienes los códigos (en formato Pronto o Broadlink), usa <strong>Pegar</strong>.</p>
<h2>Controles de radio: portones y persianas</h2>
<p>Muchos portones, garajes, persianas y toldos usan un control de radio (433 o 315 MHz), no infrarrojo. Un Broadlink con radio (RM Pro, RM4 Pro) también los aprende:</p>
<ol class="steps">
  <li>En <em>Agregar control infrarrojo</em>, elige <em>Portón</em> o <em>Persiana</em> y, en <em>La señal sale por</em>, el Broadlink.</li>
  <li>En su tarjeta, toca <strong>Aprender</strong> al lado de <em>Abrir</em> y <strong>mantén apretado</strong> el botón del control cerca del Broadlink hasta que diga que lo encontró. Después suéltalo y apriétalo una vez más. Lo mismo con <em>Cerrar</em>.</li>
  <li>Toca <strong>Probar</strong>.</li>
</ol>
<ul>
  <li>El mismo botón <strong>Aprender</strong> sirve para infrarrojo y para radio: no hace falta elegir.</li>
  <li>Si tu control tiene un solo botón que abre y cierra, la app se da cuenta: "abrir" y "cerrar" alternan, y un portón muestra un solo botón, <em>Accionar</em>.</li>
  <li>Abrir un portón siempre pide confirmación, como cualquier portón.</li>
  <li>Algunos controles cambian el código en cada apretada (código variable o rolling code), algo común en portones modernos y autos. Esos no se pueden copiar: la app te avisa cuando parece uno así.</li>
</ul>

<h2>Bueno saber</h2>
<ul>
  <li>Ubícalo donde "vea" los aparatos: el infrarrojo rebota un poco en las paredes, pero no las atraviesa.</li>
  <li>Con un Broadlink por cuarto suele alcanzar.</li>
  <li>Otra opción sin emisor en el celular: una placa con Tasmota-IR por WiFi, también compatible.</li>
</ul>
<p class="note">Broadlink figura como "beta" en la app. Si usas una, cuéntanos cómo te fue: <a href="mailto:rgiuliani@dosync.dev">rgiuliani@dosync.dev</a>.</p>
''',
    },
  },
]
