"""Guías para empezar y para cuando cambia el teléfono: primeros pasos, nombres, cambiar o perder el
teléfono, y letra grande y lector de pantalla.

Lo que dicen está cotejado con la app (pantallas y frases probadas con el intérprete, también en la
0.6.10 publicada). Español neutro; sin las palabras de lugares que evitan las guías.
"""

GUIDES_START = [

  # ─── Primeros pasos ─────────────────────────────────────────────────────────
  {
    'key': 'start',
    'en': {
      'slug': 'getting-started-with-dosync',
      'title': 'Your first hour with DoSync: from zero to your first scene',
      'short': 'Getting started',
      'desc': 'Where to begin after installing DoSync: find your devices, give them a name and a place, give your first order and make your first scene.',
      'minutes': 3,
      'body': '''
<p class="lead">You installed the app, opened it, and don't know where to start. This guide takes you through it in order: find your devices, give them a name and a place, give them your first order and make a scene. No account, nothing to buy.</p>

<h2>Before you start</h2>
<ul>
  <li>An Android phone on your home Wi-Fi.</li>
  <li>Your devices already working with their brand's app (Smart Life, WiZ, Hue…). If one is new, set it up with that app first: DoSync finds it once it's on your Wi-Fi.</li>
  <li>Nothing at home yet? Tap <em>Try a demo home</em> and play with pretend devices.</li>
</ul>

<h2>1. Find your devices</h2>
<ol class="steps">
  <li>On the Home screen tap <em>Find my devices</em> (or go to the Devices tab).</li>
  <li>Tap <strong>Search everything on my WiFi</strong>. It also looks for Bluetooth and for what it already knows from your brands.</li>
  <li>If one is missing, type its brand in <em>Which brand is it?</em> and follow the steps. Some brands only work over the internet and ask you to connect the account: that's in <em>Settings → Accounts</em>. <a href="../smart-life-wiz-shelly-hue-one-app/">Brand by brand</a>.</li>
</ol>
<p class="note">A device marked <strong>ONE STEP LEFT</strong> needs something from you: a TV's PIN, a key. Tap it and do what it says.</p>

<h2>2. A name and a place</h2>
<p>It's the step people skip, and the one that helps most. DoSync understands you through each device's name and place.</p>
<ol class="steps">
  <li>In Devices, tap a device: <em>Name</em> and <em>Place</em> open. They're saved as you type.</li>
  <li><strong>Name:</strong> what it is, the way you'd say it out loud: "Light", "AC", "TV", "Heater".</li>
  <li><strong>Place:</strong> the room: "Living room", "Bedroom", "Patio". The Home screen groups your devices by place.</li>
</ol>
<p>Six rules, with examples: <a href="../how-to-name-your-smart-devices/">how to name your devices</a>.</p>

<h2>3. Your first order</h2>
<p>Go back to Home and type in <em>Ask your home anything…</em>, or tap the microphone:</p>
<ul>
  <li>"turn off the living room light"</li>
  <li>"set the AC to 23"</li>
  <li>"is anything still on?"</li>
</ul>
<p>You can also tap a device on Home to see its controls, or press and hold it to turn it on or off. For everyday orders you don't need AI: <a href="../what-to-say-without-ai/">what to say without AI</a>.</p>

<h2>4. Your first scene</h2>
<ol class="steps">
  <li>Go to Routines and tap <strong>+ New scene</strong>.</li>
  <li>Give it a short name: "night".</li>
  <li>In <em>What it does</em>, write what you'd do by hand: "turn off the lights and the TV". Or pick device by device.</li>
  <li>Tap <em>Save</em>. Now you tap it on Home, or you just say "night".</li>
</ol>

<h2 id="home">What shows up on Home by itself</h2>
<ul>
  <li><strong>Favorites:</strong> with six devices or more, what you use the most goes to the top on its own, up to four. To decide it yourself, tap the device on Home and, under <em>In favorites</em>, choose <strong>Always</strong> or <strong>Never</strong>.</li>
  <li><strong>Energy:</strong> if a device measures its power use (many smart plugs do), Home shows how much is being used now. Tap it to see more. With a hub you also get today against yesterday, the last 7 days and what used the most.</li>
</ul>

<h2>What next</h2>
<ul>
  <li>Something that happens on its own at a time: a routine. <a href="../smart-home-scenes-and-routines-explained/">Scenes and routines, explained</a>.</li>
  <li>Your scenes one tap away from the home screen: <a href="../widget-quick-settings-app-lock/">the widget</a>.</li>
  <li>DoSync keeps everything on your phone. When your home is set up, <a href="../several-homes-and-backup/">make a backup</a>.</li>
  <li>Something not working? <a href="../smart-home-troubleshooting/">Problems and fixes</a>.</li>
</ul>
''',
    },
    'es': {
      'slug': 'primeros-pasos-con-dosync',
      'title': 'Tu primera hora con DoSync: de cero a tu primera escena',
      'short': 'Primeros pasos',
      'desc': 'Por dónde empezar después de instalar DoSync: buscar tus aparatos, ponerles nombre y lugar, darles la primera orden y armar tu primera escena.',
      'minutes': 3,
      'body': '''
<p class="lead">Instalaste la app, la abriste y no sabes por dónde empezar. Esta guía te lleva en orden: buscar tus aparatos, ponerles nombre y lugar, darles la primera orden y armar una escena. Sin cuenta y sin comprar nada.</p>

<h2>Antes de empezar</h2>
<ul>
  <li>Un teléfono Android conectado al WiFi de tu casa.</li>
  <li>Tus aparatos ya funcionando con la app de su marca (Smart Life, WiZ, Hue…). Si alguno es nuevo, instálalo primero con esa app: DoSync lo encuentra cuando ya está en tu WiFi.</li>
  <li>¿Todavía no tienes nada? Toca <em>Probar con una casa de demostración</em> y prueba con aparatos de mentira.</li>
</ul>

<h2>1. Busca tus aparatos</h2>
<ol class="steps">
  <li>En la pantalla Casa toca <em>Buscar mis aparatos</em> (o ve a la pestaña Aparatos).</li>
  <li>Toca <strong>Buscar todo en mi WiFi</strong>. También busca por Bluetooth y lo que ya conoce de tus marcas.</li>
  <li>Si falta alguno, escribe su marca en <em>¿Qué marca es?</em> y sigue los pasos. Algunas marcas solo funcionan por internet y piden conectar la cuenta: eso está en <em>Ajustes → Cuentas</em>. <a href="../smart-life-wiz-shelly-hue-una-app/">Marca por marca</a>.</li>
</ol>
<p class="note">Un aparato que dice <strong>FALTA UN PASO</strong> necesita un dato tuyo: el PIN de la tele, una clave. Tócalo y haz lo que dice.</p>

<h2>2. Nombre y lugar</h2>
<p>Es el paso que más se saltan, y el que más ayuda. DoSync te entiende por el nombre y el lugar de cada aparato.</p>
<ol class="steps">
  <li>En Aparatos, toca un aparato: se abren <em>Nombre</em> y <em>Lugar</em>. Se guardan mientras escribes.</li>
  <li><strong>Nombre:</strong> lo que es, como lo dirías en voz alta: "Luz", "Aire", "Tele", "Estufa".</li>
  <li><strong>Lugar:</strong> el ambiente: "Living", "Cuarto", "Patio". La pantalla Casa agrupa tus aparatos por lugar.</li>
</ol>
<p>Seis reglas, con ejemplos: <a href="../como-nombrar-tus-aparatos/">cómo ponerles nombre a tus aparatos</a>.</p>

<h2>3. Tu primera orden</h2>
<p>Vuelve a Casa y escribe en <em>Pídele algo a tu casa…</em>, o toca el micrófono:</p>
<ul>
  <li>"apaga la luz del living"</li>
  <li>"pon el aire a 23"</li>
  <li>"¿quedó algo prendido?"</li>
</ul>
<p>También puedes tocar un aparato en Casa para ver sus controles, o dejarlo apretado para prenderlo o apagarlo. Para las órdenes de todos los días no hace falta IA: <a href="../que-decirle-sin-ia/">qué decirle sin IA</a>.</p>

<h2>4. Tu primera escena</h2>
<ol class="steps">
  <li>Ve a Rutinas y toca <strong>+ Nueva escena</strong>.</li>
  <li>Ponle un nombre corto: "noche".</li>
  <li>En <em>Qué hace</em>, escribe lo que harías a mano: "apaga las luces y la tele". O elige aparato por aparato.</li>
  <li>Toca <em>Guardar</em>. Ahora la tocas en Casa, o dices "noche".</li>
</ol>

<h2 id="casa">Lo que aparece solo en Casa</h2>
<ul>
  <li><strong>Favoritos:</strong> con seis aparatos o más, lo que más usas sube solo arriba de todo, hasta cuatro. Para decidirlo tú, toca el aparato en Casa y, en <em>En favoritos</em>, elige <strong>Siempre</strong> o <strong>Nunca</strong>.</li>
  <li><strong>Energía:</strong> si algún aparato mide su consumo (muchos enchufes inteligentes lo hacen), Casa muestra cuánto se está gastando ahora. Tócalo para ver más. Con un hub también tienes hoy contra ayer, los últimos 7 días y qué gastó más.</li>
</ul>

<h2>Y después</h2>
<ul>
  <li>Algo que pase solo a una hora: una rutina. <a href="../escenas-y-rutinas-explicado-facil/">Escenas y rutinas, explicado fácil</a>.</li>
  <li>Tus escenas a un toque desde la pantalla de inicio: <a href="../widget-ajustes-rapidos-y-bloqueo/">el widget</a>.</li>
  <li>DoSync guarda todo en tu teléfono. Cuando termines de armar tu casa, <a href="../varias-casas-y-respaldo/">haz un respaldo</a>.</li>
  <li>¿Algo no funciona? <a href="../problemas-y-soluciones-casa-inteligente/">Problemas y soluciones</a>.</li>
</ul>
''',
    },
  },

  # ─── Nombres ────────────────────────────────────────────────────────────────
  {
    'key': 'names',
    'en': {
      'slug': 'how-to-name-your-smart-devices',
      'title': 'How to name your devices so DoSync understands you',
      'short': 'How to name your devices',
      'desc': 'Most "I didn\'t understand" come from a name. Six rules for naming your lights, plugs and gates, with examples we tested.',
      'minutes': 3,
      'body': '''
<p class="lead">Most "I didn't understand" come from a name. DoSync looks for each device's name and place in what you say, so a good name is worth more than any phrase. Six rules, with examples we tested in the app.</p>

<h2>Where to change it</h2>
<p>In the Devices tab, tap the device: <em>Name</em> and <em>Place</em> open, and they're saved as you type. Devices that come from an account (Smart Life, SmartThings…) bring the name from that app; if it's odd, change it here. Searching again keeps the names you chose.</p>

<h2>1. Name it for what it is, or what's plugged in</h2>
<p>"Light", "AC", "TV", "Heater", "Coffee maker". Not "Smart Plug Mini" or "Plug 3": "turn off the coffee maker" is easier than remembering which plug it was.</p>

<h2>2. The place goes in Place, not in the name</h2>
<p>A "Light" in "Living room" and a "Light" in "Bedroom" is fine: "turn off the bedroom light" picks the right one, and "turn off the living room lights" turns off all of them in there. The Home screen also groups devices by place.</p>

<h2>3. Two alike in the same place: one word that tells them apart</h2>
<p>"Ceiling light" and "Table lamp", or a number: "Light 1", "Light 2". And say the whole name: "turn on the table lamp", "turn off light 2". "The bedroom light" means all the lights in the bedroom.</p>

<h2>4. No name that's an order</h2>
<p>Not "All", "Night", "Off", nor the name of one of your scenes. A light called "All" gets mixed up with "turn off all".</p>

<h2>5. Tell it what isn't what it looks like</h2>
<p>In the same place where you change the name there are three switches:</p>
<ul>
  <li><strong>A lamp on a plug:</strong> turn on <em>It's a light</em>, so "turn off the lights" includes it too.</li>
  <li><strong>A gate or a door on a relay:</strong> <em>Ask for confirmation</em> comes on by itself when the name says gate or door. Nothing opens until you say Yes. A short name ("Gate") is enough: "open the gate".</li>
  <li><strong>The fridge or the router:</strong> turn on <em>Don't turn off with groups</em>, so "turn off all the plugs" leaves them alone. By name, it does turn them off.</li>
</ul>

<h2>6. Short, the way you say it</h2>
<p>One or two words, no brand or model. Accents and capital letters don't matter.</p>

<h2>A home with good names</h2>
<ul>
  <li><strong>Living room:</strong> Light, Floor lamp, TV, Heater (plug).</li>
  <li><strong>Bedroom:</strong> Ceiling light, Table lamp, AC, Blinds.</li>
  <li><strong>Patio:</strong> Gate (relay).</li>
</ul>
<p>And what you can say:</p>
<ul>
  <li>"turn off the living room lights": Light and Floor lamp.</li>
  <li>"turn on the floor lamp", "set the AC to 23", "close the blinds".</li>
  <li>"open the gate": waits for your Yes.</li>
  <li>"turn off everything": lights, TV and AC. Not the heater: plugs are left out of "everything" and you name them, "turn off the heater".</li>
</ul>

<h2>If you change a name</h2>
<p>Look at the scenes you wrote naming that device ("turn off the living room light"): DoSync reads them every time they run, and with the new name that part may no longer be found. The scene tells you so when you run it. Scenes you made by picking devices don't change.</p>
''',
    },
    'es': {
      'slug': 'como-nombrar-tus-aparatos',
      'title': 'Cómo ponerles nombre a tus aparatos para que DoSync te entienda',
      'short': 'Cómo nombrar tus aparatos',
      'desc': 'Casi todos los "no entendí" vienen de un nombre. Seis reglas para nombrar tus luces, enchufes y portones, con ejemplos que probamos.',
      'minutes': 3,
      'body': '''
<p class="lead">Casi todos los "no entendí" vienen de un nombre. DoSync busca en lo que dices el nombre y el lugar de cada aparato, así que un buen nombre vale más que cualquier frase. Seis reglas, con ejemplos que probamos en la app.</p>

<h2>Dónde se cambia</h2>
<p>En la pestaña Aparatos, toca el aparato: se abren <em>Nombre</em> y <em>Lugar</em>, y se guardan mientras escribes. Los que vienen de una cuenta (Smart Life, SmartThings…) traen el nombre de esa app; si es raro, cámbialo aquí. Al volver a buscar, se quedan los nombres que elegiste.</p>

<h2>1. Nómbralo por lo que es, o por lo que tiene enchufado</h2>
<p>"Luz", "Aire", "Tele", "Estufa", "Cafetera". No "Smart Plug Mini" ni "Enchufe 3": "apaga la cafetera" es más fácil que acordarse de cuál enchufe era.</p>

<h2>2. El lugar va en Lugar, no en el nombre</h2>
<p>Una "Luz" en "Living" y una "Luz" en "Cuarto" está bien: "apaga la luz del cuarto" elige la correcta, y "apaga las luces del living" apaga todas las de ahí. Además, la pantalla Casa agrupa los aparatos por lugar.</p>

<h2>3. Dos parecidos en el mismo lugar: una palabra que los distinga</h2>
<p>"Luz del techo" y "Lámpara de mesa", o un número: "Luz 1", "Luz 2". Y di el nombre entero: "prende la lámpara de mesa", "apaga la luz 2". "La luz del cuarto" son todas las luces del cuarto.</p>

<h2>4. Ningún nombre que sea una orden</h2>
<p>Ni "Todo", ni "Noche", ni "Apagar", ni el nombre de una de tus escenas. Una luz que se llama "Todo" se confunde con "apaga todo".</p>

<h2>5. Avísale lo que no es lo que parece</h2>
<p>En el mismo lugar donde cambias el nombre hay tres interruptores:</p>
<ul>
  <li><strong>Una lámpara en un enchufe:</strong> prende <em>Es una luz</em>, así "apaga las luces" también la incluye.</li>
  <li><strong>Un portón o una puerta en un relé:</strong> <em>Pedir confirmación</em> se prende solo cuando el nombre dice portón o puerta. Nada se abre hasta que dices Sí. Alcanza con un nombre corto ("Portón"): "abre el portón".</li>
  <li><strong>El refrigerador o el router:</strong> prende <em>No apagar en grupo</em>, así "apaga todos los enchufes" no los toca. Nombrándolos, sí los apaga.</li>
</ul>

<h2>6. Corto, como lo dices</h2>
<p>Una o dos palabras, sin marca ni modelo. Las tildes y las mayúsculas no importan.</p>

<h2>Una casa con buenos nombres</h2>
<ul>
  <li><strong>Living:</strong> Luz, Lámpara de pie, Tele, Estufa (enchufe).</li>
  <li><strong>Cuarto:</strong> Luz del techo, Lámpara de mesa, Aire, Persiana.</li>
  <li><strong>Patio:</strong> Portón (relé).</li>
</ul>
<p>Y lo que puedes decir:</p>
<ul>
  <li>"apaga las luces del living": la Luz y la Lámpara de pie.</li>
  <li>"prende la lámpara de pie", "pon el aire a 23", "baja la persiana".</li>
  <li>"abre el portón": espera tu Sí.</li>
  <li>"apaga todo": luces, tele y aire. La estufa no: los enchufes no entran en "todo" y se nombran, "apaga la estufa".</li>
</ul>

<h2>Si cambias un nombre</h2>
<p>Revisa las escenas que escribiste nombrando ese aparato ("apaga la luz del living"): DoSync las lee cada vez que corren, y con el nombre nuevo esa parte puede no encontrarse. La escena te lo dice al hacerla. Las que armaste eligiendo aparatos no cambian.</p>
''',
    },
  },

  # ─── Cambiar o perder el teléfono ───────────────────────────────────────────
  {
    'key': 'phone',
    'en': {
      'slug': 'new-or-lost-phone',
      'title': 'New phone or lost phone: what happens to your smart home',
      'short': 'New phone or lost phone',
      'desc': 'How to move your home to a new phone, and what to do if you lose yours: the app lock, the hub, your accounts and the Home Assistant token.',
      'minutes': 3,
      'body': '''
<p class="lead">DoSync keeps your home on your phone, not on a server of ours. That means nobody else has your data, and also that the phone matters. Here's what to do when you change it, and when you lose it.</p>

<h2>Before anything happens: two minutes</h2>
<ul>
  <li><strong>A backup:</strong> <em>Settings → Homes → Move this home to another phone → Create backup</em>. Save the text and the password somewhere other than the phone. One per home. The copies the phone saves on its own aren't enough: they stay on it. <a href="../several-homes-and-backup/">Step by step</a>.</li>
  <li><strong>The app lock:</strong> <em>Settings → Security</em>. With your fingerprint or a PIN, whoever finds your phone unlocked can't control your home. <a href="../widget-quick-settings-app-lock/">How it works</a>.</li>
</ul>

<h2>If you're changing phones</h2>
<ol class="steps">
  <li>On the old one, create the backup.</li>
  <li>On the new one, install DoSync and go to <em>Settings → Homes → Move this home to another phone → Restore</em>. Paste the text and type the password.</li>
  <li>Set up again what doesn't travel: the link to the hub, the AI key, the app lock and the preferences. Android TV, Fire TV and Bosch devices are paired again.</li>
  <li>Routines arrive turned on. If you keep using the old phone, turn them off on one of the two so they don't run twice.</li>
</ol>
<p class="note">Did you use the phone's own infrared? If the new one doesn't have it, those remotes won't work on it: you need a <a href="../broadlink-learn-any-remote/">Broadlink</a>.</p>
<p>And the old phone, if it still works, can stay at home <a href="../old-phone-smart-home-hub/">as a hub</a>.</p>

<h2>If you lost it</h2>
<ol class="steps">
  <li><strong>Lock or erase it</strong> with Google's Find My Device, as you would for anything else on the phone.</li>
  <li><strong>Take it off the hub,</strong> if you have one. From another linked phone that's an owner: <em>Settings → DoSync hub → Linked phones → Remove</em>.</li>
  <li><strong>Close your accounts' doors.</strong> Each account you connected in <em>Settings → Accounts</em> is stored on the lost phone, encrypted. Change its password, or delete the key or token in the brand's app. In Home Assistant: your user → <em>Security</em> → <em>Long-lived access tokens</em>, and delete DoSync's.</li>
  <li><strong>On the new phone,</strong> restore the backup, link the hub again and reconnect the accounts whose password or token you changed.</li>
</ol>

<h2>The hub, in detail</h2>
<ul>
  <li>The hub keeps working without your phone: devices, routines and alerts stay as they were.</li>
  <li>The routines the lost phone had passed to the hub keep running while it stays linked. When you remove it, they stop; they come back when you link the new phone as an owner, with the backup restored.</li>
  <li>Was the lost phone the only owner? On a hub phone, open DoSync on that phone and tap <em>Make owner</em> under another phone, or <em>Forget this phone</em> under the lost one. On a Raspberry Pi, <code>sudo dosync-hub teléfonos</code> lists the phones and <code>sudo dosync-hub dueño 2</code> makes number 2 an owner. <a href="../dosync-hub-raspberry-pi/">The Pi guide</a>.</li>
</ul>

<h2>And the people you invited?</h2>
<p>Nothing changes for them: an invitation is a copy, and it stays on their phone. An invitation nobody used expires after 7 days. <a href="../share-smart-home-with-family/">Sharing your home</a>.</p>

<h2>Without a backup</h2>
<p>You start over on the new phone: search your Wi-Fi again, connect your accounts and write your scenes and routines. If you have a hub, the devices it controls come back when you link the phone again.</p>
''',
    },
    'es': {
      'slug': 'cambiar-o-perder-el-telefono',
      'title': 'Teléfono nuevo o perdido: qué pasa con tu casa inteligente',
      'short': 'Teléfono nuevo o perdido',
      'desc': 'Cómo pasar tu casa a un teléfono nuevo, y qué hacer si pierdes el tuyo: el bloqueo de la app, el hub, tus cuentas y el token de Home Assistant.',
      'minutes': 3,
      'body': '''
<p class="lead">DoSync guarda tu casa en tu teléfono, no en un servidor nuestro. Eso quiere decir que nadie más tiene tus datos, y también que el teléfono importa. Aquí está qué hacer cuando lo cambias y cuando lo pierdes.</p>

<h2>Antes de que pase algo: dos minutos</h2>
<ul>
  <li><strong>Un respaldo:</strong> <em>Ajustes → Hogares → Llevar este hogar a otro teléfono → Crear respaldo</em>. Guarda el texto y la contraseña en otro lado que no sea el teléfono. Uno por hogar. Las copias que el teléfono guarda solo no alcanzan: se quedan en él. <a href="../varias-casas-y-respaldo/">Paso a paso</a>.</li>
  <li><strong>El bloqueo de la app:</strong> <em>Ajustes → Seguridad</em>. Con tu huella o un PIN, quien encuentre tu teléfono desbloqueado no puede manejar tu casa. <a href="../widget-ajustes-rapidos-y-bloqueo/">Cómo funciona</a>.</li>
</ul>

<h2>Si cambias de teléfono</h2>
<ol class="steps">
  <li>En el anterior, crea el respaldo.</li>
  <li>En el nuevo, instala DoSync y ve a <em>Ajustes → Hogares → Llevar este hogar a otro teléfono → Restaurar</em>. Pega el texto y escribe la contraseña.</li>
  <li>Vuelve a poner lo que no viaja: el vínculo con el hub, la clave de IA, el bloqueo de la app y las preferencias. Las teles con Android TV, los Fire TV y Bosch se emparejan otra vez.</li>
  <li>Las rutinas llegan prendidas. Si vas a seguir usando el teléfono anterior, apágalas en uno de los dos para que no corran dos veces.</li>
</ol>
<p class="note">¿Usabas el infrarrojo del propio teléfono? Si el nuevo no tiene, esos controles no van a funcionar en él: hace falta un <a href="../broadlink-aprender-cualquier-control/">Broadlink</a>.</p>
<p>Y el teléfono anterior, si todavía funciona, puede quedarse en casa <a href="../telefono-viejo-hub-domotica/">como hub</a>.</p>

<h2>Si lo perdiste</h2>
<ol class="steps">
  <li><strong>Bloquéalo o bórralo</strong> con Encontrar mi dispositivo de Google, como harías por todo lo demás que tiene el teléfono.</li>
  <li><strong>Sácalo del hub,</strong> si tienes uno. Desde otro teléfono vinculado que sea dueño: <em>Ajustes → Hub DoSync → Teléfonos vinculados → Quitar</em>.</li>
  <li><strong>Cierra la puerta de tus cuentas.</strong> Cada cuenta que conectaste en <em>Ajustes → Cuentas</em> está guardada en el teléfono perdido, cifrada. Cámbiale la contraseña, o borra la clave o el token desde la app de la marca. En Home Assistant: tu usuario → <em>Seguridad</em> → <em>Tokens de acceso de larga duración</em>, y borra el de DoSync.</li>
  <li><strong>En el teléfono nuevo,</strong> restaura el respaldo, vuelve a vincular el hub y conecta otra vez las cuentas a las que les cambiaste la contraseña o el token.</li>
</ol>

<h2>El hub, en detalle</h2>
<ul>
  <li>El hub sigue funcionando sin tu teléfono: aparatos, rutinas y avisos quedan como estaban.</li>
  <li>Las rutinas que el teléfono perdido le había pasado al hub siguen corriendo mientras esté vinculado. Al quitarlo, paran; vuelven cuando vinculas el teléfono nuevo como dueño, con el respaldo restaurado.</li>
  <li>¿El teléfono perdido era el único dueño? En un teléfono hub, abre DoSync en ese teléfono y toca <em>Hacer dueño</em> debajo de otro teléfono, u <em>Olvidar este teléfono</em> debajo del perdido. En una Raspberry Pi, <code>sudo dosync-hub teléfonos</code> lista los teléfonos y <code>sudo dosync-hub dueño 2</code> hace dueño al número 2. <a href="../hub-dosync-raspberry-pi/">La guía de la Raspberry</a>.</li>
</ul>

<h2>¿Y las personas que invitaste?</h2>
<p>Para ellas no cambia nada: una invitación es una copia y queda en su teléfono. Una invitación que nadie usó vence a los 7 días. <a href="../compartir-casa-inteligente-con-la-familia/">Compartir tu casa</a>.</p>

<h2>Sin respaldo</h2>
<p>Empiezas de nuevo en el teléfono nuevo: buscas otra vez en tu WiFi, conectas tus cuentas y escribes tus escenas y rutinas. Si tienes un hub, los aparatos que maneja vuelven al vincular el teléfono otra vez.</p>
''',
    },
  },

  # ─── Letra grande y TalkBack ────────────────────────────────────────────────
  {
    'key': 'access',
    'en': {
      'slug': 'large-text-and-talkback',
      'title': 'DoSync with large text and TalkBack: what works and what doesn\'t yet',
      'short': 'Large text and TalkBack',
      'desc': 'We tried DoSync with TalkBack and with the largest text size. What reads well, the one thing you have to go and find, and how to name your devices so they fit.',
      'minutes': 2,
      'body': '''
<p class="lead">We tried DoSync with TalkBack, Android's screen reader, and with the text at its largest. Most of it works. One thing you still have to go and find by hand, and here's how.</p>

<h2>With TalkBack</h2>
<ul>
  <li><strong>Each device says its name and its state:</strong> "Living room light, On · 100 %". You don't need to open anything to know what's on.</li>
  <li><strong>Double-tap a device</strong> and its controls open below. Each one has a name: the brightness in percent, the colors by name ("Red", "Blue"), <em>Turn off</em> and <em>Turn on</em>. The chosen brightness is announced as selected.</li>
  <li><strong>Double-tap and hold a device</strong> to turn it on or off without opening the controls.</li>
  <li><strong>The order box</strong> is called "Ask your home anything…", and the microphone next to it, "Dictate a command".</li>
  <li>The tabs (Home, Routines, Devices, History, Settings) and the buttons in Settings all have names.</li>
</ul>

<h2>What doesn't work yet: the answer isn't read on its own</h2>
<p>When you send an order, TalkBack doesn't read the answer, and the focus goes back to the top of the screen. The answer is there, written right below the box. To hear it, swipe right from the order box: after the microphone and the <em>Conversation</em> link comes the answer ("Done: 1 action."). <em>Conversation</em> also keeps everything you said and what DoSync answered. We're fixing it so it's read on its own.</p>

<h2>Ask instead of looking</h2>
<p>A question is often faster than going through the screen: "is anything still on?", "are the lights on?", "is the front door locked?". <a href="../what-to-say-without-ai/">More phrases</a>.</p>

<h2>With large text</h2>
<ul>
  <li>DoSync uses the text size you choose in Android (<em>Settings → Accessibility</em>, or <em>Display</em>, depending on the phone).</li>
  <li>At the largest size, the tabs and the buttons read well. On the Home screen, long names get cut off: "Bedroom air conditio…". With short names ("AC", "Light") they read in full. <a href="../how-to-name-your-smart-devices/">How to name your devices</a>.</li>
  <li>Each device shows its state in words ("Off", "On"), not only with a color.</li>
  <li>For a dark screen: <em>Settings → Preferences → Theme</em>.</li>
</ul>

<p class="note">If something doesn't read well for you, write to me: <a href="mailto:rgiuliani@dosync.dev">rgiuliani@dosync.dev</a>.</p>
''',
    },
    'es': {
      'slug': 'letra-grande-y-talkback',
      'title': 'DoSync con letra grande y TalkBack: qué funciona y qué todavía no',
      'short': 'Letra grande y TalkBack',
      'desc': 'Probamos DoSync con TalkBack y con la letra al máximo. Qué se lee bien, lo único que hay que ir a buscar, y cómo nombrar tus aparatos para que entren.',
      'minutes': 2,
      'body': '''
<p class="lead">Probamos DoSync con TalkBack, el lector de pantalla de Android, y con la letra al máximo. Casi todo funciona. Una cosa todavía hay que ir a buscarla a mano, y aquí está cómo.</p>

<h2>Con TalkBack</h2>
<ul>
  <li><strong>Cada aparato dice su nombre y su estado:</strong> "Luz living, Prendida · 100 %". No hace falta abrir nada para saber qué está prendido.</li>
  <li><strong>Toca dos veces un aparato</strong> y se abren sus controles debajo. Cada uno tiene nombre: el brillo en porcentajes, los colores por su nombre ("Rojo", "Azul"), <em>Apagar</em> y <em>Encender</em>. El brillo elegido se anuncia como seleccionado.</li>
  <li><strong>Toca dos veces y mantén</strong> un aparato para prenderlo o apagarlo sin abrir los controles.</li>
  <li><strong>El campo de órdenes</strong> se llama "Pídele algo a tu casa…", y el micrófono que está al lado, "Dictar una orden".</li>
  <li>Las pestañas (Casa, Rutinas, Aparatos, Historial, Ajustes) y los botones de Ajustes tienen nombre.</li>
</ul>

<h2>Lo que todavía no funciona: la respuesta no se lee sola</h2>
<p>Cuando mandas una orden, TalkBack no lee la respuesta, y el foco vuelve arriba de todo. La respuesta está, escrita justo debajo del campo. Para oírla, desliza hacia la derecha desde el campo de órdenes: después del micrófono y del enlace <em>Conversación</em> viene la respuesta ("Listo: 1 acción."). En <em>Conversación</em> además queda todo lo que dijiste y lo que contestó DoSync. Lo estamos arreglando para que se lea sola.</p>

<h2>Pregunta en vez de buscar</h2>
<p>Muchas veces una pregunta es más rápida que recorrer la pantalla: "¿quedó algo prendido?", "¿están prendidas las luces?", "¿está cerrada la puerta principal?". <a href="../que-decirle-sin-ia/">Más frases</a>.</p>

<h2>Con letra grande</h2>
<ul>
  <li>DoSync usa el tamaño de letra que eliges en Android (<em>Ajustes → Accesibilidad</em>, o <em>Pantalla</em>, según el teléfono).</li>
  <li>Con la letra al máximo, las pestañas y los botones se leen bien. En la pantalla Casa, los nombres largos se cortan: "Aire dormitori…". Con nombres cortos ("Aire", "Luz") se leen enteros. <a href="../como-nombrar-tus-aparatos/">Cómo nombrar tus aparatos</a>.</li>
  <li>Cada aparato muestra su estado con palabras ("Apagada", "Prendida"), no solo con un color.</li>
  <li>Para una pantalla oscura: <em>Ajustes → Preferencias → Tema</em>.</li>
</ul>

<p class="note">Si algo no se te lee bien, escríbeme: <a href="mailto:rgiuliani@dosync.dev">rgiuliani@dosync.dev</a>.</p>
''',
    },
  },
]
