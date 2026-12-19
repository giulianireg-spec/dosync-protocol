"""Text of the dosync.dev guides, in English and Spanish.

Each guide has its counterpart in the other language (same key). Each body is the page's HTML;
build.py wraps it. Rule: only what the app does today, and say what is tested with real devices
and what only against simulators (COBERTURA.md in dosync-adapters).
"""

COVERAGE = 'https://github.com/giulianireg-spec/dosync-adapters/blob/main/COBERTURA.md'
HUB_GUIDE_EN = 'https://github.com/giulianireg-spec/dosync-app-beta/blob/main/hub/README.md'
HUB_GUIDE_ES = 'https://github.com/giulianireg-spec/dosync-app-beta/blob/main/hub/LEEME.md'

GUIDES = [
  # ─── 1. Un teléfono viejo como hub ──────────────────────────────────────────
  {
    'key': 'hub',
    'en': {
      'slug': 'old-phone-smart-home-hub',
      'title': 'Turn an old Android phone into your smart home hub',
      'short': 'An old phone as your hub',
      'desc': 'Give the phone in your drawer a second life: plugged in at home, it controls your lights, AC and plugs while you are away. No extra hardware, no server.',
      'minutes': 4,
      'body': f'''
<p class="lead">That phone in the drawer has Wi-Fi, Bluetooth, often an infrared emitter and its own battery. Plugged in at home, it can run your smart home while you're out, and your everyday phone controls it from anywhere.</p>

<h2>What a hub does</h2>
<p>With DoSync, your phone is already the hub: it talks to your devices directly over your Wi-Fi. The catch is that when you leave home with it, the routines and the devices that only answer on your network go with you. A hub is a device that <strong>stays home</strong> and does that job all the time.</p>
<ul>
  <li>Routines run on time even when your phone is out.</li>
  <li>You control your home from outside through an encrypted relay: nobody in the middle can read your commands.</li>
  <li>Several phones (yours, your partner's) share the same devices.</li>
</ul>

<h2>Why an old phone and not a Raspberry Pi</h2>
<ul>
  <li><strong>You don't buy anything.</strong> You use a phone you already have.</li>
  <li><strong>It installs like any app.</strong> No terminal, no commands.</li>
  <li><strong>It has more hardware.</strong> Wi-Fi, Bluetooth and, in many phones (lots of Xiaomi models, for example), an infrared emitter for air conditioners and TVs.</li>
  <li><strong>It has its own battery,</strong> so a short power cut doesn't take it down (as long as your router has power too).</li>
</ul>

<h2>What you need</h2>
<ul>
  <li>A phone with <strong>Android 8 or newer</strong>. A cracked screen or a tired battery is fine: it will always be plugged in.</li>
  <li>Its charger, in an outlet where the Wi-Fi is good.</li>
  <li>Your home Wi-Fi. No SIM card needed.</li>
</ul>
<p class="note">If the phone still has your personal stuff, factory reset it first and use it only as a hub.</p>

<h2>Step by step</h2>
<ol class="steps">
  <li><strong>Install DoSync on the old phone</strong> from Google Play (or the APK from GitHub, which doesn't need a Google account).</li>
  <li><strong>Turn on hub mode:</strong> Settings → DoSync hub → This phone as a hub → <em>Use as hub</em>. Allow notifications, and set DoSync to <em>Unrestricted</em> in the battery settings the app opens. Otherwise Android may put the hub to sleep.</li>
  <li><strong>Link your everyday phone:</strong> the old phone asks whether it's an owner's or a member's. Choose <em>Owner</em> for yours: an owner decides what the hub controls and can open locks and gates. Then, on the same Wi-Fi, point its camera at the QR code on the old phone, or type the 16-character code in Settings → DoSync hub → Link a hub. The code works once, for 10 minutes.</li>
  <li><strong>Hand your devices over:</strong> on your everyday phone, Settings → DoSync hub → <em>Choose which devices the hub controls</em>. The devices on your network that you hand over can be controlled from outside; the ones from an online account (SmartThings, LG ThinQ…) already could. Android TV, Fire TV and Bosch devices can't be handed over: they stay on the phone.</li>
  <li><strong>Someone else at home?</strong> Tap <em>Link another phone</em> on the old phone and choose <em>Member</em>: they use the devices, and need your permission to open a lock or a gate.</li>
  <li><strong>Devices added on the old phone itself?</strong> Share them from there with <em>Share this phone's devices</em>, and every linked phone sees them.</li>
</ol>

<p>Some brands (Xiaomi, Samsung, Huawei, OPPO, vivo, Motorola) need one more battery permission so the hub isn't killed. The full guide lists each one: <a href="{HUB_GUIDE_EN}">DoSync hub guide on GitHub</a>.</p>

<h2>Good to know</h2>
<ul>
  <li>It works on recent Android versions too: testers run it as a hub on Android 17 and as the second phone on LineageOS.</li>
  <li>Leave it plugged in. If the phone can limit charging to 80%, turn that on: it's kinder to the battery.</li>
  <li>It stops answering or the phone doesn't find it? <a href="../smart-home-troubleshooting/#hub">What to check</a>.</li>
  <li>To stop, tap <em>Stop using as hub</em>. You can keep the linked phones for later or erase everything.</li>
</ul>
''',
    },
    'es': {
      'slug': 'telefono-viejo-hub-domotica',
      'title': 'Convierte un Android viejo en el hub de tu casa inteligente',
      'short': 'Un teléfono viejo como hub',
      'desc': 'Dale una segunda vida al teléfono del cajón: enchufado en casa, maneja tus luces, el aire y los enchufes aunque no estés. Sin comprar nada y sin servidor.',
      'minutes': 4,
      'body': f'''
<p class="lead">Ese teléfono que quedó en un cajón tiene WiFi, Bluetooth, muchas veces un emisor infrarrojo y su propia batería. Enchufado en casa, puede manejar tu casa inteligente mientras estás afuera, y lo manejas desde tu teléfono de siempre, desde donde estés.</p>

<h2>Qué hace un hub</h2>
<p>Con DoSync, tu teléfono ya es el hub: habla directo con tus aparatos por el WiFi. El problema es que, cuando sales con él, se van con él las rutinas y los aparatos que solo responden dentro de tu red. Un hub es un equipo que <strong>queda en casa</strong> y hace ese trabajo todo el tiempo.</p>
<ul>
  <li>Las rutinas corren a horario aunque tu teléfono esté afuera.</li>
  <li>Manejas tu casa desde afuera por un relevo cifrado: nadie en el medio puede leer tus órdenes.</li>
  <li>Varios teléfonos (el tuyo, el de tu pareja) comparten los mismos aparatos.</li>
</ul>

<h2>Por qué un teléfono viejo y no una Raspberry Pi</h2>
<ul>
  <li><strong>No compras nada.</strong> Usas un teléfono que ya tienes.</li>
  <li><strong>Se instala como cualquier app.</strong> Sin terminal y sin comandos.</li>
  <li><strong>Tiene más hardware.</strong> WiFi, Bluetooth y, en muchos teléfonos (bastantes Xiaomi, por ejemplo), un emisor infrarrojo para aires y teles.</li>
  <li><strong>Tiene su propia batería:</strong> un corte de luz corto no lo apaga (si el router también tiene luz).</li>
</ul>

<h2>Qué necesitas</h2>
<ul>
  <li>Un teléfono con <strong>Android 8 o más nuevo</strong>. Si tiene la pantalla rota o la batería gastada, no importa: va a estar siempre enchufado.</li>
  <li>Su cargador, en un enchufe donde el WiFi llegue bien.</li>
  <li>El WiFi de tu casa. No hace falta chip.</li>
</ul>
<p class="note">Si el teléfono todavía tiene tus cosas personales, restablécelo de fábrica antes y úsalo solo como hub.</p>

<h2>Paso a paso</h2>
<ol class="steps">
  <li><strong>Instala DoSync en el teléfono viejo</strong> desde Google Play (o el APK de GitHub, que no necesita cuenta de Google).</li>
  <li><strong>Activa el modo hub:</strong> Ajustes → Hub DoSync → Este teléfono como hub → <em>Usar como hub</em>. Permite las notificaciones y pon DoSync en <em>Sin restricciones</em> en los ajustes de batería que abre la app. Si no, Android puede dormir el hub.</li>
  <li><strong>Vincula tu teléfono de siempre:</strong> el teléfono viejo te pregunta si es de un dueño o de un miembro. Elige <em>Dueño</em> para el tuyo: el dueño decide qué maneja el hub y puede abrir cerraduras y portones. Después, en el mismo WiFi, apunta la cámara al QR del teléfono viejo, o escribe el código de 16 caracteres en Ajustes → Hub DoSync → Vincular un hub. El código sirve una vez, por 10 minutos.</li>
  <li><strong>Pásale tus aparatos:</strong> en tu teléfono de siempre, Ajustes → Hub DoSync → <em>Elegir qué aparatos maneja el hub</em>. Los aparatos de tu red que le pases se pueden manejar desde afuera; los de una cuenta de internet (SmartThings, LG ThinQ…) ya se podían. Las teles con Android TV, los Fire TV y Bosch no se pueden pasar: quedan en el teléfono.</li>
  <li><strong>¿Alguien más en casa?</strong> Toca <em>Vincular otro teléfono</em> en el teléfono viejo y elige <em>Miembro</em>: usa los aparatos, y necesita tu permiso para abrir una cerradura o un portón.</li>
  <li><strong>¿Agregaste aparatos en el mismo teléfono viejo?</strong> Compártelos desde ahí con <em>Compartir aparatos de este teléfono</em>, y los ven todos los teléfonos vinculados.</li>
</ol>

<p>Algunas marcas (Xiaomi, Samsung, Huawei, OPPO, vivo, Motorola) necesitan un permiso de batería más para que no cierren el hub. La guía completa los detalla uno por uno: <a href="{HUB_GUIDE_ES}">guía del hub DoSync en GitHub</a>.</p>

<h2>Bueno saber</h2>
<ul>
  <li>Anda también en versiones nuevas de Android: hay testers que lo usan como hub en Android 17 y como segundo teléfono en LineageOS.</li>
  <li>Déjalo enchufado. Si el teléfono puede cargar solo hasta el 80 %, actívalo: cuida la batería.</li>
  <li>¿Deja de responder o el teléfono no lo encuentra? <a href="../problemas-y-soluciones-casa-inteligente/#hub">Qué revisar</a>.</li>
  <li>Para dejar de usarlo, toca <em>Dejar de usar como hub</em>. Puedes guardar los teléfonos vinculados para más adelante o borrar todo.</li>
</ul>
''',
    },
  },

  # ─── 2. Alternativa a Home Assistant en el teléfono ─────────────────────────
  {
    'key': 'ha',
    'en': {
      'slug': 'home-assistant-alternative-on-your-phone',
      'title': 'A Home Assistant alternative that runs on your phone',
      'short': 'A Home Assistant alternative, no server',
      'desc': 'Home Assistant is great if you want a server. If you just want to control your lights, AC and plugs in plain words, your phone can be the hub.',
      'minutes': 2,
      'body': f'''
<p class="lead">Home Assistant is one of the best things that happened to smart homes. It also asks for a server that's always on, updates, and an afternoon of YAML. If what you want is to control your lights, AC and plugs from one app, there's a simpler way: let your phone be the hub.</p>

<h2>Two different approaches</h2>
<div class="compare">
  <div class="card"><h3>Home Assistant</h3><ul>
    <li>A Raspberry Pi, mini PC or NAS always on</li>
    <li>Thousands of integrations</li>
    <li>Dashboards and automations as detailed as you want</li>
    <li>You maintain it: updates, backups, breaking changes</li>
  </ul></div>
  <div class="card"><h3>DoSync</h3><ul>
    <li>An Android app: the phone is the hub</li>
    <li>Fewer integrations, the most common brands</li>
    <li>You type or say what you want: "turn off all the lights and lock the doors"</li>
    <li>Nothing to maintain; it updates from Google Play</li>
  </ul></div>
</div>

<h2>When DoSync is enough</h2>
<ul>
  <li>Your devices are mostly Wi-Fi: Smart Life / Tuya, WiZ, TP-Link, Shelly, Philips Hue, Samsung, LG and Philips TVs, Chromecast, Sonos…</li>
  <li>You have an air conditioner or TV with a remote and a phone with an infrared emitter (or a Broadlink).</li>
  <li>You want scenes ("night") and routines ("at 11 PM", "when I get home") without writing code.</li>
  <li>You'd rather not run a server at home.</li>
</ul>

<h2>When Home Assistant is the better choice</h2>
<ul>
  <li>You use Zigbee or Z-Wave sticks, or rare devices with community integrations.</li>
  <li>You want dashboards, energy graphs and complex automations with many conditions.</li>
  <li>You enjoy tinkering: that's half the fun of Home Assistant.</li>
</ul>
<p>They're not enemies either: DoSync can connect to your Home Assistant and control what's in it in plain words. <a href="../connect-home-assistant-to-dosync/">How to connect Home Assistant, step by step</a>.</p>

<h2>"But a phone leaves the house"</h2>
<p>True: that's why DoSync has an optional hub. An old Android phone left at home, plugged in, runs the routines and answers from outside through an encrypted relay. No server to install: <a href="../old-phone-smart-home-hub/">turn an old phone into your hub</a>. If you do have a Raspberry Pi, <a href="../dosync-hub-raspberry-pi/">the same hub installs there with one command</a>.</p>

<h2>Honest note</h2>
<p>DoSync is younger and smaller than Home Assistant. What's tested with real devices and what only against simulators is listed openly: <a href="{COVERAGE}">coverage by brand</a>. There's a demo home in the app if you want to try it without any device.</p>
''',
    },
    'es': {
      'slug': 'alternativa-home-assistant-en-el-telefono',
      'title': 'Una alternativa a Home Assistant que corre en tu teléfono',
      'short': 'Alternativa a Home Assistant, sin servidor',
      'desc': 'Home Assistant es ideal si quieres un servidor. Si solo quieres manejar luces, aires y enchufes diciendo lo que quieres, tu teléfono puede ser el hub.',
      'minutes': 2,
      'body': f'''
<p class="lead">Home Assistant es de lo mejor que le pasó a la casa inteligente. También pide un servidor siempre prendido, actualizaciones y una tarde de YAML. Si lo que quieres es manejar luces, aires y enchufes desde una sola app, hay un camino más simple: que tu teléfono sea el hub.</p>

<h2>Dos enfoques distintos</h2>
<div class="compare">
  <div class="card"><h3>Home Assistant</h3><ul>
    <li>Una Raspberry Pi, una mini PC o un NAS siempre prendidos</li>
    <li>Miles de integraciones</li>
    <li>Paneles y automatizaciones tan detallados como quieras</li>
    <li>Lo mantienes tú: actualizaciones, respaldos, cambios que rompen cosas</li>
  </ul></div>
  <div class="card"><h3>DoSync</h3><ul>
    <li>Una app de Android: el teléfono es el hub</li>
    <li>Menos integraciones, las marcas más comunes</li>
    <li>Escribes o dices lo que quieres: "apaga todas las luces y cierra las cerraduras"</li>
    <li>Nada que mantener; se actualiza desde Google Play</li>
  </ul></div>
</div>

<h2>Cuándo te alcanza con DoSync</h2>
<ul>
  <li>Tus aparatos son sobre todo WiFi: Smart Life / Tuya, WiZ, TP-Link, Shelly, Philips Hue, teles Samsung, LG y Philips, Chromecast, Sonos…</li>
  <li>Tienes un aire o una tele con control remoto y un teléfono con emisor infrarrojo (o un Broadlink).</li>
  <li>Quieres escenas ("noche") y rutinas ("a las 23", "al llegar a casa") sin escribir código.</li>
  <li>Prefieres no tener un servidor en casa.</li>
</ul>

<h2>Cuándo te conviene Home Assistant</h2>
<ul>
  <li>Usas antenas Zigbee o Z-Wave, o aparatos raros con integraciones de la comunidad.</li>
  <li>Quieres paneles, gráficos de consumo y automatizaciones complejas con muchas condiciones.</li>
  <li>Te gusta trastear: es la mitad de la gracia de Home Assistant.</li>
</ul>
<p>Tampoco son enemigos: DoSync se puede conectar a tu Home Assistant y manejar lo que tienes ahí diciendo lo que quieres. <a href="../conectar-home-assistant-a-dosync/">Cómo conectar Home Assistant, paso a paso</a>.</p>

<h2>"Pero el teléfono sale de casa"</h2>
<p>Cierto: por eso DoSync tiene un hub opcional. Un Android viejo que queda en casa, enchufado, corre las rutinas y responde desde afuera por un relevo cifrado. Sin instalar un servidor: <a href="../telefono-viejo-hub-domotica/">convierte un teléfono viejo en tu hub</a>. Si tienes una Raspberry Pi, <a href="../hub-dosync-raspberry-pi/">el mismo hub se instala ahí con un comando</a>.</p>

<h2>Nota honesta</h2>
<p>DoSync es más nuevo y más chico que Home Assistant. Qué está probado con aparatos reales y qué solo contra simuladores está publicado: <a href="{COVERAGE}">cobertura por marca</a>. La app tiene una casa de demostración para probarla sin ningún aparato.</p>
''',
    },
  },

  # ─── 3. El aire acondicionado desde el teléfono ─────────────────────────────
  {
    'key': 'ac',
    'en': {
      'slug': 'control-air-conditioner-from-phone',
      'title': 'Control your air conditioner from your phone, with no extra hardware',
      'short': 'Your AC from your phone (infrared)',
      'desc': "If your phone has an infrared emitter, it's already a remote for your AC: 288 models from 111 brands, and you can say \"set the bedroom AC to 22\".",
      'minutes': 2,
      'body': f'''
<p class="lead">Lost the AC remote, or tired of looking for it? If your phone has an infrared emitter, it already is the remote. And unlike a remote app, you can also just say "set the bedroom AC to 22" or put it in a routine.</p>

<h2>Does my phone have infrared?</h2>
<p>Many do, especially Xiaomi, Redmi and POCO, and some Huawei and Honor models. A quick way to know: look for a small dark window on the top edge of the phone, or add the AC in DoSync. If there's no emitter, the app tells you.</p>
<p>No emitter? A <strong>Broadlink</strong> (a small Wi-Fi infrared box) does the same job, and it also covers air conditioners in other rooms.</p>

<h2>Step by step</h2>
<ol class="steps">
  <li>Install DoSync from Google Play.</li>
  <li>Go to <em>Devices → Add a device</em> and type "air". Choose <strong>Air conditioners with a remote</strong>.</li>
  <li>Give it a name and a room ("Bedroom AC", "Bedroom"). Under <em>The signal goes out through</em>, pick <strong>This phone</strong> (or your Broadlink).</li>
  <li>Tap <em>Find brand and model</em> and type your brand: the list doesn't show them all at first. The library has <strong>288 air conditioners from 111 brands</strong>.</li>
  <li>Point the phone at the AC and tap <em>Test</em>: it turns on in cool mode at 24°. If it doesn't respond, try the next model. When it does, tap <strong>Use</strong> and then <strong>Create</strong>.</li>
</ol>
<p class="note">Brand not listed? Many brands use another brand's remote: Midea, Carrier and Gree codes work on lots of them (Surrey and BGH, for example).</p>

<h2>What you can do then</h2>
<ul>
  <li>Tap the card to open its controls: temperature with + and −, mode (cool, heat, dry, fan, auto) and fan speed.</li>
  <li>Say or type it: <span class="say">set the bedroom AC to 22</span> <span class="say">turn off the AC</span></li>
  <li>Routines: turn it on at 7 PM on weekdays, or when you get home (with a Broadlink, or a phone left pointing at the AC).</li>
</ul>

<h2>Good to know</h2>
<ul>
  <li>Infrared needs line of sight, like the original remote: the phone has to point at the AC.</li>
  <li>An infrared AC doesn't tell the phone its state. If someone uses the original remote, the app doesn't know.</li>
  <li>To control it from outside, or with routines while you're out, leave an <a href="../old-phone-smart-home-hub/">old phone with infrared as a hub</a> in front of the AC.</li>
  <li>Wi-Fi ACs (Daikin, Gree, LG ThinQ, Samsung SmartThings and more) are added directly, without infrared.</li>
</ul>
''',
    },
    'es': {
      'slug': 'controlar-aire-acondicionado-desde-el-celular',
      'title': 'Maneja tu aire acondicionado desde el celular, sin comprar nada',
      'short': 'El aire desde el celular (infrarrojo)',
      'desc': 'Si tu teléfono tiene emisor infrarrojo, ya es el control de tu aire: 288 modelos de 111 marcas, y puedes decir "pon el aire del cuarto en 22".',
      'minutes': 2,
      'body': f'''
<p class="lead">¿Perdiste el control del aire, o te cansaste de buscarlo? Si tu teléfono tiene emisor infrarrojo, ya es el control. Y, a diferencia de una app de control remoto, también puedes decir "pon el aire del cuarto en 22" o ponerlo en una rutina.</p>

<h2>¿Mi teléfono tiene infrarrojo?</h2>
<p>Muchos lo tienen, sobre todo Xiaomi, Redmi y POCO, y algunos Huawei y Honor. Una forma rápida de saberlo: busca una ventanita oscura en el borde de arriba del teléfono, o agrega el aire en DoSync. Si no hay emisor, la app te avisa.</p>
<p>¿No tiene? Un <strong>Broadlink</strong> (una cajita infrarroja por WiFi) hace lo mismo, y además llega a los aires de otros cuartos.</p>

<h2>Paso a paso</h2>
<ol class="steps">
  <li>Instala DoSync desde Google Play.</li>
  <li>Ve a <em>Aparatos → Agregar un aparato</em> y escribe "aire". Elige <strong>Aires con control remoto</strong>.</li>
  <li>Ponle nombre y lugar ("Aire cuarto", "Cuarto"). En <em>La señal sale por</em>, elige <strong>Este teléfono</strong> (o tu Broadlink).</li>
  <li>Toca <em>Buscar marca y modelo</em> y escribe tu marca: la lista solo muestra las primeras. La biblioteca tiene <strong>288 aires de 111 marcas</strong>.</li>
  <li>Apunta el teléfono al aire y toca <em>Probar</em>: se prende en frío a 24°. Si no responde, prueba el modelo siguiente. Cuando responda, toca <strong>Usar</strong> y después <strong>Crear</strong>.</li>
</ol>
<p class="note">¿No está tu marca? Muchas marcas usan el control de otra: los códigos de Midea, Carrier y Gree funcionan en un montón (Surrey y BGH, por ejemplo).</p>

<h2>Qué puedes hacer después</h2>
<ul>
  <li>Toca la tarjeta para abrir los controles: la temperatura con + y −, el modo (frío, calor, seco, ventilación, automático) y el ventilador.</li>
  <li>Dilo o escríbelo: <span class="say">pon el aire del cuarto en 22</span> <span class="say">apaga el aire</span></li>
  <li>Rutinas: que se prenda a las 19 de lunes a viernes, o al llegar a casa (con un Broadlink, o un teléfono que quede apuntando al aire).</li>
</ul>

<h2>Bueno saber</h2>
<ul>
  <li>El infrarrojo necesita "ver" el aire, igual que el control original: el teléfono tiene que apuntarle.</li>
  <li>Un aire por infrarrojo no le cuenta su estado al teléfono. Si alguien usa el control original, la app no se entera.</li>
  <li>Para manejarlo desde afuera, o con rutinas mientras no estás, deja un <a href="../telefono-viejo-hub-domotica/">teléfono viejo con infrarrojo como hub</a> frente al aire.</li>
  <li>Los aires con WiFi (Daikin, Gree, LG ThinQ, Samsung SmartThings y más) se agregan directo, sin infrarrojo.</li>
</ul>
''',
    },
  },

  # ─── 4. Smart Life, WiZ, Shelly y Hue en una app ────────────────────────────
  {
    'key': 'brands',
    'en': {
      'slug': 'smart-life-wiz-shelly-hue-one-app',
      'title': 'Smart Life, WiZ, Shelly and Hue in one app, with no hub to buy',
      'short': 'Smart Life, WiZ, Shelly and Hue in one app',
      'desc': 'Four brands, four apps? DoSync puts them together on one screen and lets you control them in plain words. How to add each one.',
      'minutes': 2,
      'body': f'''
<p class="lead">Smart Life for the plugs, WiZ for the bulbs, Shelly behind the switch, Hue in the living room: four apps to turn off the lights before bed. DoSync puts them on one screen, and one sentence reaches all of them: <span class="say">turn off all the lights</span></p>

<h2>Start here: search your Wi-Fi</h2>
<p>Install DoSync and go to <em>Devices → Search everything on my WiFi</em>. Many devices show up on their own (WiZ, Shelly, TP-Link, Hue bridges, TVs, Chromecast, Sonos…). For the rest, below is how to add each brand.</p>

<h2>Smart Life / Tuya</h2>
<p>The most common brand in cheap smart devices, sold under hundreds of names. Tuya doesn't let apps read your devices without a key, so it takes four free steps on the Tuya website, once:</p>
<ol class="steps">
  <li>At <strong>platform.tuya.com</strong>, create an account (a separate one, not your Smart Life account).</li>
  <li>Cloud → Development → <em>Create Cloud Project</em>, with "Smart Home" as industry and development method.</li>
  <li>Inside the project: Devices → Link App Account, and scan the QR code with the Smart Life app.</li>
  <li>Copy the Access ID and Access Secret into DoSync: <em>Settings → Accounts → Smart Life / Tuya</em>.</li>
</ol>
<p>The app walks you through it. After that, DoSync controls them over your Wi-Fi without the cloud when it can. If one device doesn't show up, add it by its ID (in Smart Life: the device → ✎ → Device information).</p>

<h2>WiZ</h2>
<p>The easiest: they appear when you search your Wi-Fi. No account needed.</p>

<h2>Shelly</h2>
<p>They also appear when you search your Wi-Fi. If one doesn't, add it by its IP (you'll find it in the Shelly app or your router).</p>

<h2>Philips Hue</h2>
<p>With the Hue bridge on your network, search your Wi-Fi; when the bridge shows up, press its round button and tap <em>Pair</em>.</p>

<h2>Then: talk to all of them at once</h2>
<ul>
  <li>Rooms: put each device in its room, and <span class="say">turn off everything in the living room</span> works whatever the brand.</li>
  <li>Scenes: "night" turns off the Hue, the WiZ and the Smart Life plug together.</li>
  <li>Routines: at 11 PM, or when you get home.</li>
</ul>

<h2>Honest note</h2>
<p>WiZ is tested with real bulbs, and Smart Life / Tuya with testers' real devices. Shelly and Hue are tested against simulators of their official interfaces and marked "beta" in the app, so feedback from real owners is very welcome. The full list: <a href="{COVERAGE}">coverage by brand</a>.</p>
''',
    },
    'es': {
      'slug': 'smart-life-wiz-shelly-hue-una-app',
      'title': 'Smart Life, WiZ, Shelly y Hue en una sola app, sin comprar un hub',
      'short': 'Smart Life, WiZ, Shelly y Hue en una app',
      'desc': '¿Cuatro marcas, cuatro apps? DoSync las junta en una pantalla y las manejas diciendo lo que quieres. Cómo agregar cada una.',
      'minutes': 2,
      'body': f'''
<p class="lead">Smart Life para los enchufes, WiZ para las lámparas, Shelly detrás de la llave, Hue en el living: cuatro apps para apagar las luces antes de dormir. DoSync las pone en una sola pantalla, y una frase llega a todas: <span class="say">apaga todas las luces</span></p>

<h2>Empieza por aquí: busca en tu WiFi</h2>
<p>Instala DoSync y ve a <em>Aparatos → Buscar todo en mi WiFi</em>. Muchos aparatos aparecen solos (WiZ, Shelly, TP-Link, puentes Hue, teles, Chromecast, Sonos…). Para el resto, abajo está cómo agregar cada marca.</p>

<h2>Smart Life / Tuya</h2>
<p>La marca más común en aparatos baratos, vendida con cientos de nombres. Tuya no deja que una app lea tus aparatos sin una clave, así que son cuatro pasos gratis en la web de Tuya, una sola vez:</p>
<ol class="steps">
  <li>En <strong>platform.tuya.com</strong>, crea una cuenta (otra, no la de Smart Life).</li>
  <li>Cloud → Development → <em>Create Cloud Project</em>, con "Smart Home" como industria y método de desarrollo.</li>
  <li>Dentro del proyecto: Devices → Link App Account, y escanea el QR con la app Smart Life.</li>
  <li>Copia el Access ID y el Access Secret en DoSync: <em>Ajustes → Cuentas → Smart Life / Tuya</em>.</li>
</ol>
<p>La app te guía paso a paso. Después, DoSync los maneja por tu WiFi sin la nube cuando puede. Si un aparato no aparece, agrégalo por su ID (en Smart Life: el aparato → ✎ → Información del dispositivo).</p>

<h2>WiZ</h2>
<p>Lo más fácil: aparecen al buscar en tu WiFi. No hace falta cuenta.</p>

<h2>Shelly</h2>
<p>También aparecen al buscar en tu WiFi. Si alguno no, agrégalo por su IP (la ves en la app Shelly o en tu router).</p>

<h2>Philips Hue</h2>
<p>Con el puente Hue en tu red, busca en tu WiFi; cuando aparezca el puente, aprieta su botón redondo y toca <em>Emparejar</em>.</p>

<h2>Después: háblales a todas juntas</h2>
<ul>
  <li>Lugares: pon cada aparato en su cuarto, y <span class="say">apaga todo en el living</span> funciona sea de la marca que sea.</li>
  <li>Escenas: "noche" apaga la Hue, la WiZ y el enchufe Smart Life a la vez.</li>
  <li>Rutinas: a las 23, o al llegar a casa.</li>
</ul>

<h2>Nota honesta</h2>
<p>WiZ está probado con lámparas reales, y Smart Life / Tuya con aparatos reales de testers. Shelly y Hue están probados contra simuladores de sus interfaces oficiales y figuran como "beta" en la app, así que los comentarios de quien los tenga son muy bienvenidos. La lista completa: <a href="{COVERAGE}">cobertura por marca</a>.</p>
''',
    },
  },

  # ─── 5. IA local con Ollama ─────────────────────────────────────────────────
  {
    'key': 'ollama',
    'en': {
      'slug': 'smart-home-local-ai-ollama',
      'title': 'Control your smart home in plain words, with a local AI (Ollama)',
      'short': 'Your home with a local AI (Ollama)',
      'desc': '"I\'m going to bed", "I\'m hot": free-form phrases understood by a model running on your own computer. Your commands never leave home.',
      'minutes': 2,
      'body': '''
<p class="lead">"Turn off the living room light" is easy. "I'm going to bed" or "it's too hot in here" needs a language model. DoSync can use one running on your own computer with Ollama: free, and your commands never leave your home.</p>

<h2>First: you may not need AI at all</h2>
<p>DoSync understands simple commands on the phone itself, offline and free, in six languages: <span class="say">turn off everything in the living room</span> <span class="say">set the bedroom AC to 22</span> <span class="say">is any light still on?</span> Typos too. AI is for free-form phrases and for requests like "turn off everything except the living room". <a href="../what-to-say-without-ai/">What you can say without AI</a>.</p>

<h2>Your AI options</h2>
<ul>
  <li><strong>Gemini Nano,</strong> on the phone itself, on phones that support it.</li>
  <li><strong>Your own key</strong> from an AI provider: the request goes straight from your phone to the provider.</li>
  <li><strong>Ollama (or LM Studio) on your computer:</strong> free, private, and the subject of this guide.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
  <li>Install <strong>Ollama</strong> on a computer at home (Windows, Mac or Linux) and download a model. Recommended: <code>qwen3:8b</code> or <code>llama3.1:8b</code>.</li>
  <li>In Ollama's <em>Settings</em>, turn on <strong>Expose Ollama to the network</strong>, so the phone can reach it.</li>
  <li>In DoSync: <em>Settings → Artificial intelligence → Ollama (on your computer)</em>. Tap <strong>Search the Wi-Fi</strong>; if it doesn't find it, type the computer's address. Then tap <strong>Save and test</strong>.</li>
  <li>Try it: <span class="say">I'm going to bed</span> <span class="say">it's too hot in the bedroom</span></li>
</ol>

<h2>Good to know</h2>
<ul>
  <li>The computer has to be on and on the same Wi-Fi. When it isn't, simple commands keep working on the phone.</li>
  <li>An 8B model runs well on a recent computer with 16 GB of RAM; a graphics card makes it faster.</li>
  <li>Web searches ("what's the weather?") still need a cloud AI.</li>
  <li>Whatever the AI understands, anything that opens something (doors, gates, locks) or turns on something hot (an oven, a heater) asks for your confirmation first.</li>
</ul>
''',
    },
    'es': {
      'slug': 'domotica-ia-local-ollama',
      'title': 'Maneja tu casa diciendo lo que quieres, con una IA local (Ollama)',
      'short': 'Tu casa con una IA local (Ollama)',
      'desc': '"Me voy a dormir", "tengo calor": frases libres que entiende un modelo en tu propia computadora. Tus órdenes no salen de tu casa.',
      'minutes': 2,
      'body': '''
<p class="lead">"Apaga la luz del living" es fácil. "Me voy a dormir" o "hace mucho calor aquí" necesita un modelo de lenguaje. DoSync puede usar uno que corre en tu propia computadora con Ollama: gratis, y tus órdenes no salen de tu casa.</p>

<h2>Primero: quizás no necesites IA</h2>
<p>DoSync entiende las órdenes simples en el mismo teléfono, sin internet y gratis, en seis idiomas: <span class="say">apaga todo en el living</span> <span class="say">pon el aire del cuarto en 22</span> <span class="say">¿quedó alguna luz prendida?</span> Con errores de tipeo también. La IA es para las frases libres y para pedidos como "apaga todo menos el living". <a href="../que-decirle-sin-ia/">Qué le puedes decir sin IA</a>.</p>

<h2>Tus opciones de IA</h2>
<ul>
  <li><strong>Gemini Nano,</strong> en el mismo teléfono, en los teléfonos que lo tienen.</li>
  <li><strong>Tu propia clave</strong> de un proveedor de IA: la consulta va directo de tu teléfono al proveedor.</li>
  <li><strong>Ollama (o LM Studio) en tu computadora:</strong> gratis, privado, y el tema de esta guía.</li>
</ul>

<h2>Paso a paso</h2>
<ol class="steps">
  <li>Instala <strong>Ollama</strong> en una computadora de tu casa (Windows, Mac o Linux) y baja un modelo. Recomendados: <code>qwen3:8b</code> o <code>llama3.1:8b</code>.</li>
  <li>En <em>Settings</em> de Ollama, activa <strong>Expose Ollama to the network</strong>, para que el teléfono la vea.</li>
  <li>En DoSync: <em>Ajustes → Inteligencia artificial → Ollama (en tu computadora)</em>. Toca <strong>Buscar en el WiFi</strong>; si no la encuentra, escribe la dirección de la computadora. Después toca <strong>Guardar y probar</strong>.</li>
  <li>Prueba: <span class="say">me voy a dormir</span> <span class="say">hace mucho calor en el cuarto</span></li>
</ol>

<h2>Bueno saber</h2>
<ul>
  <li>La computadora tiene que estar prendida y en el mismo WiFi. Cuando no lo está, las órdenes simples siguen funcionando en el teléfono.</li>
  <li>Un modelo de 8B funciona bien en una computadora reciente con 16 GB de RAM; con placa de video, más rápido.</li>
  <li>Las búsquedas en internet ("¿cómo está el clima?") siguen necesitando una IA en la nube.</li>
  <li>Entienda lo que entienda la IA, todo lo que abre algo (puertas, portones, cerraduras) o prende algo que calienta (un horno, una estufa) te pide confirmación antes.</li>
</ul>
''',
    },
  },
]
