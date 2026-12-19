"""Second batch of guides: scenes and routines, ten ready-made routines, family, several homes.

Same shape as content.py. Every step was checked against the app's own labels (src/i18n in
dosync-app) and the routine form on the emulator: triggers are a time (with days), sunrise or
sunset (with an offset), arriving, leaving, and a device changing; any of them can add "only if".
"""

ROUTINES_ES = '../escenas-y-rutinas-explicado-facil/'
ROUTINES_EN = '../smart-home-scenes-and-routines-explained/'
RECIPES_ES = '../10-rutinas-para-tu-casa-inteligente/'
RECIPES_EN = '../10-smart-home-routines-to-copy/'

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
<p>Any routine can add <strong>"only if…"</strong>: "when I get home, turn on the AC, <em>only if</em> it's above 26°".</p>

<h2>Alerts instead of (or as well as) a scene</h2>
<p>Turn on <strong>Alert me with a sound</strong> and the routine sends you a notification with a message of your own, for example "The fridge is warming up". The <em>alarm</em> and <em>siren</em> sounds play even with the phone on silent. For routines that react to a device, the alert can repeat every 5, 15, 30 or 60 minutes while the problem lasts.</p>

<h2>So routines don't fall asleep</h2>
<p>Android pauses apps to save battery, and a routine could run late. Once you have an active routine, the Routines tab shows <em>Keep routines from sleeping</em>: tap <strong>Open battery settings</strong> and set DoSync to <em>Unrestricted</em>, and allow exact alarms. It uses little battery: with timed routines, DoSync only wakes up when one is due. If a routine watches a device, it checks it every half minute and uses a bit more.</p>
<h2>Phone or hub: where routines run</h2>
<p>Routines run on your phone. When the phone leaves home, the ones that need your home network go with it. With a <a href="../old-phone-smart-home-hub/">hub at home</a> (an old phone or a Raspberry Pi), many of them move to the hub <strong>by themselves</strong>: there's no button to send them.</p>
<ul>
  <li><strong>They move to the hub:</strong> routines <em>at a time</em> (fixed, sunrise or sunset) and <em>when a device changes</em>, as long as <strong>all their devices</strong> are handed over to the hub: the scene's, the one being watched and the one in "only if…". Alert-only routines move too if the device they watch is on the hub, and the alert reaches you away from home.</li>
  <li><strong>They stay on the phone:</strong> <em>When I get home</em> and <em>When I leave</em> (only your phone knows where it is), routines with a device the hub doesn't have, and a time reminder that only alerts without watching a device (on the phone it rings right on time).</li>
</ul>
<p>To move a routine, hand over its devices: <em>Settings → DoSync hub → Choose which devices the hub controls</em>. The hub card then says "The hub runs N routines by itself, even with the phone off". Meanwhile the phone skips those, so nothing runs twice. Only the hub's owner hands it routines, and each owner's routines are kept apart.</p>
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
<p>Cualquier rutina puede llevar <strong>"solo si…"</strong>: "al llegar a casa, prende el aire, <em>solo si</em> hace más de 26°".</p>

<h2>Avisos en vez de (o además de) una escena</h2>
<p>Activa <strong>Avisarme con un sonido</strong> y la rutina te manda una notificación con tu propio mensaje, por ejemplo "Se está calentando el refrigerador". Los sonidos <em>alarma</em> y <em>sirena</em> suenan aunque el teléfono esté en silencio. En las rutinas que reaccionan a un aparato, el aviso puede repetirse cada 5, 15, 30 o 60 minutos mientras siga pasando.</p>

<h2>Que las rutinas no se duerman</h2>
<p>Android pausa las apps para ahorrar batería, y una rutina podría correr tarde. Cuando tienes una rutina activa, en la pestaña Rutinas aparece <em>Que las rutinas no se duerman</em>: toca <strong>Abrir ajustes de batería</strong> y deja a DoSync <em>Sin restricciones</em>, y permite las alarmas exactas. Gasta poco: con rutinas por hora, DoSync solo se despierta cuando toca. Si una rutina vigila un aparato, lo revisa cada medio minuto y gasta algo más.</p>
<h2>Teléfono o hub: dónde corren las rutinas</h2>
<p>Las rutinas corren en tu teléfono. Cuando el teléfono sale de casa, las que necesitan la red de tu casa se van con él. Con un <a href="../telefono-viejo-hub-domotica/">hub en casa</a> (un teléfono viejo o una Raspberry Pi), muchas pasan al hub <strong>solas</strong>: no hay un botón para enviarlas.</p>
<ul>
  <li><strong>Pasan al hub:</strong> las rutinas <em>a una hora</em> (fija, al amanecer o al atardecer) y <em>cuando un aparato cambie</em>, siempre que <strong>todos sus aparatos</strong> estén pasados al hub: los de la escena, el que vigila y el del "solo si…". Las que solo avisan también pasan si el aparato que vigilan está en el hub, y el aviso te llega aunque estés afuera.</li>
  <li><strong>Quedan en el teléfono:</strong> <em>Al llegar a casa</em> y <em>Al irme</em> (solo tu teléfono sabe dónde está), las que usan algún aparato que el hub no tiene, y un recordatorio por hora que solo avisa sin vigilar un aparato (en el teléfono suena justo a la hora).</li>
