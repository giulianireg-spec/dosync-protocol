"""Second batch of guides: scenes and routines, ten ready-made routines, family, several homes.

Same shape as content.py. Every step was checked against the app's own labels (src/i18n in
dosync-app) and the routine form on the emulator: triggers are a time (with days), sunrise or
sunset (with an offset), arriving, leaving, and a device changing; any of them can add "only if".
"""

ROUTINES_ES = '../escenas-y-rutinas-explicado-facil/'
ROUTINES_EN = '../smart-home-scenes-and-routines-explained/'
RECIPES_ES = '../10-rutinas-para-tu-casa-inteligente/'
RECIPES_EN = '../10-smart-home-routines-to-copy/'
HUB_ES = '../telefono-viejo-hub-domotica/'
HUB_EN = '../old-phone-smart-home-hub/'
SECURITY_ES = '../avisos-de-seguridad-cuando-no-estas/'
SECURITY_EN = '../smart-home-alerts-while-away/'
OFFLINE_ES = '../por-que-un-aparato-deja-de-responder/'
OFFLINE_EN = '../why-a-smart-device-stopped-responding/'
CAMERA_ES = '../camara-ip-como-sensor-de-movimiento/'
CAMERA_EN = '../security-camera-as-motion-sensor/'

GUIDES_MORE = [
  # ─── Escenas y rutinas ──────────────────────────────────────────────────────
  {
    'key': 'routines',
    'en': {
      'slug': 'smart-home-scenes-and-routines-explained',
      'title': 'Smart home scenes and routines, explained simply',
      'short': 'Scenes and routines, explained',
      'desc': 'A scene is several things at once ("night"); a routine runs a scene by itself: at a time, at sunset, when you get home or when a device changes. How to set them up in DoSync.',
      'minutes': 4,
      'body': f'''
<p class="lead">Two ideas cover almost everything a smart home does by itself: <strong>scenes</strong> and <strong>routines</strong>. Once they click, setting up your home takes minutes.</p>

<h2>A scene: several things at once</h2>
<p>A scene is a name for a group of actions. "Night" might turn off every light, set the AC to 24° and lock the door. You run it with a tap, or by saying <span class="say">night</span></p>
<ol class="steps">
  <li>Open the <em>Routines</em> tab and tap <strong>+ New scene</strong>.</li>
  <li>Give it a short name you'd say out loud: "night", "movie", "leaving".</li>
  <li>Under <em>What it does</em>, pick <strong>By tapping</strong> and tap each device and what it should do. Or pick <strong>By typing</strong> and just write it: "turn off all the lights and lock the doors".</li>
  <li>Tap <em>Save</em>. The scene now shows on the Home tab.</li>
</ol>
<p>To change a scene later, tap <strong>Edit</strong> in the Routines tab and then the scene. Its routines, the widget and the quick settings keep working.</p>

<h2>A routine: a scene that runs by itself</h2>
<p>A routine says <em>when</em> a scene runs. Tap <strong>+ New routine</strong>, choose the scene and then when:</p>
<ul>
  <li><strong>At a time:</strong> a fixed time, on the days you mark (none marked means every day), or <strong>at sunrise / at sunset</strong>, up to an hour before or after. Sunrise and sunset are worked out each day for your home, without using your location.</li>
  <li><strong>When I get home / When I leave:</strong> detected through your home Wi-Fi, not GPS. It can take a minute. You need at least one device connected to your home Wi-Fi: infrared or accounts alone aren't enough.</li>
  <li><strong>When a device changes:</strong> a door opens, a light turns on, a sensor detects movement or water, the temperature goes above or below a number, the power of a plug that reports it drops, a camera stops responding.</li>
</ul>
<p>A routine that reacts to a device can watch several at once: <strong>+ Or when another device…</strong> ("when the back door <em>or</em> the garage door opens"). And under <em>For how long</em>, the change has to last a few minutes ("motion for 3 minutes in a row", "the freezer above −15° for 10 minutes").</p>
<p>With <strong>Only if it wasn't DoSync</strong>, the routine reacts when the change came from outside the app (the wall switch, the remote, the brand's app) and not when DoSync made it: "if someone turns on the patio light by hand, alert me". DoSync can't tell who it was, only that it wasn't one of its orders.</p>

<h2>Ask for it in your own words</h2>
<p>With an AI set up, you can also write a routine the way you'd say it: "every day at 7 raise the bedroom blind". The AI builds it and leaves it <strong>paused</strong>, so you look at it first: turn it on in Routines. It also asks <em>Shall I try it now?</em>: reply "yes" and it runs once right away, so you can check it without waiting for the time.</p>
<h2>"Only if…": combine conditions</h2>
<p>Any routine can add <strong>"only if…"</strong>, and add up several; all of them have to hold:</p>
<ul>
  <li><strong>+ A device:</strong> "when I get home, turn on the AC, <em>only if</em> it's above 26°". With <strong>+ Another device</strong>, up to five.</li>
  <li><strong>+ A time window:</strong> only between 22:00 and 07:00, in the place's time (even if you're traveling). It can cross midnight.</li>
  <li><strong>+ If someone is there:</strong> <em>Nobody is in</em> or <em>Somebody is in</em>, worked out from the phones with DoSync linked to the hub (someone without the app doesn't count). You choose how a phone that doesn't report where it is counts.</li>
  <li><strong>+ What a camera sees:</strong> a person, an animal or a vehicle. The hub looks at a photo first: see <a href="{CAMERA_EN}">the camera as a sensor</a>.</li>
</ul>
<p>"What a camera sees" and "if someone is there" (for everyone) are known by the hub. A routine that runs on your phone (<em>When I get home</em> and <em>When I leave</em>, a hub member's routines, or one with a device that isn't on the hub) doesn't look at the photo and only knows whether you're there: the editor says so in red.</p>
<p>The internet and the WiFi of the place can be used too, at the end of the device list, and the power if the hub is a plugged-in phone: "when the freezer goes above −15°, <em>only if there is power</em>". More in <a href="{OFFLINE_EN}">when something stops responding</a>.</p>

<h2>Alerts instead of (or as well as) a scene</h2>
<p>Turn on <strong>Alert me with a sound</strong> and the routine sends you a notification with a message of your own, for example "The fridge is warming up". The <em>alarm</em> and <em>siren</em> sounds play even with the phone on silent. For routines that react to a device, the alert can repeat every 5, 15, 30 or 60 minutes while the problem lasts.</p>
<p>An alert can also be said out loud on a Cast speaker. Ask the AI for the routine ("when the front door opens, say «the door opened» on the living room speaker"), or, for a single time and without AI: "say «time to go» on the living room speaker at 8am". The phone says it, so it has to be on the home Wi-Fi: those routines stay on the phone, even with a hub.</p>

<h2>So routines don't fall asleep</h2>
<p>Android pauses apps to save battery, and a routine could run late. Once you have an active routine, the Routines tab shows <em>Keep routines from sleeping</em>: tap <strong>Open battery settings</strong> and set DoSync to <em>Unrestricted</em>, and allow exact alarms. It uses little battery: with timed routines, DoSync only wakes up when one is due. If a routine watches a device, it checks it every half minute and uses a bit more.</p>
<h2>Phone or hub: where routines run</h2>
<p>Routines run on your phone. When the phone leaves home, the ones that need your home network go with it. With a <a href="../old-phone-smart-home-hub/">hub at home</a> (an old phone or a Raspberry Pi), many of them move to the hub <strong>by themselves</strong>: there's no button to send them.</p>
<ul>
  <li><strong>They move to the hub:</strong> routines <em>at a time</em> (fixed, sunrise or sunset) and <em>when a device changes</em>, as long as <strong>all their devices</strong> are handed over to the hub: the scene's, the ones being watched and the ones in "only if…". Alert-only routines move too if the device they watch is on the hub, and the alert reaches you away from home.</li>
  <li><strong>They stay on the phone:</strong> <em>When I get home</em> and <em>When I leave</em> (only your phone knows where it is), routines with a device the hub doesn't have, and a time reminder that only alerts without watching a device (on the phone it rings right on time).</li>
</ul>
<p>A routine moves to the hub when all its devices are there. What you add once you have a hub goes there by itself; what you already had, you hand over in <em>Settings → DoSync hub → Choose which devices the hub controls</em>. The hub card then says "The hub runs N routines by itself, even with the phone off". Meanwhile the phone skips those, so nothing runs twice. Only the hub's owner hands it routines, and each owner's routines are kept apart.</p>
<p>A routine didn't run? <a href="../smart-home-troubleshooting/#routine">What to check</a>.</p>
<p class="note">If the hub goes down, the phone can't run its routines instead: those devices are controlled through the hub. When it's back, the hub runs the ones it missed by up to half an hour; older ones are skipped.</p>

<p>Ready for ideas? <a href="{RECIPES_EN}">10 routines you can copy</a>.</p>
''',
    },
    'es': {
      'slug': 'escenas-y-rutinas-explicado-facil',
      'title': 'Escenas y rutinas de la casa inteligente, explicado fácil',
      'short': 'Escenas y rutinas, explicado fácil',
      'desc': 'Una escena es varias cosas a la vez ("noche"); una rutina hace una escena sola: a una hora, al atardecer, al llegar a casa o cuando cambia un aparato. Cómo armarlas en DoSync.',
      'minutes': 4,
      'body': f'''
<p class="lead">Dos ideas alcanzan para casi todo lo que una casa inteligente hace sola: las <strong>escenas</strong> y las <strong>rutinas</strong>. Cuando las entiendes, armar tu casa lleva minutos.</p>

<h2>Una escena: varias cosas a la vez</h2>
<p>Una escena es un nombre para un grupo de acciones. "Noche" puede apagar todas las luces, poner el aire en 24° y cerrar la puerta con llave. La haces con un toque, o diciendo <span class="say">noche</span></p>
<ol class="steps">
  <li>Abre la pestaña <em>Rutinas</em> y toca <strong>+ Nueva escena</strong>.</li>
  <li>Ponle un nombre corto, de los que dirías en voz alta: "noche", "cine", "salida".</li>
  <li>En <em>Qué hace</em>, elige <strong>Tocando</strong> y toca cada aparato y lo que tiene que hacer. O elige <strong>Escribiendo</strong> y escríbelo: "apaga todas las luces y cierra las cerraduras".</li>
  <li>Toca <em>Guardar</em>. La escena ya aparece en la pestaña Casa.</li>
</ol>
<p>Para cambiar una escena después, toca <strong>Editar</strong> en la pestaña Rutinas y luego la escena. Sus rutinas, el widget y los ajustes rápidos siguen funcionando.</p>

<h2>Una rutina: una escena que se hace sola</h2>
<p>Una rutina dice <em>cuándo</em> se hace una escena. Toca <strong>+ Nueva rutina</strong>, elige la escena y después cuándo:</p>
<ul>
  <li><strong>A una hora:</strong> una hora fija, los días que marques (sin días marcados, todos los días), o <strong>al amanecer / al atardecer</strong>, hasta una hora antes o después. El amanecer y el atardecer se calculan cada día para tu casa, sin usar tu ubicación.</li>
  <li><strong>Al llegar a casa / Al irme:</strong> se detecta por el WiFi de tu casa, no por GPS. Puede tardar un minuto. Necesitas al menos un aparato conectado al WiFi de tu casa: solo con infrarrojo o cuentas no alcanza.</li>
  <li><strong>Cuando un aparato cambie:</strong> se abre una puerta, se prende una luz, un sensor detecta movimiento o agua, la temperatura pasa o baja de un número, baja la potencia de un enchufe que informa su consumo, una cámara deja de responder.</li>
</ul>
<p>Una rutina que reacciona a un aparato puede vigilar varios a la vez: <strong>+ O cuando otro aparato…</strong> ("cuando se abra la puerta de atrás <em>o</em> la del garaje"). Y en <em>Que siga así</em>, el cambio tiene que durar un rato, de 1 minuto a una hora ("movimiento 3 minutos seguidos", "el freezer arriba de −15° por 10 minutos", "la bomba prendida 30 minutos seguidos").</p>
<p>Con <strong>Solo si no fue DoSync</strong>, la rutina reacciona cuando el cambio vino de afuera de la app (la llave de la pared, el control, la app de la marca) y no cuando lo hizo DoSync: "si alguien prende a mano la luz del patio, avísame". DoSync no sabe quién fue, solo que no fue una orden suya.</p>

<h2>Pedírsela con tus palabras</h2>
<p>Con una IA configurada, también puedes escribir una rutina como la dirías: "todos los días a las 7 sube la persiana del cuarto". La IA la arma y la deja <strong>en pausa</strong>, para que la mires antes: actívala en Rutinas. Además te pregunta <em>¿La pruebo ahora?</em>: si respondes «sí», la hace una vez en el momento, para que veas que quedó bien sin esperar a la hora.</p>
<h2>"Solo si…": combinar condiciones</h2>
<p>Cualquier rutina puede llevar <strong>"solo si…"</strong>, y sumar varios; tienen que cumplirse todos:</p>
<ul>
  <li><strong>+ Un aparato:</strong> "al llegar a casa, prende el aire, <em>solo si</em> hace más de 26°". Con <strong>+ Otro aparato</strong>, hasta cinco.</li>
  <li><strong>+ Un horario:</strong> solo entre las 22:00 y las 07:00, con la hora del lugar (aunque estés de viaje). Puede pasar la medianoche.</li>
  <li><strong>+ Si hay gente:</strong> <em>No hay nadie</em> o <em>Hay alguien</em>, según los teléfonos con DoSync vinculados al hub (alguien sin la app no cuenta). Eliges cómo cuenta un teléfono que no avisa dónde está.</li>
  <li><strong>+ Lo que ve una cámara:</strong> una persona, un animal o un vehículo. El hub mira una foto antes: mira <a href="{CAMERA_ES}">la cámara como sensor</a>.</li>
</ul>
<p>"Lo que ve una cámara" y "si hay gente" (de todos) los sabe el hub. Una rutina que corre en tu teléfono (las de <em>Al llegar a casa</em> y <em>Al irme</em>, las de un miembro del hub, o con un aparato que no está en el hub) no mira la foto y solo sabe si estás tú: el editor lo dice en rojo.</p>
<p>También se pueden usar internet y el WiFi del lugar, al final de la lista de aparatos, y la luz del lugar si el hub es un teléfono enchufado: "cuando el freezer pase de −15°, <em>solo si hay luz</em>". Más en <a href="{OFFLINE_ES}">cuando algo deja de responder</a>.</p>

<h2>Avisos en vez de (o además de) una escena</h2>
<p>Activa <strong>Avisarme con un sonido</strong> y la rutina te manda una notificación con tu propio mensaje, por ejemplo "Se está calentando el refrigerador". Los sonidos <em>alarma</em> y <em>sirena</em> suenan aunque el teléfono esté en silencio. En las rutinas que reaccionan a un aparato, el aviso puede repetirse cada 5, 15, 30 o 60 minutos mientras siga pasando.</p>
<p>Un aviso también se puede decir en voz alta en un parlante Cast. Pídele la rutina a la IA ("cuando se abra la puerta, di «se abrió la puerta» en el parlante del living") o, para una sola vez y sin IA: "di «hora de salir» en el parlante del living a las 8". Lo dice el teléfono, así que tiene que estar en el WiFi de la casa: esas rutinas quedan en el teléfono, aunque tengas un hub.</p>

<h2>Que las rutinas no se duerman</h2>
<p>Android pausa las apps para ahorrar batería, y una rutina podría correr tarde. Cuando tienes una rutina activa, en la pestaña Rutinas aparece <em>Que las rutinas no se duerman</em>: toca <strong>Abrir ajustes de batería</strong> y deja a DoSync <em>Sin restricciones</em>, y permite las alarmas exactas. Gasta poco: con rutinas por hora, DoSync solo se despierta cuando toca. Si una rutina vigila un aparato, lo revisa cada medio minuto y gasta algo más.</p>
<h2>Teléfono o hub: dónde corren las rutinas</h2>
<p>Las rutinas corren en tu teléfono. Cuando el teléfono sale de casa, las que necesitan la red de tu casa se van con él. Con un <a href="../telefono-viejo-hub-domotica/">hub en casa</a> (un teléfono viejo o una Raspberry Pi), muchas pasan al hub <strong>solas</strong>: no hay un botón para enviarlas.</p>
<ul>
  <li><strong>Pasan al hub:</strong> las rutinas <em>a una hora</em> (fija, al amanecer o al atardecer) y <em>cuando un aparato cambie</em>, siempre que <strong>todos sus aparatos</strong> estén pasados al hub: los de la escena, los que vigila y los del "solo si…". Las que solo avisan también pasan si el aparato que vigilan está en el hub, y el aviso te llega aunque estés afuera.</li>
  <li><strong>Quedan en el teléfono:</strong> <em>Al llegar a casa</em> y <em>Al irme</em> (solo tu teléfono sabe dónde está), las que usan algún aparato que el hub no tiene, y un recordatorio por hora que solo avisa sin vigilar un aparato (en el teléfono suena justo a la hora).</li>
</ul>
<p>Una rutina pasa al hub cuando todos sus aparatos están ahí. Lo que agregas teniendo un hub pasa solo; lo que ya tenías se lo pasas en <em>Ajustes → Hub DoSync → Elegir qué aparatos maneja el hub</em>. La tarjeta del hub va a decir "El hub corre N rutinas solo, aunque el teléfono esté apagado". Mientras tanto, el teléfono se saltea esas, así nada corre dos veces. Solo el dueño del hub le pasa rutinas, y las de cada dueño se guardan aparte.</p>
<p>¿Una rutina no corrió? <a href="../problemas-y-soluciones-casa-inteligente/#rutina">Qué revisar</a>.</p>
<p class="note">Si el hub se cae, el teléfono no puede correr sus rutinas en su lugar: esos aparatos se manejan a través del hub. Cuando vuelve, el hub hace las que quedaron atrasadas hasta media hora; las más viejas se saltean.</p>

<p>¿Quieres ideas? <a href="{RECIPES_ES}">10 rutinas para copiar</a>.</p>
''',
    },
  },

  # ─── 10 rutinas para copiar ─────────────────────────────────────────────────
  {
    'key': 'recipes',
    'en': {
      'slug': '10-smart-home-routines-to-copy',
      'title': '10 smart home routines you can copy today',
      'short': '10 routines to copy',
      'desc': 'Good night, sunset porch light, leaving home, AC when you arrive, the washing machine is done, a window opens… Ten routines, each with how to set it up.',
      'minutes': 4,
      'body': f'''
<p class="lead">Ten useful routines, each with the scene, the trigger and what you need. New to scenes and routines? Start with <a href="{ROUTINES_EN}">scenes and routines, explained</a>.</p>

<h2>1. Good night</h2>
<p><strong>Scene "night":</strong> turn off every light and the TV, set the AC to 24°. <strong>Routine:</strong> At a time → 23:00, Sunday to Thursday. On weekends you say <span class="say">night</span> yourself.</p>

<h2>2. Porch light at sunset</h2>
<p><strong>Scene "porch on":</strong> turn on the porch or garden light. <strong>Routine:</strong> At a time → At sunset, −15 min. It follows the season by itself. Add a second routine at 00:30 with a scene that turns it off.</p>

<h2>3. Leaving home</h2>
<p><strong>Scene "leaving":</strong> turn off all the lights, the AC and the TV. <strong>Routine:</strong> When I leave. Detected through your Wi-Fi, so it can take a minute after you walk out. You need at least one Wi-Fi device at home.</p>

<h2>4. Cool house when you get home</h2>
<p><strong>Scene "arriving":</strong> living room light on, AC on at 23°. <strong>Routine:</strong> When I get home, and under <em>Only if…</em> → <strong>+ A device</strong> → the temperature goes above 26°. You need something that reports the temperature: a Wi-Fi AC or a sensor (an infrared AC doesn't report it).</p>

<h2>5. Gentle wake-up</h2>
<p><strong>Scene "morning":</strong> bedroom light at 30% in warm white, blinds open. <strong>Routine:</strong> At a time → 7:00, Monday to Friday. For 30% and warm white, create the scene with <strong>By typing</strong>: "bedroom light to 30% in warm white and open the blinds".</p>

<h2>6. Movie night</h2>
<p><strong>Scene "movie":</strong> with <strong>By typing</strong>: "living room light to 10%, turn off the bedroom light and turn on the TV". Name the lights you want off: without AI, DoSync doesn't understand "the rest". No routine: you just say <span class="say">movie</span> One of the handiest scenes to have.</p>

<h2>7. Window open, AC off</h2>
<p><strong>Scene "AC off":</strong> turn off the AC. <strong>Routine:</strong> When a device changes → the window sensor <em>opens</em>. You need a door/window sensor (Zigbee, Shelly BLU, SwitchBot or Home Assistant).</p>

<h2>8. The washing machine is done</h2>
<p><strong>Routine with no scene:</strong> When a device changes → the washing machine's plug, <em>power goes below</em> 5 W. Turn on <em>Alert me with a sound</em>, message "The washing machine is done". You need a plug that measures power and reports it to DoSync: Zigbee (on the DoSync hub or through Zigbee2MQTT), Home Assistant, Hubitat or Homey; Shelly and Tapo Wi-Fi plugs don't report it yet. If the machine pauses mid-cycle, the alert may come early: lower the number.</p>

<h2>9. The fridge is warming up</h2>
<p><strong>Routine with no scene:</strong> When a device changes → a temperature sensor inside the fridge <em>goes outside</em> 1–7° (tap that option first: the two numbers to change appear then). Alert with the <em>alarm</em> sound, repeating every 15 minutes while it lasts. It works the same for a wine cellar or a baby's room.</p>

<h2>10. A camera stopped responding</h2>
<p><strong>Routine with no scene:</strong> When a device changes → the camera <em>stops responding for</em> 10 min. Alert "Check the yard camera". The alert also says what DoSync found: only the camera, a whole room, the Wi-Fi, the internet or the power (<a href="{OFFLINE_EN}">how it finds out</a>).</p>

<h2>Three more, combined</h2>
<p><strong>The shop after closing.</strong> When a device changes → the camera or the motion sensor <em>detects motion</em> (<strong>+ Or when another device…</strong> for the second one). Under <em>Only if…</em>: <strong>+ A time window</strong> 21:00–08:00 and <strong>+ If someone is there</strong> → <em>Nobody is in</em>. Alert with the <em>siren</em> sound. The phones with DoSync linked to the hub are what count: end the time window a little before opening, because the hub takes a couple of minutes to know you arrived.</p>
<p><strong>The cold room on a farm or in a shop.</strong> When a device changes → the thermometer <em>goes above</em> 8°, <em>for</em> 10 min in a row. With an old phone as the hub, plugged in, add <em>only if</em> <strong>the power</strong> is on: during a power cut you get a single alert, the power one, not two. A Raspberry Pi or a PC can't tell whether there's power: don't add it there.</p>
<p><strong>Someone arrived at the gate.</strong> When a device changes → the gate camera <em>detects motion</em>, <em>only if</em> <strong>the camera sees</strong> a person or a vehicle. You need a hub at the place: <a href="{CAMERA_EN}">the camera as a sensor</a>.</p>

<h2>Tips</h2>
<ul>
  <li>Is your AC or TV on infrared? These routines need a Broadlink, or a phone left pointing at them.</li>
  <li>Name scenes the way you'd say them: you'll use them by voice more than you think.</li>
  <li>Routines that react to a device check it every half minute while DoSync is watching (there's a persistent notification).</li>
  <li>For routines to run while your phone is out, leave an <a href="../old-phone-smart-home-hub/">old phone at home as a hub</a>.</li>
</ul>
''',
    },
    'es': {
      'slug': '10-rutinas-para-tu-casa-inteligente',
      'title': '10 rutinas para tu casa inteligente, listas para copiar',
      'short': '10 rutinas para copiar',
      'desc': 'Buenas noches, la luz del frente al atardecer, al salir de casa, el aire al llegar, terminó la lavadora, se abrió una ventana… Diez rutinas, cada una con cómo armarla.',
      'minutes': 4,
      'body': f'''
<p class="lead">Diez rutinas útiles, cada una con la escena, cuándo se hace y qué necesitas. ¿Recién empiezas? Mira primero <a href="{ROUTINES_ES}">escenas y rutinas, explicado fácil</a>.</p>

<h2>1. Buenas noches</h2>
<p><strong>Escena "noche":</strong> apaga todas las luces y la tele, pone el aire en 24°. <strong>Rutina:</strong> A una hora → 23:00, de domingo a jueves. El fin de semana dices <span class="say">noche</span> cuando quieras.</p>

<h2>2. La luz del frente al atardecer</h2>
<p><strong>Escena "frente":</strong> prende la luz del frente o del jardín. <strong>Rutina:</strong> A una hora → Al atardecer, −15 min. Se acomoda sola a cada estación. Suma otra rutina a las 00:30 con una escena que la apague.</p>

<h2>3. Al salir de casa</h2>
<p><strong>Escena "salida":</strong> apaga todas las luces, el aire y la tele. <strong>Rutina:</strong> Al irme. Se detecta por el WiFi, así que puede tardar un minuto después de que sales. Necesitas al menos un aparato WiFi en casa.</p>

<h2>4. La casa fresca al llegar</h2>
<p><strong>Escena "llegada":</strong> prende la luz del living y el aire en 23°. <strong>Rutina:</strong> Al llegar a casa, y en <em>Solo si…</em> → <strong>+ Un aparato</strong> → la temperatura pase de 26°. Necesitas algo que informe la temperatura: un aire con WiFi o un sensor (un aire por infrarrojo no la informa).</p>

<h2>5. Despertar suave</h2>
<p><strong>Escena "mañana":</strong> la luz del cuarto al 30 % en blanco cálido, las persianas abiertas. <strong>Rutina:</strong> A una hora → 7:00, de lunes a viernes. Para el 30 % y el blanco cálido, crea la escena con <strong>Escribiendo</strong>: "luz del cuarto al 30 % en blanco cálido y abre las persianas".</p>

<h2>6. Noche de película</h2>
<p><strong>Escena "cine":</strong> con <strong>Escribiendo</strong>: "luz del living al 10 %, apaga las luces del cuarto y prende la tele". Nombra las luces que quieres apagar: sin IA, DoSync no entiende "el resto". Sin rutina: dices <span class="say">cine</span> y listo. Es de las escenas más prácticas.</p>

<h2>7. Ventana abierta, aire apagado</h2>
<p><strong>Escena "aire apagado":</strong> apaga el aire. <strong>Rutina:</strong> Cuando un aparato cambie → el sensor de la ventana <em>se abra</em>. Necesitas un sensor de puerta o ventana (Zigbee, Shelly BLU, SwitchBot o Home Assistant).</p>

<h2>8. Terminó la lavadora</h2>
<p><strong>Rutina sin escena:</strong> Cuando un aparato cambie → el enchufe de la lavadora, <em>potencia baje de</em> 5 W. Activa <em>Avisarme con un sonido</em>, con el mensaje "Terminó la lavadora". Necesitas un enchufe que mida consumo y le pase el dato a DoSync: Zigbee (en el hub DoSync o por Zigbee2MQTT), Home Assistant, Hubitat o Homey; los enchufes WiFi Shelly y Tapo todavía no se lo pasan. Si la lavadora hace pausas, el aviso puede sonar antes del final: baja el número.</p>

<h2>9. Se está calentando el refrigerador</h2>
<p><strong>Rutina sin escena:</strong> Cuando un aparato cambie → un sensor de temperatura dentro del refrigerador <em>salga de</em> 1–7° (toca primero esa opción: ahí aparecen los dos números para cambiar). Aviso con el sonido <em>alarma</em>, repetido cada 15 minutos mientras siga pasando. Sirve igual para una cava de vinos o el cuarto de un bebé.</p>

<h2>10. Una cámara dejó de responder</h2>
<p><strong>Rutina sin escena:</strong> Cuando un aparato cambie → la cámara <em>deje de responder por</em> 10 min. Aviso "Revisa la cámara del patio". El aviso también dice qué encontró DoSync: solo la cámara, todo un ambiente, el WiFi, internet o la luz (<a href="{OFFLINE_ES}">cómo lo averigua</a>).</p>

<h2>Tres más, combinadas</h2>
<p><strong>El local después de cerrar.</strong> Cuando un aparato cambie → la cámara o el sensor de movimiento <em>detecte movimiento</em> (<strong>+ O cuando otro aparato…</strong> para el segundo). En <em>Solo si…</em>: <strong>+ Un horario</strong> 21:00–08:00 y <strong>+ Si hay gente</strong> → <em>No hay nadie</em>. Aviso con el sonido <em>sirena</em>. Cuentan los teléfonos con DoSync vinculados al hub: termina el horario un poco antes de abrir, porque el hub tarda un par de minutos en saber que llegaste.</p>
<p><strong>La cámara de frío de un campo o de un negocio.</strong> Cuando un aparato cambie → el termómetro <em>pase de</em> 8°, <em>por</em> 10 min seguidos. Con un teléfono viejo como hub, enchufado, suma <em>solo si</em> hay <strong>luz</strong>: en un corte te llega un solo aviso, el de la luz, y no dos. Una Raspberry o una PC no saben si hay luz: ahí no lo agregues.</p>
<p><strong>Llegó alguien al portón.</strong> Cuando un aparato cambie → la cámara del portón <em>detecte movimiento</em>, <em>solo si</em> <strong>la cámara ve</strong> una persona o un vehículo. Necesitas un hub en el lugar: <a href="{CAMERA_ES}">la cámara como sensor</a>.</p>

<h2>Consejos</h2>
<ul>
  <li>¿Tu aire o tu tele van por infrarrojo? Para estas rutinas necesitas un Broadlink, o un teléfono que quede apuntándoles.</li>
  <li>Nombra las escenas como las dirías: las vas a usar por voz más de lo que crees.</li>
  <li>Las rutinas que reaccionan a un aparato lo revisan cada medio minuto mientras DoSync está atento (hay una notificación fija).</li>
  <li>Para que las rutinas corran con tu teléfono fuera de casa, deja un <a href="../telefono-viejo-hub-domotica/">teléfono viejo en casa como hub</a>.</li>
</ul>
''',
    },
  },

  # ─── Avisos de seguridad ────────────────────────────────────────────────────
  {
    'key': 'security',
    'en': {
      'slug': 'smart-home-alerts-while-away',
      'title': 'Smart home alerts while you are away: power cuts, cameras and doors',
      'short': 'Alerts while you are away',
      'desc': "Get an alert if your home loses power or internet, if a security camera goes offline, or if the door opens while it's locked. What each alert covers, and what it doesn't.",
      'minutes': 3,
      'body': f'''
<p class="lead">The alerts that matter most are the ones you get when you're <em>not</em> home. Here are three you can set up in DoSync today, and an honest note on what each one can and can't tell you.</p>

<h2>First: you need a hub at home</h2>
<p>When you're out, your phone can't see the devices on your home network. Something has to stay home and watch: a <a href="../old-phone-smart-home-hub/">DoSync hub</a> (an old phone or a Raspberry Pi) using the encrypted relay. Its alerts reach your phone wherever you are: those with the <em>alarm</em> or <em>siren</em> sound in about a minute; the others, in about two.</p>

<h2>1. Your home lost power or internet</h2>
<p>This one isn't a routine: it's a switch. On your everyday phone, <em>Settings → DoSync hub</em>, turn on <strong>Alert me if contact with home is lost</strong>. Choose after how many minutes (5, 15 or 30) and the sound.</p>
<p>If the hub stops answering, your phone notices it from outside and alerts you: "Not responding since 14:32. It may be a power or internet outage at home". And another alert when contact is back.</p>
<p>If you use DoSync to watch over the place, set it to <strong>5 minutes</strong>: during a power or internet cut it's the only alert that reaches you in time, because the hub has no way out. To keep the other alerts going during a cut, plug the router and the hub (and the camera, if you like) into a small UPS: with the router and the hub on the same unbacked outlet, a cut silences everything.</p>
<p class="note">It can't tell a power cut from an internet cut: in both cases the house goes silent. And if your router and hub both stay up on batteries during a power cut, nothing goes silent, so there's no alert.</p>

<h2>2. A security camera went offline</h2>
<p>A routine with no scene: <em>+ New routine → When a device changes</em> → the camera → <strong>stops responding for 5 min</strong>, and change the 5 to 10 in the field below. Turn on <em>Alert me with a sound</em>, with a message like "Check the yard camera". With the <em>alarm</em> sound it plays even on silent.</p>
<p>The camera has to be on the hub (if you added it before you had one, hand it over in <em>Settings → DoSync hub → Choose which devices the hub controls</em>) so the hub checks it while you're away. Without a hub, your phone only checks it while it's on your home Wi-Fi.</p>

<h2>3. The door opened while it was locked</h2>
<p>Smart locks report whether they're locked or not, but none tells DoSync "someone forced me". What you can catch is something that should never happen: <strong>the door opening while the lock is locked</strong>.</p>
<ol class="steps">
  <li><em>+ New routine → When a device changes</em> → the door's sensor → <strong>opens</strong>.</li>
  <li>Under <em>Only if…</em> → <strong>+ A device</strong> → the lock → <strong>is closed</strong>.</li>
  <li>Turn on <em>Alert me with a sound</em> → <em>siren</em>, message "The front door opened while locked".</li>
</ol>
<p>You need a door/window sensor on that door (Zigbee, Shelly BLU, SwitchBot or Home Assistant) and a lock that reports its state. A simpler version, without the door sensor: alert when the lock <strong>opens</strong>, and you'll hear about every unlock while you're out.</p>

<h2>Good to know</h2>
<ul>
  <li>DoSync doesn't replace an alarm or a monitoring service: nobody watches your alerts but you, and they depend on there being power, Wi-Fi and internet at the place, and on your phone. If someone cuts the power or unplugs a device, the alert may come late or not at all. If you need to protect a place seriously, use it alongside an alarm.</li>
  <li>Alerts with the <em>alarm</em> or <em>siren</em> sound play even with the phone on silent, and get louder until you attend to them: on the notification, <strong>View</strong> opens the alert and <strong>Silence</strong> stops the sound. They may not play in "Do not disturb". The other sounds play once.</li>
  <li>When you open one of those alerts you can call emergency services (it opens the phone with the number already typed; it never calls on its own), sound a siren if you have one, or mark it as a <em>false alarm</em>.</li>
  <li>Every alert is kept in the <em>History</em> tab, under <em>Alerts</em>.</li>
  <li>If several phones are linked to the hub, the alert reaches all of them, and each one can <a href="../share-smart-home-with-family/#alerts">turn off the ones it doesn't want</a>.</li>
</ul>
<p>More ideas: <a href="{RECIPES_EN}">10 routines you can copy</a>.</p>
''',
    },
    'es': {
      'slug': 'avisos-de-seguridad-cuando-no-estas',
      'title': 'Avisos de seguridad cuando no estás en casa: cortes de luz, cámaras y puertas',
      'short': 'Avisos cuando no estás',
      'desc': 'Que te avise si la casa se queda sin luz o sin internet, si una cámara de seguridad se desconecta, o si la puerta se abre con la llave puesta. Qué cubre cada aviso y qué no.',
      'minutes': 3,
      'body': f'''
<p class="lead">Los avisos que más importan son los que te llegan cuando <em>no</em> estás en casa. Aquí van tres que puedes armar hoy en DoSync, con una nota honesta sobre qué te puede decir cada uno y qué no.</p>

<h2>Primero: necesitas un hub en casa</h2>
<p>Cuando estás afuera, tu teléfono no ve los aparatos de la red de tu casa. Algo tiene que quedarse vigilando: un <a href="../telefono-viejo-hub-domotica/">hub DoSync</a> (un teléfono viejo o una Raspberry Pi) con el relevo cifrado. Sus avisos te llegan donde estés: los de sonido <em>alarma</em> o <em>sirena</em>, en un minuto, más o menos; los demás, en unos dos.</p>

<h2>1. La casa se quedó sin luz o sin internet</h2>
<p>Este no es una rutina: es un interruptor. En tu teléfono de siempre, <em>Ajustes → Hub DoSync</em>, activa <strong>Avisarme si se pierde contacto con la casa</strong>. Elige después de cuántos minutos (5, 15 o 30) y el sonido.</p>
<p>Si el hub deja de responder, tu teléfono lo nota desde afuera y te avisa: "No responde desde las 14:32. Puede ser un corte de luz o de internet en la casa". Y otro aviso cuando vuelve el contacto.</p>
<p>Si usas DoSync para vigilar el lugar, ponle <strong>5 minutos</strong>: durante un corte de luz o de internet es el único aviso que te llega a tiempo, porque el hub no tiene por dónde avisar. Para que los demás avisos sigan saliendo en un corte, conecta el router y el hub (y la cámara, si quieres) a una UPS chica: con el router y el hub en el mismo enchufe sin respaldo, un corte deja todo mudo.</p>
<p class="note">No distingue un corte de luz de uno de internet: en los dos casos la casa queda muda. Y si el router y el hub siguen funcionando a batería durante un corte de luz, nada queda mudo, así que no hay aviso.</p>

<h2>2. Una cámara de seguridad se desconectó</h2>
<p>Una rutina sin escena: <em>+ Nueva rutina → Cuando un aparato cambie</em> → la cámara → <strong>deje de responder por 5 min</strong>, y cambia el 5 por 10 en el campo de abajo. Activa <em>Avisarme con un sonido</em>, con un mensaje como "Revisa la cámara del patio". Con el sonido <em>alarma</em> suena aunque el teléfono esté en silencio.</p>
<p>La cámara tiene que estar en el hub (si la agregaste antes de tenerlo, pásasela en <em>Ajustes → Hub DoSync → Elegir qué aparatos maneja el hub</em>) para que la revise mientras no estás. Sin hub, tu teléfono solo la revisa cuando está en el WiFi de tu casa.</p>

<h2>3. La puerta se abrió con la llave puesta</h2>
<p>Las cerraduras inteligentes informan si están cerradas o no, pero ninguna le dice a DoSync "me forzaron". Lo que sí puedes detectar es algo que no debería pasar nunca: <strong>que la puerta se abra mientras la cerradura está cerrada</strong>.</p>
<ol class="steps">
  <li><em>+ Nueva rutina → Cuando un aparato cambie</em> → el sensor de la puerta → <strong>se abra</strong>.</li>
  <li>En <em>Solo si…</em> → <strong>+ Un aparato</strong> → la cerradura → <strong>esté cerrado</strong>.</li>
  <li>Activa <em>Avisarme con un sonido</em> → <em>sirena</em>, con el mensaje "Se abrió la puerta del frente con llave".</li>
</ol>
<p>Necesitas un sensor de puerta en esa puerta (Zigbee, Shelly BLU, SwitchBot o Home Assistant) y una cerradura que informe su estado. Una versión más simple, sin sensor de puerta: que te avise cuando la cerradura <strong>se abra</strong>, y te enteras de cada vez que la abren mientras no estás.</p>

<h2>Bueno saber</h2>
<ul>
  <li>DoSync no reemplaza una alarma ni un servicio de monitoreo: tus avisos no los mira nadie más que tú, y dependen de que haya luz, WiFi e internet en el lugar y de tu teléfono. Si alguien corta la luz o desconecta un aparato, el aviso puede llegar tarde o no llegar. Si necesitas proteger un lugar en serio, úsalo junto a una alarma.</li>
  <li>Los avisos con sonido <em>alarma</em> o <em>sirena</em> suenan aunque el teléfono esté en silencio, y suben de volumen hasta que los atiendas: en la notificación, <strong>Ver</strong> abre el aviso y <strong>Silenciar</strong> corta el sonido. En "No molestar" pueden no sonar. Los demás sonidos suenan una vez.</li>
  <li>Al abrir uno de esos avisos puedes llamar a emergencias (abre el teléfono con el número ya escrito; nunca llama solo), hacer sonar una sirena si tienes, o marcarlo como <em>falsa alarma</em>.</li>
  <li>Todos los avisos quedan en la pestaña <em>Historial</em>, en <em>Avisos</em>.</li>
  <li>Si hay varios teléfonos vinculados al hub, el aviso les llega a todos, y cada uno puede <a href="../compartir-casa-inteligente-con-la-familia/#avisos">apagar los que no quiera</a>.</li>
</ul>
<p>Más ideas: <a href="{RECIPES_ES}">10 rutinas para copiar</a>.</p>
''',
    },
  },

  # ─── La cámara como sensor ──────────────────────────────────────────────────
  {
    'key': 'camera',
    'en': {
      'slug': 'security-camera-as-motion-sensor',
      'title': 'Your IP camera as a motion sensor: routines that react to what it sees',
      'short': 'The camera as a sensor',
      'desc': 'An IP camera can do more than show video: it can turn on a light, alert you only if it sees a person, or tell you a truck reached the gate. How to set it up, what it costs and where the photo goes.',
      'minutes': 7,
      'body': f'''
<p class="lead">Most IP cameras already detect motion. DoSync reads that signal and uses it like any other sensor: to turn something on, to send you an alert, or to do nothing if it was just the wind. In a home, a shop, a warehouse or a field, the idea is the same.</p>

<h2>What you need</h2>
<ul>
  <li><strong>A camera with ONVIF</strong> on your network. ONVIF is a common standard that most IP cameras support: if it's on the box, the manual or your camera's app, it works. On some cameras it's off by default, or it uses its own user that you create in the camera's app or web page.</li>
  <li><strong>The camera's user and password.</strong> It's not always the one on the label or your account in the brand's app: if DoSync says they're wrong, set a password of your own for the device from the camera's app or web page and use that one. Many cameras lock the user for a while after several wrong tries.</li>
  <li><strong>Motion detection turned on in the camera</strong>, from its app or web page, with its zone and schedule. DoSync doesn't detect motion by itself: it receives the alert the camera sends.</li>
  <li>The camera added in DoSync <strong>with its user and password</strong>. Without a user, DoSync can't read its alerts. When you save them, DoSync tests them: it tells you whether the camera sent a photo and its alerts, or turned them down. To change them later, tap the camera in <em>Devices</em> → <em>Change username and password</em>.</li>
  <li><strong>A <a href="{HUB_EN}">DoSync hub</a></strong> that stays at the place (a Raspberry Pi, a PC or a phone), with the camera on it. If you add the camera once you have the hub, it goes there by itself as soon as you save its user and password; if you already had it, hand it over in <em>Settings → DoSync hub → Choose which devices the hub controls</em>. Without a hub, the routine only works while your phone is on the place's Wi-Fi, and it can't look at the photo.</li>
</ul>
<p><strong>Test it:</strong> move in front of the camera and look at its card in DoSync: it should say <em>Motion</em>. If it doesn't change, the camera isn't sending its alerts; the routine editor also says so in red when you pick it.</p>
<p>The <strong>person</strong> alert only shows up if the camera sends it over ONVIF; many show it in their own app but only send "motion" over ONVIF. DoSync offers <em>sees a person</em> only once the camera has reported one. Cameras that only work through their brand's cloud (Ring, Wyze, Blink, Arlo and similar) don't talk to DoSync on your network. Google Nest cameras report motion through your Google account, but the hub can't look at their photo.</p>

<h2>Five ideas to mix</h2>
<p><strong>1. Hallway light at night.</strong> <em>+ New routine → When a device changes</em> → the camera → <strong>detects motion</strong>. Under <em>Only if…</em>, tap <strong>+ A time window</strong>: 22:00 to 06:00 (in the place's time, even if you're traveling). Scene: hallway light at 20%.</p>
<p><strong>2. Motion that lasts, not something passing by.</strong> Same trigger, and under <em>For how long</em> choose <strong>3 min in a row</strong>. It filters a shadow or a passing car's lights. Wind in the branches lasts too: for that, use <em>what a camera sees</em> (below).</p>
<p><strong>3. The shop after closing.</strong> Motion, <em>only if</em> between 21:00 and 08:00 <em>and</em> <strong>nobody is in</strong>. Alert with the <em>siren</em> sound. DoSync knows whether someone is there from the phones with DoSync linked to the hub, not from the camera: someone without the app doesn't count, and someone who leaves without their phone throws it off. In camera routines, a phone that's off or out of signal counts as <em>Away</em>, so you may get an extra alert. When you arrive, the hub takes a couple of minutes to know: end the time window a little before opening.</p>
<p><strong>4. A vehicle at the gate.</strong> Motion, <em>only if</em> <strong>the camera sees a vehicle</strong>. Normal alert: "Someone arrived at the gate". Useful in a field, a warehouse or a house with a long driveway.</p>
<p><strong>5. The dog got into the garden.</strong> Motion, <em>only if</em> the camera sees <strong>an animal</strong>. Scene: turn on the sprinkler for a minute, or just an alert.</p>
<p>The <em>+ Or when another device…</em> button lets one routine watch several cameras or sensors at once. If you also ask for <em>what a camera sees</em>, the hub looks at the photo from the camera that moved.</p>

<h2>Look at the photo before alerting</h2>
<p>Wind moves branches, and a camera that only detects motion will alert you for that too. With a hub, the routine can ask <strong>"only if the camera sees a person"</strong> (or an animal, or a vehicle). The hub listens to the camera's alerts all the time and, when motion comes in, takes a photo within a second or two and looks at it:</p>
<ul>
  <li><strong>With the hub's person detector:</strong> it runs on the hub itself, with no internet and no cost. There's nothing to install: a phone acting as hub already has it, and a Raspberry Pi or a PC downloads it on its own the first time (about 18 MB).</li>
  <li><strong>With AI:</strong> in <em>Settings → DoSync hub</em>, turn on <strong>Let the hub check camera photos with AI</strong>. If the detector already saw someone, it alerts without spending; if it doesn't see it or isn't sure, the AI decides, since it sees better far away and at night, and it adds a short sentence to the alert: "a person next to the gate".</li>
</ul>
<p>If the photo comes out blurred because the camera was turning, the hub takes another one. And something that was already there and hasn't moved, like a mailbox, a plant or a parked car, doesn't count as someone arriving.</p>
<p>If what you were looking for isn't in the photo, there's no alert. That filters branches and shadows, but it has a cost: a person far away, facing away, against the light or blurry at night may not show up, and then there's no alert either. If the motion goes on, the hub looks again every minute. When it can't tell, the alert says so: if the photo came out black or blank ("is the camera covered or turned?"), if the detector wasn't sure and there's no AI, or if the AI didn't answer clearly. If the hub can't look (no AI or detector, the camera gave no photo, or the AI's daily limit was reached), you choose: <strong>alert anyway</strong> (recommended) or <strong>don't alert</strong>.</p>
<p>For what you can't afford to miss, don't use this filter: use the camera's own person alert if it sends one, or alert on every motion during the hours that matter.</p>

<h2 id="zone">Only in a zone of the picture</h2>
<p>If the camera also sees the street, people walking by are people too. In the routine, under <em>Only if… the camera sees</em>, tap <strong>Only in a zone of the picture → Mark the zone</strong>: DoSync takes a photo, and you tap each corner of the part you care about, for example from the fence inwards. It alerts only if the person's feet (or the vehicle's wheels) are inside. It works the same with any camera, because the zone is drawn on the photo, not in the camera.</p>
<ul>
  <li><strong>Mark it with the camera in its final place.</strong> If you move it, mark the zone again.</li>
  <li><strong>Turn off the camera's automatic tracking and patrol</strong> in its own app: with the camera still, the zone always lands in the same place. If it turned, the hub notices: with an AI on the hub, it asks the AI where the person is; without one, it alerts just in case and says it couldn't tell.</li>
  <li><strong>Mark the ground,</strong> where someone would step, not the middle of the picture. Someone hidden from the waist down (behind a wall, a car) counts by the lowest part that shows.</li>
  <li>On a phone acting as hub, the zone needs an AI on the hub.</li>
</ul>

<h2 id="alert">When the alert arrives</h2>
<p>The notification brings the photo the hub looked at. Tap it to see it full size: the last word is yours, not the detector's. The photo also stays in <em>History</em>, in <em>Alerts</em>.</p>
<p>With the <em>alarm</em> or <em>siren</em> sound, the alert gets louder until you attend to it, with <strong>View</strong> and <strong>Silence</strong> on the notification. When you open it you can mark it as a false alarm, call emergency services (it opens the phone with the number already typed; it never calls on its own) or sound a siren, if you have one in DoSync. The other sounds play once.</p>
<p><strong>The camera as a siren.</strong> Some cameras let their speaker be used over the home network (ONVIF calls it the back channel). To find out if yours does, tap the camera on <em>Home</em>: if it can, <strong>Siren through the speaker</strong> is among its controls. DoSync checks when you save the camera's user and password, without making any noise, and the siren never sounds on its own: DoSync always asks you to confirm.</p>

<h2>At night and far away</h2>
<p>With infrared, the photo is black and white and the light reaches less. Beyond 8 or 10 meters, the detector struggles to see a person, especially with a wide-angle camera. Place the camera so what matters passes close by, or add a motion light. Cobwebs or rain in front of the infrared create motion all night: clean it, or shrink the detection zone in the camera's app.</p>

<h2>Look after the camera</h2>
<ul>
  <li>If the camera allows it, create a user for DoSync that isn't the administrator.</li>
  <li>A password of its own for each camera, not one you use anywhere else.</li>
  <li>Firmware up to date, from the brand's app or web page.</li>
  <li>Don't open the camera's ports on the router, and turn off UPnP on the camera: DoSync uses it from the place's network and, when you're away, through the hub.</li>
  <li>Give it a fixed IP in the router (a DHCP reservation): if it changes, DoSync can't find it.</li>
</ul>
<p>If a camera with routines stops sending its alerts for more than 10 minutes (the password changed, ONVIF was turned off, its clock drifted), the hub tells you: until it's back, those routines won't run.</p>

<h2>How much it costs</h2>
<p>With the detector, nothing. With your own AI key, each photo is billed like a message with an image (the hub shrinks it to 1280 px before sending it). For a camera that triggers 100 times a day, that's anywhere from cents to a few dollars a month, depending on the provider and the model. The AI only looks at the photos the detector isn't sure about. With the AI subscription of the Google Play version, each photo uses one credit. Either way, set a daily limit (100, 300 or 1000 photos) in the hub card; it also shows how many it checked today. The limit is for the AI: the detector keeps looking.</p>

<h2>Where the photo goes</h2>
<p>The hub keeps only the photo of what it alerts about, not one for every branch: on a Raspberry Pi or a PC, for 7 days and 300 photos at most; on a phone acting as hub, the last 20, until it restarts. Your phone asks the hub for it when the alert arrives, over an encrypted link, and doesn't save it. Members only see photos if you gave them permission for sensitive things. With the detector or with Ollama on a computer at the place, the photo never leaves it. With an AI in the cloud, it goes to that provider. The hub takes no photos unless a routine asks for one.</p>

<h2>Common questions</h2>
<ul>
  <li><strong>No internet at the place:</strong> the detector and the routines keep working; alerts reach you when the internet is back, or right away if you're on the place's Wi-Fi.</li>
  <li><strong>A camera that turns by itself</strong> (patrol or tracking) detects motion when it moves, and the photo may show somewhere else: turn that off in its app, above all if you marked a zone.</li>
  <li><strong>With pets:</strong> a dog or a cat doesn't count as a person; in a yard with pets, choose only <em>a person</em>.</li>
  <li><strong>How long it takes:</strong> with a hub, the photo is taken as soon as the camera reports. Alerts with the <em>alarm</em> or <em>siren</em> sound reach your phone in about a minute; the others, in about two.</li>
</ul>
<h2>What I tested it with</h2>
<p>I tested every step of this guide (connecting it, the photo, moving it, its motion alerts and the routines that use them) with an Imou camera, model IPC-K7CP-3H1WE. I mention it only so you know what it was tried on: it's not a recommendation, I have no relationship with the brand and I get nothing for naming it. Any camera with ONVIF should work the same way, although each brand names its menus differently.</p>

<h2>Safety, privacy and responsibility</h2>
<ul>
  <li><strong>It's not an alarm.</strong> DoSync doesn't replace an alarm or a monitoring service. Its alerts depend on there being power, Wi-Fi and internet at the place, on the camera sending its alerts, and on your phone: if someone cuts the power, covers the camera or unplugs it, the alert may come late or not at all. DoSync doesn't record either: for recordings, use the camera's memory card or recorder. If you need to protect a place seriously, use it alongside an alarm.</li>
  <li><strong>Your passwords.</strong> The camera's user and password are kept in your phone's secure storage (Android's Keystore), not in the backup, and they only travel to the camera on your network and, if you use one, to your hub over an encrypted link. They don't go to any server of mine.</li>
  <li><strong>Other people's privacy.</strong> A camera that sees the street, a neighbor's house or employees may be regulated where you live. Check the rules, let people know if needed, and point the camera only where you have a right to watch.</li>
  <li><strong>Your responsibility.</strong> DoSync is offered as is, without guarantees. You decide how to use it and what each routine does; I'm not responsible for damage or losses from an alert that didn't arrive, arrived late, or a routine that ran or didn't run.</li>
</ul>
<p>If a camera stops responding, see <a href="{OFFLINE_EN}">why a device stopped responding</a>.</p>
''',
    },
    'es': {
      'slug': 'camara-ip-como-sensor-de-movimiento',
      'title': 'Tu cámara IP como sensor de movimiento: rutinas que reaccionan a lo que ve',
      'short': 'La cámara como sensor',
      'desc': 'Una cámara IP sirve para más que mirar: puede prender una luz, avisarte solo si ve a una persona o decirte que llegó un camión al portón. Cómo armarlo, cuánto cuesta y adónde va la foto.',
      'minutes': 7,
      'body': f'''
<p class="lead">La mayoría de las cámaras IP ya detectan movimiento. DoSync lee ese aviso y lo usa como cualquier otro sensor: para prender algo, para avisarte, o para no hacer nada si fue el viento. En una casa, un local, un depósito o un campo, la idea es la misma.</p>

<h2>Qué necesitas</h2>
<ul>
  <li><strong>Una cámara con ONVIF</strong> en tu red. ONVIF es un estándar común que soportan la mayoría de las cámaras IP: si aparece en la caja, el manual o la app de tu cámara, sirve. En algunas viene apagado, o usa un usuario propio que se crea en la app o la página de la cámara.</li>
  <li><strong>El usuario y la contraseña de la cámara.</strong> No siempre es la de la etiqueta ni la de tu cuenta en la app de la marca: si DoSync te dice que son incorrectos, ponle una contraseña propia al aparato desde la app o la página de la cámara y usa esa. Muchas cámaras bloquean el usuario un rato después de varios intentos fallidos.</li>
  <li><strong>La detección de movimiento prendida en la cámara</strong>, desde su app o su página, con su zona y su horario. DoSync no detecta el movimiento por su cuenta: recibe el aviso que manda la cámara.</li>
  <li>La cámara agregada en DoSync <strong>con su usuario y contraseña</strong>. Sin usuario, DoSync no puede leer sus avisos. Al guardarlos, DoSync los prueba: te dice si la cámara mandó una foto y sus avisos, o si los rechazó. Para cambiarlos después, toca la cámara en <em>Aparatos</em> → <em>Cambiar usuario y contraseña</em>.</li>
  <li><strong>Un <a href="{HUB_ES}">hub DoSync</a></strong> que quede en el lugar (una Raspberry Pi, una PC o un teléfono), con la cámara en el hub. Si la agregas teniendo el hub, pasa sola apenas guardas su usuario y contraseña; si ya la tenías, pásasela en <em>Ajustes → Hub DoSync → Elegir qué aparatos maneja el hub</em>. Sin hub, la rutina solo anda mientras tu teléfono está en el WiFi del lugar, y no puede mirar la foto.</li>
</ul>
<p><strong>Pruébala:</strong> muévete frente a la cámara y mira su tarjeta en DoSync: tiene que decir <em>Movimiento</em>. Si no cambia, la cámara no está mandando sus avisos; el editor de rutinas también lo dice en rojo al elegirla.</p>
<p>El aviso de <strong>persona</strong> solo aparece si la cámara lo manda por ONVIF; muchas lo muestran en su propia app, pero por ONVIF mandan solo "movimiento". DoSync ofrece <em>vea a una persona</em> recién cuando la cámara avisó alguna. Las cámaras que solo van por la nube de su marca (Ring, Wyze, Blink, Arlo y parecidas) no le hablan a DoSync en tu red. Las Google Nest avisan movimiento con tu cuenta de Google, pero el hub no puede mirar su foto.</p>

<h2>Cinco ideas para combinar</h2>
<p><strong>1. La luz del pasillo de noche.</strong> <em>+ Nueva rutina → Cuando un aparato cambie</em> → la cámara → <strong>detecte movimiento</strong>. En <em>Solo si…</em>, toca <strong>+ Un horario</strong>: de 22:00 a 06:00 (con la hora del lugar, aunque estés de viaje). Escena: la luz del pasillo al 20 %.</p>
<p><strong>2. Movimiento que dura, no algo que pasa.</strong> El mismo disparador, y en <em>Que siga así</em> elige <strong>3 min seguidos</strong>. Filtra una sombra o las luces de un auto que pasa. El viento en las ramas también dura: para eso, usa <em>lo que ve una cámara</em> (más abajo).</p>
<p><strong>3. El local después de cerrar.</strong> Movimiento, <em>solo si</em> entre las 21:00 y las 08:00 <em>y</em> <strong>no hay nadie</strong>. Aviso con el sonido <em>sirena</em>. DoSync sabe si hay gente por los teléfonos con DoSync vinculados al hub, no por la cámara: alguien sin la app no cuenta, y quien sale sin su teléfono lo confunde. En las rutinas con cámara, un teléfono apagado o sin señal cuenta como <em>Fuera</em>, así que puede llegarte un aviso de más. Al llegar, el hub tarda un par de minutos en saberlo: termina el horario un poco antes de abrir.</p>
<p><strong>4. Un vehículo en el portón.</strong> Movimiento, <em>solo si</em> <strong>la cámara ve un vehículo</strong>. Aviso normal: "Llegó alguien al portón". Sirve en un campo, un depósito o una casa con un camino largo.</p>
<p><strong>5. El perro se metió en el jardín.</strong> Movimiento, <em>solo si</em> la cámara ve <strong>un animal</strong>. Escena: prender el riego un minuto, o solo un aviso.</p>
<p>El botón <em>+ O cuando otro aparato…</em> deja que una sola rutina vigile varias cámaras o sensores a la vez. Si además pides <em>lo que ve una cámara</em>, el hub mira la foto de la cámara que se movió.</p>

<h2>Mirar la foto antes de avisar</h2>
<p>El viento mueve las ramas, y una cámara que solo detecta movimiento también te avisa por eso. Con un hub, la rutina puede pedir <strong>"solo si la cámara ve una persona"</strong> (o un animal, o un vehículo). El hub escucha los avisos de la cámara todo el tiempo y, cuando llega el movimiento, saca una foto en uno o dos segundos y la mira:</p>
<ul>
  <li><strong>Con el detector de personas del hub:</strong> corre en el mismo hub, sin internet y sin costo. No hay que instalar nada: un teléfono que hace de hub ya lo trae, y una Raspberry Pi o una PC lo baja sola la primera vez (unos 18 MB).</li>
  <li><strong>Con IA:</strong> en <em>Ajustes → Hub DoSync</em>, activa <strong>Que el hub mire las fotos de las cámaras con IA</strong>. Si el detector ya vio a alguien, avisa sin gastar; si no lo ve o duda, decide la IA, que ve mejor de lejos y de noche, y suma al aviso una frase corta: "una persona junto al portón".</li>
</ul>
<p>Si la foto sale movida porque la cámara estaba girando, el hub saca otra. Y lo que ya estaba ahí y no se movió, como un buzón, una maceta o un auto estacionado, no cuenta como alguien que llega.</p>
<p>Si en la foto no está lo que buscabas, no hay aviso. Eso filtra las ramas y las sombras, pero tiene un costo: una persona muy lejos, de espaldas, a contraluz o borrosa de noche puede no aparecer, y entonces tampoco hay aviso. Si el movimiento sigue, el hub vuelve a mirar cada minuto. Cuando no se puede saber, el aviso lo dice: si la foto salió negra o pareja ("¿la cámara está tapada o girada?"), si el detector dudó y no hay IA, o si la IA no contestó claro. Si el hub no puede mirar (sin IA ni detector, la cámara no dio la foto, o llegó al tope del día de la IA), eliges tú: <strong>avisar igual</strong> (lo recomendado) o <strong>no avisar</strong>.</p>
<p>Para lo que no te puedes perder, no uses este filtro: usa el aviso de persona de la propia cámara si lo manda, o avisa con cada movimiento en el horario que importa.</p>

<h2 id="zona">Solo en una zona de la foto</h2>
<p>Si la cámara también ve la calle, quien pasa caminando también es una persona. En la rutina, en <em>Solo si… la cámara ve</em>, toca <strong>Solo en una zona de la foto → Marcar la zona</strong>: DoSync saca una foto y tocas cada esquina de la parte que te importa, por ejemplo de la reja para adentro. Avisa solo si los pies de la persona (o las ruedas del vehículo) quedan adentro. Funciona igual con cualquier cámara, porque la zona se marca sobre la foto y no en la cámara.</p>
<ul>
  <li><strong>Márcala con la cámara en su lugar definitivo.</strong> Si la mueves, marca la zona de nuevo.</li>
  <li><strong>Apaga el seguimiento automático y la patrulla de la cámara</strong> en su propia app: con la cámara quieta, la zona cae siempre en el mismo lugar. Si giró, el hub se da cuenta: con una IA en el hub, le pregunta a ella dónde está la persona; sin IA, avisa por las dudas y dice que no pudo saberlo.</li>
  <li><strong>Marca el piso,</strong> donde alguien pisaría, no el medio de la foto. De alguien tapado de la cintura para abajo (por una pared, un auto) cuenta la parte más baja que se ve.</li>
  <li>En un teléfono que hace de hub, la zona necesita una IA en el hub.</li>
</ul>

<h2 id="aviso">Cuando llega el aviso</h2>
<p>La notificación trae la foto que miró el hub. Tócala para verla grande: la última palabra es tuya, no del detector. La foto también queda en <em>Historial</em>, en <em>Avisos</em>.</p>
<p>Con el sonido <em>alarma</em> o <em>sirena</em>, el aviso sube de volumen hasta que lo atiendes, con <strong>Ver</strong> y <strong>Silenciar</strong> en la notificación. Al abrirlo puedes marcarlo como falsa alarma, llamar a emergencias (abre el teléfono con el número ya escrito; nunca llama solo) o hacer sonar una sirena, si tienes alguna en DoSync. Los demás sonidos suenan una vez.</p>
<p><strong>La cámara como sirena.</strong> Algunas cámaras dejan usar su parlante por la red de la casa (en ONVIF se llama canal de vuelta). Para saber si la tuya lo permite, tócala en <em>Casa</em>: si puede, entre sus controles aparece <strong>Sirena por el parlante</strong>. DoSync lo averigua cuando guardas el usuario y la contraseña de la cámara, sin hacer ruido, y la sirena nunca suena sola: DoSync siempre te pide confirmar.</p>

<h2>De noche y lejos</h2>
<p>Con infrarrojo, la foto sale en blanco y negro y la luz alcanza menos. A más de 8 o 10 metros, al detector le cuesta ver a una persona, sobre todo con una cámara de lente ancha. Ubica la cámara para que lo que te importa pase cerca, o suma una luz con sensor. Las telarañas o la lluvia delante del infrarrojo generan movimiento toda la noche: límpiala, o achica la zona de detección en la app de la cámara.</p>

<h2>Cuida la cámara</h2>
<ul>
  <li>Si la cámara lo permite, crea un usuario para DoSync que no sea el administrador.</li>
  <li>Una contraseña propia para cada cámara, que no uses en otro lado.</li>
  <li>Firmware al día, desde la app o la página de la marca.</li>
  <li>No abras puertos de la cámara en el router, y apaga UPnP en la cámara: DoSync la usa desde la red del lugar y, cuando estás afuera, a través del hub.</li>
  <li>Dale una IP fija en el router (una reserva DHCP): si cambia, DoSync deja de encontrarla.</li>
</ul>
<p>Si una cámara con rutinas deja de mandar sus avisos por más de 10 minutos (cambió la contraseña, se apagó ONVIF, su reloj quedó corrido), el hub te avisa: hasta que vuelva, esas rutinas no van a saltar.</p>

<h2>Cuánto cuesta</h2>
<p>Con el detector, nada. Con tu propia clave de IA, cada foto se cobra como un mensaje con imagen (el hub la achica a 1280 px antes de mandarla). Para una cámara que salta 100 veces por día, va de centavos a unos pocos dólares por mes, según el proveedor y el modelo. La IA solo mira las fotos donde el detector no está seguro. Con la suscripción de IA de la versión de Google Play, cada foto usa un crédito. En los dos casos, pon un tope por día (100, 300 o 1000 fotos) en la tarjeta del hub; ahí también ves cuántas miró hoy. El tope es de la IA: el detector sigue mirando.</p>

<h2>Adónde va la foto</h2>
<p>El hub guarda solo la foto de lo que avisa, no la de cada rama: en una Raspberry o una PC, 7 días y como mucho 300 fotos; en un teléfono que hace de hub, las últimas 20, hasta que se reinicia. Tu teléfono se la pide al hub cuando llega el aviso, por un enlace cifrado, y no la guarda. Los miembros ven las fotos solo si les diste permiso para lo delicado. Con el detector o con Ollama en una computadora del lugar, la foto no sale de ahí. Con una IA en la nube, va a ese proveedor. El hub no saca fotos si ninguna rutina lo pide.</p>

<h2>Preguntas comunes</h2>
<ul>
  <li><strong>Sin internet en el lugar:</strong> el detector y las rutinas siguen andando; los avisos te llegan cuando vuelve internet, o al momento si estás en el WiFi del lugar.</li>
  <li><strong>Una cámara que gira sola</strong> (patrulla o seguimiento) detecta movimiento al moverse, y la foto puede salir de otro lado: apágalo en su app, sobre todo si marcaste una zona.</li>
  <li><strong>Con mascotas:</strong> un perro o un gato no cuentan como persona; en un patio con mascotas, elige solo <em>una persona</em>.</li>
  <li><strong>Cuánto tarda:</strong> con hub, la foto sale apenas la cámara avisa. Los avisos con sonido <em>alarma</em> o <em>sirena</em> llegan a tu teléfono en un minuto, más o menos; los demás, en unos dos.</li>
</ul>
<h2>Con qué lo probé</h2>
<p>Probé cada paso de esta guía (conectarla, la foto, moverla, sus avisos de movimiento y las rutinas que los usan) con una cámara Imou, modelo IPC-K7CP-3H1WE. La menciono solo para que sepas con qué se probó: no es una recomendación, no tengo relación con la marca ni recibo nada por nombrarla. Cualquier cámara con ONVIF debería andar igual, aunque cada marca llama distinto a sus menús.</p>

<h2>Seguridad, privacidad y responsabilidad</h2>
<ul>
  <li><strong>No es una alarma.</strong> DoSync no reemplaza una alarma ni un servicio de monitoreo. Sus avisos dependen de que haya luz, WiFi e internet en el lugar, de que la cámara mande sus avisos, y de tu teléfono: si alguien corta la luz, tapa la cámara o la desconecta, el aviso puede llegar tarde o no llegar. DoSync tampoco graba: para tener la grabación, usa la tarjeta de memoria o el grabador de la cámara. Si necesitas proteger un lugar en serio, úsalo junto a una alarma.</li>
  <li><strong>Tus contraseñas.</strong> El usuario y la contraseña de la cámara se guardan en el almacenamiento seguro del teléfono (el Keystore de Android), no en el respaldo, y solo viajan a la cámara por tu red y, si usas uno, a tu hub por un enlace cifrado. No van a ningún servidor mío.</li>
  <li><strong>La privacidad de otros.</strong> Una cámara que ve la calle, la casa de un vecino o a empleados puede estar regulada donde vives. Revisa las reglas, avisa si hace falta, y apunta la cámara solo adonde tienes derecho a mirar.</li>
  <li><strong>Tu responsabilidad.</strong> DoSync se ofrece tal como está, sin garantías. Tú decides cómo usarlo y qué hace cada rutina; no me hago responsable de daños o pérdidas por un aviso que no llegó, llegó tarde, o una rutina que corrió o no corrió.</li>
</ul>
<p>Si una cámara deja de responder, mira <a href="{OFFLINE_ES}">por qué un aparato deja de responder</a>.</p>
''',
    },
  },

  # ─── Por qué un aparato deja de responder ───────────────────────────────────
  {
    'key': 'offline',
    'en': {
      'slug': 'why-a-smart-device-stopped-responding',
      'title': 'Why a smart device stopped responding: the device, a power cut, the Wi-Fi or the internet',
      'short': 'When something stops responding',
      'desc': 'When a camera, a sensor or a lock stops responding, DoSync tells you why if it can: only that device, a whole area, the Wi-Fi, the internet or the power. And alerts for power and internet cuts.',
      'minutes': 4,
      'body': f'''
<p class="lead">"The camera stopped responding" is worrying. "The camera stopped responding: the rest of the place responds, it was probably unplugged" is something you can act on. DoSync works out which one it is by asking everything else.</p>

<h2>How it finds out</h2>
<p>When a routine alerts you that a device stopped responding, the hub (or your phone, when it's on the place's Wi-Fi) checks right away:</p>
<ul>
  <li>whether the <strong>router</strong> answers;</li>
  <li>whether there's <strong>internet</strong>;</li>
  <li>whether the <strong>other devices</strong> answer, starting with the ones in the same room;</li>
  <li>the device's <strong>battery</strong>, if it reports it;</li>
  <li>and, on a phone acting as hub, whether it's still <strong>plugged in</strong>.</li>
</ul>

<h2>What the alert says</h2>
<ul>
  <li><strong>"Everything else at the place responds: it was unplugged, ran out of battery, or is out of WiFi range."</strong> Only that device went down.</li>
  <li><strong>"Everything else responds and its battery was low: it probably ran out."</strong></li>
  <li><strong>"Several devices in the same room went down at once…"</strong> It may be the power in that area, or a Wi-Fi repeater.</li>
  <li><strong>"Several devices went down at once while the router kept working…"</strong> It may be the power in part of the place.</li>
  <li><strong>"The router isn't responding: the WiFi went down or it was unplugged."</strong></li>
  <li><strong>"The internet went down; everything on the local network keeps working."</strong> Devices that depend on a brand's cloud stop; the local ones go on.</li>
  <li><strong>"The power went out at the place."</strong> Only a phone acting as hub, plugged into the wall, can tell.</li>
</ul>

<h2>Alerts for power, internet and Wi-Fi</h2>
<p>These aren't devices, but routines can watch them. <em>+ New routine → When a device changes</em>, and at the end of the list: <strong>Internet</strong>, <strong>The WiFi</strong> and, if the hub is a phone, <strong>The power</strong>. For example, <em>when the power goes out</em> → alert with the <em>alarm</em> sound; or <em>when the internet comes back</em> → a normal alert.</p>
<p class="note">The internet and Wi-Fi alerts take a minute or two: DoSync checks twice before telling you, so a few seconds without signal doesn't wake you up at night.</p>
<p>They also work as <em>only if…</em>: "when the freezer goes above −15°, <em>only if there is power</em>", so you aren't alerted twice for the same power cut.</p>
<p class="note">Knowing about the power needs a phone acting as hub, plugged in: a Raspberry Pi or a PC can't tell whether they're running on the mains or on a UPS. And if the router has no battery, a power cut also takes the internet down: the alert reaches you when the hub can reach the internet again.</p>

<h2>If the hub itself went off</h2>
<p>When the hub comes back after being off for more than 10 minutes, it tells you: <strong>"The hub was off. From 03:10 to 04:25: probably a power cut, or it was unplugged."</strong> To be alerted <em>while</em> it's off, turn on <em>Alert me if contact with home is lost</em> in <em>Settings → DoSync hub</em>: see <a href="{SECURITY_EN}">alerts while you are away</a>.</p>

<h2>Good to know</h2>
<ul>
  <li>Alerts with the <em>alarm</em> or <em>siren</em> sound reach your phone in about a minute; the others, in about two.</li>
  <li>The explanation is a best guess, not a certainty: a camera that rebooted for an update looks like one that was unplugged.</li>
</ul>
''',
    },
    'es': {
      'slug': 'por-que-un-aparato-deja-de-responder',
      'title': 'Por qué un aparato inteligente deja de responder: el aparato, la luz, el WiFi o internet',
      'short': 'Cuando algo deja de responder',
      'desc': 'Cuando una cámara, un sensor o una cerradura dejan de responder, DoSync te dice por qué si puede saberlo: solo ese aparato, todo un sector, el WiFi, internet o la luz. Y avisos de cortes de luz y de internet.',
      'minutes': 4,
      'body': f'''
<p class="lead">"La cámara dejó de responder" preocupa. "La cámara dejó de responder: el resto del lugar responde, probablemente la desenchufaron" es algo con lo que puedes hacer algo. DoSync averigua cuál es preguntándole a todo lo demás.</p>

<h2>Cómo lo averigua</h2>
<p>Cuando una rutina te avisa que un aparato dejó de responder, el hub (o tu teléfono, cuando está en el WiFi del lugar) revisa enseguida:</p>
<ul>
  <li>si responde el <strong>router</strong>;</li>
  <li>si hay <strong>internet</strong>;</li>
  <li>si responden los <strong>demás aparatos</strong>, empezando por los del mismo ambiente;</li>
  <li>la <strong>pila</strong> del aparato, si la informa;</li>
  <li>y, en un teléfono que hace de hub, si sigue <strong>enchufado</strong>.</li>
</ul>

<h2>Qué dice el aviso</h2>
<ul>
  <li><strong>"El resto del lugar responde: lo desenchufaron, se quedó sin pila o quedó lejos del WiFi."</strong> Se cayó solo ese aparato.</li>
  <li><strong>"El resto responde y su pila estaba baja: probablemente se quedó sin pila."</strong></li>
  <li><strong>"Se cayeron a la vez varios aparatos del mismo ambiente…"</strong> Puede ser la luz de ese sector o un repetidor de WiFi.</li>
  <li><strong>"Se cayeron a la vez varios aparatos, con el router andando…"</strong> Puede ser la luz de una parte del lugar.</li>
  <li><strong>"No responde el router: se cayó el WiFi o lo desenchufaron."</strong></li>
  <li><strong>"Se cortó internet; lo de la red del lugar sigue andando."</strong> Lo que depende de la nube de una marca se detiene; lo local sigue.</li>
  <li><strong>"Se cortó la luz en el lugar."</strong> Solo puede saberlo un teléfono que hace de hub, enchufado a la pared.</li>
</ul>

<h2>Avisos de luz, internet y WiFi</h2>
<p>No son aparatos, pero las rutinas pueden vigilarlos. <em>+ Nueva rutina → Cuando un aparato cambie</em>, y al final de la lista: <strong>Internet</strong>, <strong>El WiFi</strong> y, si el hub es un teléfono, <strong>La luz del lugar</strong>. Por ejemplo, <em>cuando se corte la luz</em> → aviso con el sonido <em>alarma</em>; o <em>cuando vuelva internet</em> → un aviso normal.</p>
<p class="note">Los avisos de internet y WiFi tardan uno o dos minutos: DoSync revisa dos veces antes de avisarte, así unos segundos sin señal no te despiertan de noche.</p>
<p>También sirven como <em>solo si…</em>: "cuando el freezer pase de −15°, <em>solo si hay luz</em>", para que no te avise dos veces por el mismo corte.</p>
<p class="note">Saber de la luz requiere un teléfono que hace de hub, enchufado: una Raspberry Pi o una PC no saben si andan con la luz de la red o con una UPS. Y si el router no tiene batería, un corte de luz también corta internet: el aviso te llega cuando el hub vuelve a tener internet.</p>

<h2>Si el que se apagó fue el hub</h2>
<p>Cuando el hub vuelve después de estar apagado más de 10 minutos, te lo cuenta: <strong>"El hub estuvo apagado. De 03:10 a 04:25: probablemente se cortó la luz, o lo desenchufaron."</strong> Para enterarte <em>mientras</em> está apagado, activa <em>Avisarme si se pierde contacto con la casa</em> en <em>Ajustes → Hub DoSync</em>: mira <a href="{SECURITY_ES}">avisos cuando no estás</a>.</p>

<h2>Bueno saber</h2>
<ul>
  <li>Los avisos con sonido <em>alarma</em> o <em>sirena</em> llegan a tu teléfono en un minuto, más o menos; los demás, en unos dos.</li>
  <li>La explicación es la más probable, no una certeza: una cámara que se reinició por una actualización se ve igual que una que desenchufaron.</li>
</ul>
''',
    },
  },

  # ─── Familia ────────────────────────────────────────────────────────────────
  {
    'key': 'family',
    'en': {
      'slug': 'share-smart-home-with-family',
      'title': 'Share your smart home with your family, without a shared account',
      'short': 'Your home for the whole family',
      'desc': 'Invite someone to your home with a one-time code, or link several phones to the same hub so everyone controls the same devices. No accounts, no passwords to share.',
      'minutes': 2,
      'body': '''
<p class="lead">Most smart home apps want everyone in the house to share one account, or to create several and juggle permissions. DoSync has no accounts at all, so sharing works differently: you send your home to another phone, encrypted.</p>

<h2>Option 1: invite someone (no hub)</h2>
<ol class="steps">
  <li>On your phone: <em>Settings → Homes → <strong>Invite someone</strong></em>. Share the message by WhatsApp, email or however you like.</li>
  <li>The other person installs DoSync and opens <em>Settings → Homes → <strong>Join with an invitation</strong></em>, and pastes the message.</li>
  <li>Done: they get your home with its devices, scenes and routines, and your connected accounts if you included them.</li>
</ol>
<ul>
  <li><strong>Only invite people you trust:</strong> you can't take the access back from the app. To cut it off, you have to change the passwords of the devices and accounts.</li>
  <li>If you have connected accounts, the app asks whether to include them: <em>With my accounts</em> or <em>Without my accounts</em>.</li>
  <li>Routines arrive turned off, so they don't run twice. Each person turns on the ones they want on their phone. Without a hub, each phone runs its own routines: if both of you turn on the same one, it runs twice. To have it run once, in one place, use a hub (below).</li>
  <li>Learned remotes travel too, radio ones included: whoever gets the invitation can open the gate from their phone (it still asks to confirm).</li>
  <li>The invitation travels encrypted: DoSync's server can't read it, and deletes it as soon as it's used, or after 7 days.</li>
  <li>Each invitation works for <strong>one person</strong>. For someone else, create another.</li>
  <li>It's a copy: if you later add a device, send a new invitation, or use a hub (below).</li>
</ul>

<h2>Option 2: everyone linked to the same hub</h2>
<p>If you have a <a href="../old-phone-smart-home-hub/">hub at home</a> (an old phone or a Raspberry Pi), each phone in the family links to it once, with the QR code or the 16-character code. From then on:</p>
<ul>
  <li>Everyone sees the same devices the hub controls, and changes reach every phone.</li>
  <li>Everyone can control them from outside the house, through the encrypted relay.</li>
  <li>You choose who is an <em>owner</em> and who is a <em>member</em>. Members use the devices but need your permission to open a lock or a gate, and you can unlink their phone whenever you want.</li>
  <li>Routines whose devices are all on the hub run there, so they don't depend on whose phone is home.</li>
</ul>

<h3 id="alerts">Who gets the alerts, and how to turn some off</h3>
<p>A routine with an alert is made once, by an owner, and runs on the hub. The alert reaches <strong>every linked phone</strong>, even if that phone has no routines of its own and the app is closed: with the <em>alarm</em> or <em>siren</em> sound in about a minute; the others, in about two.</p>
<p>If one doesn't matter to you, turn it off on your phone:</p>
<ol class="steps">
  <li>Tap the notification, or find the alert in <em>History</em>, under <em>Alerts</em>, and open it.</li>
  <li>Tap <strong>Don't alert me about this on this phone anymore</strong>.</li>
</ol>
<ul>
  <li>It only changes your phone. The routine keeps running and the others still get the alert.</li>
  <li>To turn it back on: <em>Settings → DoSync hub</em>, under <strong>Alerts you turned off on this phone</strong>.</li>
  <li>On the phone that made the routine this button doesn't appear: there you pause it or change its sound in <em>Routines</em>, for everyone.</li>
  <li>The hub's own alerts (it was off, or a camera stopped sending its alerts) can't be turned off this way.</li>
  <li>If your phone doesn't alert you, or alerts you late, check that DoSync has permission to send notifications and set its battery to <em>unrestricted</em>: otherwise Android puts it to sleep to save battery. In <em>Settings → DoSync hub</em> the app tells you if something is missing. While it's linked to a hub you'll see its persistent notification: that's what looks for the alerts.</li>
</ul>
<p class="note">To open the photo of a camera alert, a member needs the owner's permission: <em>Settings → DoSync hub</em>, on that phone's row, <strong>Can unlock locks and gates and disarm the alarm</strong>.</p>

<h3 id="rooms">Only some rooms, or only for a while</h3>
<p>When you link a member, the app asks <strong>What can they control?</strong> (the whole home, or <em>these rooms</em>) and <strong>Until when?</strong> (always, one day, one week or one month). It suits a guest, or someone who only needs their own room:</p>
<ul>
  <li>Devices in the other rooms don't show up on their phone, and the hub refuses any order for them.</li>
  <li>They get the alerts from their rooms and the ones about the whole home, like a power cut.</li>
  <li>When the time is up, the hub unlinks them on its own.</li>
  <li>To change it later: <em>Settings → DoSync hub</em>, on that phone's row, <strong>What they control</strong>.</li>
</ul>
<p class="note">If you also sent that person an invitation (Option 1), they have the keys to everything and this won't stop them.</p>

<h2>Which one?</h2>
<p>For a partner or flatmate who just wants to turn things on and off: the invitation is enough. For a family that wants to control the house from outside, or routines that never miss: the hub.</p>

<h2>Handing the home over to someone</h2>
<p>If you're moving out, selling or renting the place, and someone else takes over:</p>
<ol class="steps">
  <li>Send them an invitation (Option 1). When you create it, the app reminds you that the routines reach them turned off.</li>
  <li>Turn your routines off, and tell them to turn theirs on in <em>Routines</em>.</li>
  <li>With a hub: from your phone, <em>Settings → DoSync hub → <strong>Link another phone</strong></em>, choose <em>Owner</em> and show them the QR. Once their phone is linked, on yours tap <strong>Unlink the hub</strong>: your routines stop running on the hub.</li>
  <li>Then you can delete that home from your phone. Change the passwords of the accounts you included in the invitation, if they were yours.</li>
</ol>
''',
    },
    'es': {
      'slug': 'compartir-casa-inteligente-con-la-familia',
      'title': 'Comparte tu casa inteligente con la familia, sin una cuenta compartida',
      'short': 'Tu casa para toda la familia',
      'desc': 'Invita a alguien a tu hogar con un código de un solo uso, o vincula varios teléfonos al mismo hub para que todos manejen los mismos aparatos. Sin cuentas ni contraseñas compartidas.',
      'minutes': 2,
      'body': '''
<p class="lead">La mayoría de las apps de casa inteligente quieren que todos en la casa compartan una cuenta, o que creen varias y peleen con los permisos. DoSync no tiene cuentas, así que compartir funciona distinto: le mandas tu hogar a otro teléfono, cifrado.</p>

<h2>Opción 1: invitar a alguien (sin hub)</h2>
<ol class="steps">
  <li>En tu teléfono: <em>Ajustes → Hogares → <strong>Invitar a alguien</strong></em>. Comparte el mensaje por WhatsApp, correo o como quieras.</li>
  <li>La otra persona instala DoSync, abre <em>Ajustes → Hogares → <strong>Unirme con una invitación</strong></em> y pega el mensaje.</li>
  <li>Listo: recibe tu hogar con sus aparatos, escenas y rutinas, y tus cuentas conectadas si las incluiste.</li>
</ol>
<ul>
  <li><strong>Invita solo a gente de confianza:</strong> después no se le puede quitar el acceso desde la app. Para cortarlo hay que cambiar las contraseñas de los aparatos y de las cuentas.</li>
  <li>Si tienes cuentas conectadas, la app pregunta si las incluyes: <em>Con mis cuentas</em> o <em>Sin mis cuentas</em>.</li>
  <li>Las rutinas llegan apagadas, para que no corran dos veces. Cada uno prende las que quiera en su teléfono. Sin hub, cada teléfono corre sus rutinas: si los dos prenden la misma, corre dos veces. Para que corra una sola vez, en un solo lugar, el hub (abajo).</li>
  <li>También viajan los controles remotos aprendidos, los de radio incluidos: quien reciba la invitación puede abrir el portón desde su teléfono (igual le pide confirmar).</li>
  <li>La invitación viaja cifrada: el servidor de DoSync no puede leerla y la borra apenas se usa, o a los 7 días.</li>
  <li>Cada invitación sirve para <strong>una sola persona</strong>. Para otra, crea otra.</li>
  <li>Es una copia: si después agregas un aparato, manda una invitación nueva, o usa un hub (abajo).</li>
</ul>

<h2>Opción 2: todos vinculados al mismo hub</h2>
<p>Si tienes un <a href="../telefono-viejo-hub-domotica/">hub en casa</a> (un teléfono viejo o una Raspberry Pi), cada teléfono de la familia se vincula una vez, con el QR o el código de 16 caracteres. Desde ahí:</p>
<ul>
  <li>Todos ven los mismos aparatos que maneja el hub, y los cambios llegan a todos los teléfonos.</li>
  <li>Todos pueden manejarlos desde afuera de casa, por el relevo cifrado.</li>
  <li>Tú eliges quién es <em>dueño</em> y quién <em>miembro</em>. Los miembros usan los aparatos, pero necesitan tu permiso para abrir una cerradura o un portón, y puedes desvincular su teléfono cuando quieras.</li>
  <li>Las rutinas cuyos aparatos están todos en el hub corren ahí, así que no dependen de qué teléfono esté en casa.</li>
</ul>

<h3 id="avisos">A quién le llegan los avisos, y cómo apagar alguno</h3>
<p>Una rutina con aviso se crea una sola vez, desde el teléfono de un dueño, y la corre el hub. El aviso llega a <strong>todos los teléfonos vinculados</strong>, aunque ese teléfono no tenga rutinas propias y la app esté cerrada: con el sonido <em>alarma</em> o <em>sirena</em>, en un minuto, más o menos; los demás, en unos dos.</p>
<p>Si alguno no te interesa, apágalo en tu teléfono:</p>
<ol class="steps">
  <li>Toca la notificación, o busca el aviso en <em>Historial</em>, en <em>Avisos</em>, y ábrelo.</li>
  <li>Toca <strong>No avisarme más de esto en este teléfono</strong>.</li>
</ol>
<ul>
  <li>Cambia solo tu teléfono. La rutina sigue corriendo y a los demás les sigue llegando.</li>
  <li>Para volver a prenderlo: <em>Ajustes → Hub DoSync</em>, en <strong>Avisos que apagaste en este teléfono</strong>.</li>
  <li>En el teléfono que creó la rutina ese botón no aparece: ahí se pausa o se le cambia el sonido en <em>Rutinas</em>, para todos.</li>
  <li>Los avisos del propio hub (estuvo apagado, o una cámara dejó de mandar los suyos) no se apagan así.</li>
  <li>Si tu teléfono no te avisa, o avisa tarde, revisa que DoSync tenga permiso para mandar notificaciones y déjalo <em>sin restricciones</em> de batería: si no, Android lo duerme para ahorrar. En <em>Ajustes → Hub DoSync</em> la app te dice si falta algo. Mientras esté vinculado a un hub, ves su notificación fija: es la que busca los avisos.</li>
</ul>
<p class="note">Para abrir la foto del aviso de una cámara, un miembro necesita permiso del dueño: <em>Ajustes → Hub DoSync</em>, en la fila de ese teléfono, <strong>Puede abrir cerraduras, portones y desarmar la alarma</strong>.</p>

<h3 id="cuartos">Solo algunos cuartos, o solo por un tiempo</h3>
<p>Al vincular a un miembro, la app pregunta <strong>¿Qué puede manejar?</strong> (toda la casa, o <em>estos cuartos</em>) y <strong>¿Hasta cuándo?</strong> (siempre, un día, una semana o un mes). Sirve para un invitado, o para alguien que solo necesita su cuarto:</p>
<ul>
  <li>Los aparatos de los demás cuartos no aparecen en su teléfono, y el hub rechaza cualquier orden para ellos.</li>
  <li>Recibe los avisos de sus cuartos y los de toda la casa, como un corte de luz.</li>
  <li>Cuando se cumple el plazo, el hub lo desvincula solo.</li>
  <li>Para cambiarlo después: <em>Ajustes → Hub DoSync</em>, en la fila de ese teléfono, <strong>Qué maneja</strong>.</li>
</ul>
<p class="note">Si además le mandaste una invitación (opción 1), tiene las claves de todo y esto no lo frena.</p>

<h2>¿Cuál conviene?</h2>
<p>Para tu pareja o alguien con quien vives, que solo quiere prender y apagar cosas: alcanza con la invitación. Para una familia que quiere manejar la casa desde afuera, o rutinas que no fallen nunca: el hub.</p>

<h2>Dejarle la casa a otra persona</h2>
<p>Si te mudas, vendes o alquilas el lugar, y otra persona se queda con la casa:</p>
<ol class="steps">
  <li>Mándale una invitación (opción 1). Al crearla, la app te recuerda que las rutinas le llegan apagadas.</li>
  <li>Apaga tus rutinas y dile que prenda las suyas en <em>Rutinas</em>.</li>
  <li>Con un hub: desde tu teléfono, <em>Ajustes → Hub DoSync → <strong>Vincular otro teléfono</strong></em>, elige <em>Dueño</em> y muéstrale el QR. Cuando su teléfono quede vinculado, en el tuyo toca <strong>Desvincular el hub</strong>: tus rutinas dejan de correr en el hub.</li>
  <li>Después puedes borrar ese hogar de tu teléfono. Si en la invitación iban cuentas tuyas, cámbiales la contraseña.</li>
</ol>
''',
    },
  },

  # ─── Varias casas y respaldo ────────────────────────────────────────────────
  {
    'key': 'homes',
    'en': {
      'slug': 'several-homes-and-backup',
      'title': 'Several homes in one app, and how to back up your smart home',
      'short': 'Several homes and backups',
      'desc': 'Your house and the beach house in one app, each with its own devices, routines and clock. And how to move everything to a new phone with an encrypted backup.',
      'minutes': 3,
      'body': '''
<p class="lead">Your house, the beach house, your parents' place: DoSync keeps each one as a separate home, with its own devices, scenes and routines. And when you change phones, you take its devices, scenes, routines and accounts with you in one encrypted text.</p>

<h2>Add another home</h2>
<ol class="steps">
  <li><em>Settings → Homes → <strong>+ New home</strong></em>, and give it a name ("Beach house").</li>
  <li>Switch to it and add its devices as usual. Each home has its own devices, scenes and routines.</li>
  <li>Switch between homes from the same Homes card. Everything stays only on your phone.</li>
</ol>

<h2>Routines on the home's own time</h2>
<p>Each home's routines run on that home's clock: the Homes card shows it (<em>Home time: …</em>). If you're at a home in another time zone, or you moved, tap <strong>Use this phone's</strong> next to it. Don't do it when you're just traveling: your routines back home would shift.</p>

<h2>Back up your home</h2>
<p>DoSync stores everything on your phone, never on a server of ours. So the backup is up to you, and it takes a minute:</p>
<ol class="steps">
  <li><em>Settings → Homes → Move this home to another phone → <strong>Create backup</strong></em>.</li>
  <li>Choose a password (8 characters or more) and tap <em>Create and share</em>. You get a text that starts with DOSYNC, encrypted with that password: save it in a document or email it to yourself. It's a long text: check that it isn't cut off.</li>
  <li><strong>Keep the password.</strong> Without it the backup can't be opened, not even by us.</li>
</ol>

<h2>Automatic copies: go back to how it was</h2>
<p>Besides that, the phone keeps copies on its own: before each app update, before a change, and one a day. The last 5 are kept. If something went wrong, open <em>Settings → Homes → <strong>Go back to how it was</strong></em>, pick one and tap <strong>Go back</strong>: that home's devices, scenes and routines go back to how they were. What you have now is saved too, in case you change your mind.</p>
<p>Those copies are encrypted with a key that never leaves the phone, so they're for going back on that phone. To move your home to another phone, use the backup with a password.</p>
<p>A DoSync hub keeps its own copies, with the same rules. To see them and go back to one, on the hub: <code>sudo dosync-hub volver</code></p>
<!--voice-video:backups-->

<h2>Move to a new phone</h2>
<p>On the new phone, install DoSync and go to <em>Settings → Homes → Move this home to another phone → <strong>Restore</strong></em>, paste the text and type the password. It replaces that phone's devices, scenes and routines with the backup's, accounts included.</p>
<p class="note">The backup is of the home you're in. With several homes, make one per home.</p>
<p>What doesn't travel and you have to set up again: the link to the hub, the AI key, the app lock and the preferences. Android TV, Fire TV and Bosch devices have to be paired again.</p>
<p class="note">Routines arrive turned on. If you'll keep using the old phone, turn them off on one of the two, or they'll run twice.</p>
<p>Lost your phone? <a href="../new-or-lost-phone/">What to do with the hub and your accounts</a>.</p>
''',
    },
    'es': {
      'slug': 'varias-casas-y-respaldo',
      'title': 'Varias casas en una app, y cómo respaldar tu casa inteligente',
      'short': 'Varias casas y respaldo',
      'desc': 'Tu casa y la casa de la playa en una app, cada una con sus aparatos, rutinas y su propia hora. Y cómo pasar todo a un teléfono nuevo con un respaldo cifrado.',
      'minutes': 3,
      'body': '''
<p class="lead">Tu casa, la casa de la playa, la de tus padres: DoSync guarda cada una como un hogar aparte, con sus aparatos, escenas y rutinas. Y cuando cambias de teléfono, te llevas los aparatos, las escenas, las rutinas y las cuentas en un solo texto cifrado.</p>

<h2>Agregar otro hogar</h2>
<ol class="steps">
  <li><em>Ajustes → Hogares → <strong>+ Nuevo hogar</strong></em>, y ponle nombre ("Casa de la playa").</li>
  <li>Cámbiate a ese hogar y agrega sus aparatos como siempre. Cada hogar tiene sus propios aparatos, escenas y rutinas.</li>
  <li>Pasa de un hogar a otro desde la misma tarjeta Hogares. Todo queda solo en tu teléfono.</li>
</ol>

<h2>Rutinas con la hora de cada casa</h2>
<p>Las rutinas de cada hogar corren con la hora de esa casa: la tarjeta Hogares la muestra (<em>Hora de la casa: …</em>). Si estás en un hogar de otra zona horaria, o te mudaste, toca <strong>Usar la de este teléfono</strong> al lado. No lo hagas si solo estás de viaje: se correrían las rutinas de tu casa.</p>

<h2>Respaldar tu casa</h2>
<p>DoSync guarda todo en tu teléfono, nunca en un servidor nuestro. Así que el respaldo lo haces tú, y lleva un minuto:</p>
<ol class="steps">
  <li><em>Ajustes → Hogares → Llevar este hogar a otro teléfono → <strong>Crear respaldo</strong></em>.</li>
  <li>Elige una contraseña (8 caracteres o más) y toca <em>Crear y compartir</em>. Te queda un texto que empieza con DOSYNC, cifrado con esa contraseña: guárdalo en un documento o mándatelo por correo. Es un texto largo: revisa que no se corte.</li>
  <li><strong>Guarda la contraseña.</strong> Sin ella el respaldo no se puede abrir, ni siquiera nosotros.</li>
</ol>

<h2>Copias automáticas: volver a como estaba</h2>
<p>Además, el teléfono guarda copias solo: antes de cada actualización de la app, antes de un cambio y una por día. Quedan las últimas 5. Si algo salió mal, abre <em>Ajustes → Hogares → <strong>Volver a como estaba</strong></em>, elige una y toca <strong>Volver atrás</strong>: los aparatos, escenas y rutinas de ese hogar vuelven a como estaban. Lo de ahora también queda guardado, por si te arrepientes.</p>
<p>Esas copias van cifradas con una clave que no sale del teléfono, así que sirven para volver atrás en él. Para llevar tu casa a otro teléfono, usa el respaldo con contraseña.</p>
<p>Un hub DoSync guarda sus propias copias, con las mismas reglas. Para verlas y volver a una, en el hub: <code>sudo dosync-hub volver</code></p>
<!--voice-video:backups-->

<h2>Pasar todo a un teléfono nuevo</h2>
<p>En el teléfono nuevo, instala DoSync y ve a <em>Ajustes → Hogares → Llevar este hogar a otro teléfono → <strong>Restaurar</strong></em>, pega el texto y escribe la contraseña. Reemplaza los aparatos, escenas y rutinas de ese teléfono por los del respaldo, cuentas incluidas.</p>
<p class="note">El respaldo es del hogar en el que estás. Si tienes varios, haz uno por hogar.</p>
<p>Lo que no viaja y tienes que volver a poner: el vínculo con el hub, la clave de IA, el bloqueo de la app y las preferencias. Las teles con Android TV, los Fire TV y Bosch se emparejan otra vez.</p>
<p class="note">Las rutinas llegan prendidas. Si vas a seguir usando el teléfono anterior, apágalas en uno de los dos: si no, corren dos veces.</p>
<p>¿Perdiste el teléfono? <a href="../cambiar-o-perder-el-telefono/">Qué hacer con el hub y tus cuentas</a>.</p>
''',
    },
  },
]