</ul>
<p>Para pasar una rutina, pásale sus aparatos: <em>Ajustes → Hub DoSync → Elegir qué aparatos maneja el hub</em>. La tarjeta del hub va a decir "El hub corre N rutinas solo, aunque el teléfono esté apagado". Mientras tanto, el teléfono se saltea esas, así nada corre dos veces. Solo el dueño del hub le pasa rutinas, y las de cada dueño se guardan aparte.</p>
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
<p><strong>Scene "arriving":</strong> living room light on, AC on at 23°. <strong>Routine:</strong> When I get home, with <em>Add "only if…"</em> → the temperature goes above 26°. You need something that reports the temperature: a Wi-Fi AC or a sensor (an infrared AC doesn't report it).</p>

<h2>5. Gentle wake-up</h2>
<p><strong>Scene "morning":</strong> bedroom light at 30% in warm white, blinds open. <strong>Routine:</strong> At a time → 7:00, Monday to Friday. For 30% and warm white, create the scene with <strong>By typing</strong>: "bedroom light to 30% in warm white and open the blinds".</p>

<h2>6. Movie night</h2>
<p><strong>Scene "movie":</strong> with <strong>By typing</strong>: "living room light to 10%, turn off the bedroom light and turn on the TV". Name the lights you want off: without AI, DoSync doesn't understand "the rest". No routine: you just say <span class="say">movie</span> One of the handiest scenes to have.</p>

<h2>7. Window open, AC off</h2>
<p><strong>Scene "AC off":</strong> turn off the AC. <strong>Routine:</strong> When a device changes → the window sensor <em>opens</em>. You need a door/window sensor (Zigbee2MQTT, Shelly BLU, SwitchBot or Home Assistant).</p>

<h2>8. The washing machine is done</h2>
<p><strong>Routine with no scene:</strong> When a device changes → the washing machine's plug, <em>power goes below</em> 5 W. Turn on <em>Alert me with a sound</em>, message "The washing machine is done". You need a plug that measures power and reports it to DoSync through Zigbee2MQTT, Home Assistant, Hubitat or Homey; Shelly and Tapo Wi-Fi plugs don't report it yet. If the machine pauses mid-cycle, the alert may come early: lower the number.</p>

<h2>9. The fridge is warming up</h2>
<p><strong>Routine with no scene:</strong> When a device changes → a temperature sensor inside the fridge <em>goes outside</em> 1–7° (tap that option first: the two numbers to change appear then). Alert with the <em>alarm</em> sound, repeating every 15 minutes while it lasts. It works the same for a wine cellar or a baby's room.</p>

<h2>10. A camera stopped responding</h2>
<p><strong>Routine with no scene:</strong> When a device changes → the camera <em>stops responding for</em> 10 min. Alert "Check the yard camera". Useful for knowing a camera lost power or Wi-Fi.</p>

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
<p><strong>Escena "llegada":</strong> prende la luz del living y el aire en 23°. <strong>Rutina:</strong> Al llegar a casa, con <em>Agregar "solo si…"</em> → la temperatura pase de 26°. Necesitas algo que informe la temperatura: un aire con WiFi o un sensor (un aire por infrarrojo no la informa).</p>

<h2>5. Despertar suave</h2>
<p><strong>Escena "mañana":</strong> la luz del cuarto al 30 % en blanco cálido, las persianas abiertas. <strong>Rutina:</strong> A una hora → 7:00, de lunes a viernes. Para el 30 % y el blanco cálido, crea la escena con <strong>Escribiendo</strong>: "luz del cuarto al 30 % en blanco cálido y abre las persianas".</p>

<h2>6. Noche de película</h2>
<p><strong>Escena "cine":</strong> con <strong>Escribiendo</strong>: "luz del living al 10 %, apaga las luces del cuarto y prende la tele". Nombra las luces que quieres apagar: sin IA, DoSync no entiende "el resto". Sin rutina: dices <span class="say">cine</span> y listo. Es de las escenas más prácticas.</p>

<h2>7. Ventana abierta, aire apagado</h2>
<p><strong>Escena "aire apagado":</strong> apaga el aire. <strong>Rutina:</strong> Cuando un aparato cambie → el sensor de la ventana <em>se abra</em>. Necesitas un sensor de puerta o ventana (Zigbee2MQTT, Shelly BLU, SwitchBot o Home Assistant).</p>

<h2>8. Terminó la lavadora</h2>
<p><strong>Rutina sin escena:</strong> Cuando un aparato cambie → el enchufe de la lavadora, <em>potencia baje de</em> 5 W. Activa <em>Avisarme con un sonido</em>, con el mensaje "Terminó la lavadora". Necesitas un enchufe que mida consumo y le pase el dato a DoSync por Zigbee2MQTT, Home Assistant, Hubitat o Homey; los enchufes WiFi Shelly y Tapo todavía no se lo pasan. Si la lavadora hace pausas, el aviso puede sonar antes del final: baja el número.</p>

<h2>9. Se está calentando el refrigerador</h2>
<p><strong>Rutina sin escena:</strong> Cuando un aparato cambie → un sensor de temperatura dentro del refrigerador <em>salga de</em> 1–7° (toca primero esa opción: ahí aparecen los dos números para cambiar). Aviso con el sonido <em>alarma</em>, repetido cada 15 minutos mientras siga pasando. Sirve igual para una cava de vinos o el cuarto de un bebé.</p>

<h2>10. Una cámara dejó de responder</h2>
<p><strong>Rutina sin escena:</strong> Cuando un aparato cambie → la cámara <em>deje de responder por</em> 10 min. Aviso "Revisa la cámara del patio". Sirve para enterarte de que una cámara se quedó sin luz o sin WiFi.</p>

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
<p>When you're out, your phone can't see the devices on your home network. Something has to stay home and watch: a <a href="../old-phone-smart-home-hub/">DoSync hub</a> (an old phone or a Raspberry Pi) using the encrypted relay. Its alerts reach your phone wherever you are, within about two minutes.</p>

<h2>1. Your home lost power or internet</h2>
<p>This one isn't a routine: it's a switch. On your everyday phone, <em>Settings → DoSync hub</em>, turn on <strong>Alert me if contact with home is lost</strong>. Choose after how many minutes (5, 15 or 30) and the sound.</p>
<p>If the hub stops answering, your phone notices it from outside and alerts you: "Not responding since 14:32. It may be a power or internet outage at home". And another alert when contact is back.</p>
<p class="note">It can't tell a power cut from an internet cut: in both cases the house goes silent. And if your router and hub both stay up on batteries during a power cut, nothing goes silent, so there's no alert.</p>

<h2>2. A security camera went offline</h2>
<p>A routine with no scene: <em>+ New routine → When a device changes</em> → the camera → <strong>stops responding for</strong> 10 min. Turn on <em>Alert me with a sound</em>, with a message like "Check the yard camera". With the <em>alarm</em> sound it plays even on silent.</p>
<p>Hand the camera over to the hub (<em>Settings → DoSync hub → Choose which devices the hub controls</em>) so the hub checks it while you're away. Without a hub, your phone only checks it while it's on your home Wi-Fi.</p>

<h2>3. The door opened while it was locked</h2>
<p>Smart locks report whether they're locked or not, but none tells DoSync "someone forced me". What you can catch is something that should never happen: <strong>the door opening while the lock is locked</strong>.</p>
<ol class="steps">
  <li><em>+ New routine → When a device changes</em> → the door's sensor → <strong>opens</strong>.</li>
  <li><em>Add "only if…"</em> → the lock → <strong>is closed</strong>.</li>
  <li>Turn on <em>Alert me with a sound</em> → <em>siren</em>, message "The front door opened while locked".</li>
</ol>
<p>You need a door/window sensor on that door (Zigbee2MQTT, Shelly BLU, SwitchBot or Home Assistant) and a lock that reports its state. A simpler version, without the door sensor: alert when the lock <strong>opens</strong>, and you'll hear about every unlock while you're out.</p>

<h2>Good to know</h2>
<ul>
  <li>DoSync isn't a monitored alarm system: nobody watches your alerts but you.</li>
  <li>Alerts with the <em>alarm</em> or <em>siren</em> sound play even with the phone on silent, and repeat until you open them. They don't play in "Do not disturb".</li>
  <li>Every alert is kept in the <em>History</em> tab, under <em>Alerts</em>.</li>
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
<p>Cuando estás afuera, tu teléfono no ve los aparatos de la red de tu casa. Algo tiene que quedarse vigilando: un <a href="../telefono-viejo-hub-domotica/">hub DoSync</a> (un teléfono viejo o una Raspberry Pi) con el relevo cifrado. Sus avisos te llegan donde estés, en unos dos minutos.</p>

<h2>1. La casa se quedó sin luz o sin internet</h2>
<p>Este no es una rutina: es un interruptor. En tu teléfono de siempre, <em>Ajustes → Hub DoSync</em>, activa <strong>Avisarme si se pierde contacto con la casa</strong>. Elige después de cuántos minutos (5, 15 o 30) y el sonido.</p>
<p>Si el hub deja de responder, tu teléfono lo nota desde afuera y te avisa: "No responde desde las 14:32. Puede ser un corte de luz o de internet en la casa". Y otro aviso cuando vuelve el contacto.</p>
<p class="note">No distingue un corte de luz de uno de internet: en los dos casos la casa queda muda. Y si el router y el hub siguen funcionando a batería durante un corte de luz, nada queda mudo, así que no hay aviso.</p>

<h2>2. Una cámara de seguridad se desconectó</h2>
<p>Una rutina sin escena: <em>+ Nueva rutina → Cuando un aparato cambie</em> → la cámara → <strong>deje de responder por</strong> 10 min. Activa <em>Avisarme con un sonido</em>, con un mensaje como "Revisa la cámara del patio". Con el sonido <em>alarma</em> suena aunque el teléfono esté en silencio.</p>
<p>Pásale la cámara al hub (<em>Ajustes → Hub DoSync → Elegir qué aparatos maneja el hub</em>) para que la revise mientras no estás. Sin hub, tu teléfono solo la revisa cuando está en el WiFi de tu casa.</p>

<h2>3. La puerta se abrió con la llave puesta</h2>
<p>Las cerraduras inteligentes informan si están cerradas o no, pero ninguna le dice a DoSync "me forzaron". Lo que sí puedes detectar es algo que no debería pasar nunca: <strong>que la puerta se abra mientras la cerradura está cerrada</strong>.</p>
<ol class="steps">
  <li><em>+ Nueva rutina → Cuando un aparato cambie</em> → el sensor de la puerta → <strong>se abra</strong>.</li>
  <li><em>Agregar "solo si…"</em> → la cerradura → <strong>esté cerrado</strong>.</li>
  <li>Activa <em>Avisarme con un sonido</em> → <em>sirena</em>, con el mensaje "Se abrió la puerta del frente con llave".</li>
</ol>
<p>Necesitas un sensor de puerta en esa puerta (Zigbee2MQTT, Shelly BLU, SwitchBot o Home Assistant) y una cerradura que informe su estado. Una versión más simple, sin sensor de puerta: que te avise cuando la cerradura <strong>se abra</strong>, y te enteras de cada vez que la abren mientras no estás.</p>

<h2>Bueno saber</h2>
<ul>
  <li>DoSync no es una alarma monitoreada: tus avisos no los mira nadie más que tú.</li>
  <li>Los avisos con sonido <em>alarma</em> o <em>sirena</em> suenan aunque el teléfono esté en silencio, y se repiten hasta que los abras. En "No molestar" no suenan.</li>
  <li>Todos los avisos quedan en la pestaña <em>Historial</em>, en <em>Avisos</em>.</li>
</ul>
<p>Más ideas: <a href="{RECIPES_ES}">10 rutinas para copiar</a>.</p>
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
  <li>Routines arrive turned off, so they don't run twice. Each person turns on the ones they want on their phone.</li>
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

<h2>Which one?</h2>
<p>For a partner or flatmate who just wants to turn things on and off: the invitation is enough. For a family that wants to control the house from outside, or routines that never miss: the hub.</p>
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
  <li>Las rutinas llegan apagadas, para que no corran dos veces. Cada uno prende las que quiera en su teléfono.</li>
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

<h2>¿Cuál conviene?</h2>
<p>Para tu pareja o alguien con quien vives, que solo quiere prender y apagar cosas: alcanza con la invitación. Para una familia que quiere manejar la casa desde afuera, o rutinas que no fallen nunca: el hub.</p>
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
