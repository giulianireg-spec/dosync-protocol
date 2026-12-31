"""Fourth batch: troubleshooting, what works without AI, sensors, doors, Home Assistant, the hub on a
Raspberry Pi, and the widget with the app lock.

Same shape as content.py. Every phrase in "what to say without AI" was run through the app's own
interpreter (src/core/parser.ts and resolver.ts), in both languages, before being listed here.
"""

HUB_GUIDE_EN = 'https://github.com/giulianireg-spec/dosync-app-beta/blob/main/hub/README.md'
HUB_GUIDE_ES = 'https://github.com/giulianireg-spec/dosync-app-beta/blob/main/hub/LEEME.md'
COVERAGE = 'https://github.com/giulianireg-spec/dosync-adapters/blob/main/COBERTURA.md'

GUIDES_HELP = [
  # ─── Problemas y soluciones ─────────────────────────────────────────────────
  {
    'key': 'help',
    'en': {
      'slug': 'smart-home-troubleshooting',
      'title': 'Smart home not working? Common problems and how to fix them',
      'short': 'Problems and fixes',
      'desc': "Your lights don't show up, a routine didn't run, the infrared doesn't respond, the app didn't understand you. What to check first for each one in DoSync.",
      'minutes': 4,
      'body': f'''
<p class="lead">Find your problem below. Each one lists what to check, starting with the most likely cause.</p>
<ul>
  <li><a href="#not-found">It doesn't find my devices</a></li>
  <li><a href="#stopped">A device stopped responding</a></li>
  <li><a href="#routine">My routine or a scheduled order didn't run</a></li>
  <li><a href="#arrive">Nothing happens when I get home</a></li>
  <li><a href="#infrared">The infrared doesn't respond</a></li>
  <li><a href="#understood">It didn't understand what I wrote</a></li>
  <li><a href="#hub">It can't find the hub, or the hub stops answering</a></li>
</ul>

<h2 id="not-found">It doesn't find my devices</h2>
<ul>
  <li><strong>Same network:</strong> the phone has to be on the same Wi-Fi as the devices, not on the guest network or on mobile data. Many routers keep the guest network apart from the rest.</li>
  <li><strong>Turned on:</strong> a smart bulb with the wall switch off isn't on the network.</li>
  <li><strong>Already working in its own app:</strong> a new device has to be connected to your Wi-Fi with its brand's app first.</li>
  <li><strong>Some brands need a step of their own:</strong> Smart Life / Tuya asks for a key, Hue for pressing the button on its bridge. Go to <em>Devices → Add a device</em>, type the brand and follow what it says.</li>
  <li><strong>Still nothing?</strong> If you know its IP (it's in your router or the brand's app), type it under <em>Add a device</em>, in <em>Add by IP</em>.</li>
</ul>

<h2 id="stopped">A device stopped responding</h2>
<ul>
  <li>Check that it responds in its own app. If it doesn't there either, it's the device or the Wi-Fi.</li>
  <li>The router may have given it another address. Tap <em>Search everything on my WiFi</em>: DoSync finds it at the new one. If it isn't sure, it asks <em>Is it the same device?</em>, and if you say yes it keeps its name, room, scenes and routines.</li>
  <li>A Smart Life / Tuya device or a Broadlink that changed address or restarted is found again by itself: you don't need to do anything.</li>
  <li>If you're away from home, devices on your network only answer through a <a href="../old-phone-smart-home-hub/">hub</a>.</li>
  <li>If the list says <em>Rejects its login</em>, the device turned down its password, token or key. That happens when you changed it or the device was reset. Tap it in <em>Devices</em> and use <em>Pair again</em> or <em>Change login details</em>: DoSync tests them before saving and tells you whether the device accepted them. You don't need to remove it or reinstall anything. Brand accounts work the same way, with <em>Change details</em>, without disconnecting them.</li>
</ul>

<h2 id="routine">My routine or a scheduled order didn't run</h2>
<p>If it ran only when you opened DoSync, Android didn't let it wake up on time. It happens most when you close all apps from the recent apps screen. Check the first two points.</p>
<ul>
  <li><strong>Battery:</strong> Android may have put DoSync to sleep. In the Routines tab, tap <em>Open battery settings</em> and set it to <em>Unrestricted</em>.</li>
  <li><strong>What each phone brand asks for:</strong> some phones have one more setting besides the battery one. Without it, DoSync doesn't start again after you close all apps.
    <ul>
      <li>Xiaomi, Redmi and POCO: Settings → Apps → DoSync → <em>Autostart</em> on.</li>
      <li>Samsung: Settings → Battery → Background usage limits → Never sleeping apps → add DoSync.</li>
      <li>Huawei and Honor: Settings → Battery → App launch → DoSync → Manage manually, with everything on.</li>
      <li>OPPO, realme and OnePlus: Settings → Battery → DoSync → Allow background activity.</li>
      <li>vivo: Settings → Battery → Background power consumption → DoSync → Allow.</li>
      <li>Motorola: Settings → Battery → App battery usage → DoSync → Unrestricted.</li>
    </ul>
  </li>
  <li><strong>Exact alarms:</strong> without that permission, a routine may run a few minutes late. Tap <em>Allow exact alarms</em> in the same tab. If the button isn't there, you already have it.</li>
  <li><strong>"Only if…":</strong> if the condition wasn't met, the routine doesn't run. Look at it in the <em>History</em> tab.</li>
  <li><strong>The home's time:</strong> each home has its own clock. Check it in <em>Settings → Homes</em>.</li>
  <li><strong>The phone was off:</strong> a routine up to half an hour late still runs. An older one is skipped, so the lights don't turn on at the wrong time.</li>
  <li><strong>It opens something:</strong> a lock, a gate or an oven waits for you. You get a notice and confirm it in the app.</li>
</ul>

<h2 id="arrive">Nothing happens when I get home</h2>
<p>DoSync knows you're home because it finds your devices on the Wi-Fi. So it needs at least one device on your Wi-Fi (infrared or online accounts aren't enough), and it can take about a minute. If your phone stays on mobile data, it doesn't notice until it joins the Wi-Fi.</p>

<h2 id="infrared">The infrared doesn't respond</h2>
<ul>
  <li>Point the phone's top edge at the device, from close by, with nothing in between.</li>
  <li>Try the next model of the same brand. If your brand isn't there, try another: many share the same remote.</li>
  <li>When one works, tap <strong>Use</strong> and then <strong>Create</strong>.</li>
  <li>Already created and it doesn't react? Tap it in <em>Devices</em>: each button has <strong>Test</strong>, and below you can pick another model from the library or tap <strong>Change where the signal comes from</strong> without deleting it. What you learned from the original remote is kept.</li>
  <li>It turns on and off with the same order? That remote has a single power button, so "on" and "off" alternate.</li>
  <li>Some gates, blinds and fans use radio, not infrared. The phone can't send that. More in <a href="../phone-as-universal-remote/">your phone as a universal remote</a>.</li>
</ul>

<h2 id="understood">It didn't understand what I wrote</h2>
<p>Name the device or the room the way they appear in the app: <span class="say">turn off the bedroom light</span> Free-form phrases ("I'm cold") and what repeats ("every day at 7") need an AI, which you turn on in <em>Settings → Artificial intelligence</em>. See <a href="../what-to-say-without-ai/">what you can say without AI</a>.</p>

<h2 id="hub">It can't find the hub, or the hub stops answering</h2>
<ul>
  <li><strong>When linking:</strong> both have to be on the same Wi-Fi. The code works once, for 10 minutes; if it expired, ask the hub for a new one.</li>
  <li><strong>It works for a while and then stops:</strong> Android is putting the old phone to sleep. Set DoSync to <em>Unrestricted</em> there and check that the "DoSync hub on" notification is still showing.</li>
  <li><strong>It restarted:</strong> if the old phone has a PIN, unlock it once. Until then Android doesn't let any app start.</li>
  <li><strong>A hub on a Raspberry Pi or a computer that doesn't start:</strong> run the installer again. If you installed it on or after 15 December 2026 and before version 0.4.0, you need to: <a href="../dosync-hub-raspberry-pi/">hub on a Raspberry Pi</a>.</li>
</ul>
<p>Every brand's battery setting is in the <a href="{HUB_GUIDE_EN}">hub guide on GitHub</a>.</p>

<p class="note">Still stuck? Write to <a href="mailto:rgiuliani@dosync.dev">rgiuliani@dosync.dev</a> with the brand and model, what you did and what the app said.</p>
''',
    },
    'es': {
      'slug': 'problemas-y-soluciones-casa-inteligente',
      'title': '¿Tu casa inteligente no responde? Problemas comunes y cómo resolverlos',
      'short': 'Problemas y soluciones',
      'desc': 'No aparecen tus luces, una rutina no corrió, el infrarrojo no responde, la app no te entendió. Qué revisar primero en cada caso en DoSync.',
      'minutes': 4,
      'body': f'''
<p class="lead">Busca tu problema en la lista. En cada uno está qué revisar, empezando por la causa más común.</p>
<ul>
  <li><a href="#no-aparece">No encuentra mis aparatos</a></li>
  <li><a href="#dejo">Un aparato dejó de responder</a></li>
  <li><a href="#rutina">Mi rutina o algo que programé no se hizo</a></li>
  <li><a href="#llegar">Al llegar a casa no pasa nada</a></li>
  <li><a href="#infrarrojo">El infrarrojo no responde</a></li>
  <li><a href="#entendio">No entendió lo que escribí</a></li>
  <li><a href="#hub">No encuentra el hub, o el hub deja de responder</a></li>
</ul>

<h2 id="no-aparece">No encuentra mis aparatos</h2>
<ul>
  <li><strong>La misma red:</strong> el teléfono tiene que estar en el mismo WiFi que los aparatos, no en la red de invitados ni con datos móviles. Muchos routers separan la red de invitados del resto.</li>
  <li><strong>Prendido:</strong> una lámpara inteligente con la llave de la pared apagada no está en la red.</li>
  <li><strong>Que ya ande en su app:</strong> un aparato nuevo primero se conecta a tu WiFi con la app de su marca.</li>
  <li><strong>Algunas marcas piden un paso más:</strong> Smart Life / Tuya pide una clave; Hue, apretar el botón de su puente. Ve a <em>Aparatos → Agregar un aparato</em>, escribe la marca y sigue lo que dice.</li>
  <li><strong>¿Nada todavía?</strong> Si sabes su IP (está en tu router o en la app de la marca), escríbela en <em>Agregar un aparato</em>, donde dice <em>Agregar por IP</em>.</li>
</ul>

<h2 id="dejo">Un aparato dejó de responder</h2>
<ul>
  <li>Prueba si responde en su propia app. Si ahí tampoco, es el aparato o el WiFi.</li>
  <li>Puede que el router le haya cambiado la dirección. Toca <em>Buscar todo en mi WiFi</em>: DoSync lo encuentra en la nueva. Si no está seguro, pregunta <em>¿Es el mismo aparato?</em>; si dices que sí, conserva su nombre, su lugar, sus escenas y sus rutinas.</li>
  <li>Un Smart Life / Tuya o un Broadlink que cambió de dirección o se reinició se vuelve a encontrar solo: no hace falta tocar nada.</li>
  <li>Si estás fuera de casa, los aparatos de tu red solo responden con un <a href="../telefono-viejo-hub-domotica/">hub</a>.</li>
  <li>Si en la lista dice <em>No acepta sus datos</em>, el aparato rechazó su contraseña, su token o su clave. Pasa si la cambiaste o si el aparato se reseteó. Tócalo en <em>Aparatos</em> y usa <em>Volver a emparejar</em> o <em>Cambiar los datos de acceso</em>: DoSync los prueba antes de guardarlos y te dice si el aparato los aceptó. No hace falta quitarlo ni reinstalar nada. Las cuentas de marcas se cambian igual, con <em>Cambiar datos</em>, sin desconectarlas.</li>
</ul>

<h2 id="rutina">Mi rutina o algo que programé no se hizo</h2>
<p>Si se hizo al abrir DoSync y no a su hora, Android no la dejó despertar a tiempo. Pasa sobre todo cuando cierras todas las apps desde la pantalla de recientes. Revisa los dos primeros puntos.</p>
<ul>
  <li><strong>La batería:</strong> Android puede haber dormido a DoSync. En la pestaña Rutinas, toca <em>Abrir ajustes de batería</em> y déjalo <em>Sin restricciones</em>.</li>
  <li><strong>Lo que pide cada marca de teléfono:</strong> algunos teléfonos tienen un ajuste más, aparte del de batería. Sin él, DoSync no vuelve a arrancar después de que cierras todas las apps.
    <ul>
      <li>Xiaomi, Redmi y POCO: Ajustes → Apps → DoSync → <em>Autoinicio</em> activado.</li>
      <li>Samsung: Ajustes → Batería → Límites de uso en segundo plano → Apps que nunca se suspenden → agrega DoSync.</li>
      <li>Huawei y Honor: Ajustes → Batería → Inicio de aplicaciones → DoSync → Gestionar manualmente, con todo activado.</li>
      <li>OPPO, realme y OnePlus: Ajustes → Batería → DoSync → Permitir actividad en segundo plano.</li>
      <li>vivo: Ajustes → Batería → Consumo en segundo plano → DoSync → Permitir.</li>
      <li>Motorola: Ajustes → Batería → Uso de batería de apps → DoSync → Sin restricciones.</li>
    </ul>
  </li>
  <li><strong>Las alarmas exactas:</strong> sin ese permiso, una rutina puede correr unos minutos tarde. Toca <em>Permitir alarmas exactas</em> en la misma pestaña. Si el botón no aparece, ya lo tienes.</li>
  <li><strong>"Solo si…":</strong> si la condición no se cumplía, la rutina no corre. Míralo en la pestaña <em>Historial</em>.</li>
  <li><strong>La hora de la casa:</strong> cada hogar tiene su propia hora. Revísala en <em>Ajustes → Hogares</em>.</li>
  <li><strong>El teléfono estaba apagado:</strong> una rutina atrasada hasta media hora corre igual. Una más vieja se saltea, para que no se prendan las luces a cualquier hora.</li>
  <li><strong>Abre algo:</strong> una cerradura, un portón o un horno te esperan. Te llega un aviso y lo confirmas en la app.</li>
</ul>

<h2 id="llegar">Al llegar a casa no pasa nada</h2>
<p>DoSync sabe que estás en casa porque encuentra tus aparatos en el WiFi. Por eso necesita al menos un aparato en tu WiFi (con infrarrojo o cuentas de internet no alcanza), y puede tardar un minuto. Si tu teléfono sigue con datos móviles, no se entera hasta que se conecta al WiFi.</p>

<h2 id="infrarrojo">El infrarrojo no responde</h2>
<ul>
  <li>Apunta el borde de arriba del teléfono al aparato, de cerca y sin nada en el medio.</li>
  <li>Prueba el modelo siguiente de la misma marca. Si no está tu marca, prueba otra: muchas comparten el control.</li>
  <li>Cuando uno funcione, toca <strong>Usar</strong> y después <strong>Crear</strong>.</li>
  <li>¿Ya lo creaste y no reacciona? Tócalo en <em>Aparatos</em>: cada tecla tiene <strong>Probar</strong>, y abajo puedes elegir otro modelo de la biblioteca o tocar <strong>Cambiar por dónde sale la señal</strong> sin borrarlo. Lo que aprendiste del control original se conserva.</li>
  <li>¿Se prende y se apaga con la misma orden? Ese control tiene un solo botón de encendido, así que "prender" y "apagar" se alternan.</li>
  <li>Algunos portones, persianas y ventiladores usan radio, no infrarrojo, y el teléfono no puede mandarla. Más en <a href="../celular-como-control-remoto-universal/">tu celular como control remoto universal</a>.</li>
</ul>

<h2 id="entendio">No entendió lo que escribí</h2>
<p>Nombra el aparato o el lugar como aparecen en la app: <span class="say">apaga la luz del cuarto</span> Las frases libres ("tengo frío") y lo que se repite ("todos los días a las 7") necesitan una IA, que activas en <em>Ajustes → Inteligencia artificial</em>. Mira <a href="../que-decirle-sin-ia/">qué le puedes decir sin IA</a>.</p>

<h2 id="hub">No encuentra el hub, o el hub deja de responder</h2>
<ul>
  <li><strong>Al vincular:</strong> los dos tienen que estar en el mismo WiFi. El código sirve una vez, por 10 minutos; si venció, pide otro en el hub.</li>
  <li><strong>Anda un rato y después no:</strong> Android está durmiendo al teléfono viejo. Déjalo ahí <em>Sin restricciones</em> y fíjate que siga la notificación "Hub DoSync activo".</li>
  <li><strong>Se reinició:</strong> si el teléfono viejo tiene PIN, desbloquéalo una vez. Hasta entonces, Android no deja arrancar ninguna app.</li>
  <li><strong>Un hub en una Raspberry Pi o una computadora que no arranca:</strong> vuelve a correr el instalador. Si lo instalaste desde el 15 de diciembre de 2026 y antes de la versión 0.4.0, hace falta: <a href="../hub-dosync-raspberry-pi/">hub en una Raspberry Pi</a>.</li>
</ul>
<p>El ajuste de batería de cada marca está en la <a href="{HUB_GUIDE_ES}">guía del hub en GitHub</a>.</p>

<p class="note">¿Sigue sin funcionar? Escribe a <a href="mailto:rgiuliani@dosync.dev">rgiuliani@dosync.dev</a> con la marca y el modelo, qué hiciste y qué dijo la app.</p>
''',
    },
  },

  # ─── Qué decirle sin IA ─────────────────────────────────────────────────────
  {
    'key': 'say',
    'en': {
      'slug': 'what-to-say-without-ai',
      'title': 'What you can say to your smart home without AI: phrases that work offline',
      'short': 'What you can say without AI',
      'desc': 'Lights, AC, TV, blinds, vacuum and questions: the phrases DoSync understands on the phone itself, free and offline, and the ones that need an AI.',
      'minutes': 3,
      'body': '''
<p class="lead">DoSync understands everyday commands on the phone itself: free, without an account, and without sending anything anywhere. Type them or tap the microphone. Below, the phrases that work, by device, and the ones that need an AI.</p>

<h2>How to say it</h2>
<p>An action plus a device or a room, by the names you gave them in the app. If you say only the room, it's for everything in it. If you say "the light" and there are lights in more than one room, DoSync asks which one. Small typos are fine. Good names help most: <a href="../how-to-name-your-smart-devices/">how to name your devices</a>.</p>

<h2>Lights</h2>
<p><span class="say">turn on the bedroom light</span> <span class="say">turn off all the lights</span> <span class="say">living room light to 30%</span> <span class="say">set the lamp to blue</span> <span class="say">bedroom light in warm white</span> <span class="say">dim the lights</span></p>

<h2>Air conditioning</h2>
<p><span class="say">set the AC to 22</span> <span class="say">set the AC to cool mode</span> <span class="say">turn off the AC</span></p>
<p>Say the temperature you want, not "two degrees more": DoSync asks you for the number.</p>

<h2>TV and sound</h2>
<p><span class="say">raise the TV volume</span> <span class="say">set the TV volume to 15</span> <span class="say">mute the TV</span> <span class="say">open Netflix on the TV</span></p>
<p>An exact volume and opening apps work on TVs connected over Wi-Fi.</p>

<h2>Blinds, doors and gates</h2>
<p><span class="say">close the blind</span> <span class="say">open the blind halfway</span> <span class="say">blind to 50%</span> <span class="say">stop the blind</span> <span class="say">close the garage door</span> <span class="say">lock the front door</span></p>
<p>Opening a door, a gate or a lock always asks you to confirm. Closing doesn't. More in <a href="../smart-locks-gates-garage-doors/">locks, gates and doors</a>.</p>

<h2>Vacuum and fan</h2>
<p><span class="say">start the vacuum</span> <span class="say">send the vacuum back to the dock</span> <span class="say">turn on the fan</span></p>

<h2>Several things at once</h2>
<p><span class="say">turn off the lights and close the blinds</span> <span class="say">turn off everything in the living room</span></p>
<p>A scene's name works too: if you have one called "night", say <span class="say">night</span></p>

<h2>For later</h2>
<p><span class="say">turn off the lights in 20 minutes</span> <span class="say">turn on the AC at 7am</span> <span class="say">turn off the TV in an hour</span> <span class="say">cancel the timer</span></p>
<p>One wait or one time, without AI. If more than one is waiting, remove the one you want in Routines. For something that repeats every day, make it a <a href="../smart-home-scenes-and-routines-explained/">routine</a>.</p>

<h2>Say something on a speaker</h2>
<p><span class="say">say "dinner is ready" on the living room speaker</span> <span class="say">say "time to go" on the living room speaker at 8am</span></p>
<p>It works with speakers and displays that have Chromecast built in (Cast), on the same Wi-Fi as the phone. The phone says it, so it has to be home. If you have only one speaker, you don't need to name it. If the speaker is muted, DoSync tells you instead of saying "done". What's inside the quotes is said as it is: it's never taken as an order, not even in a home without a speaker.</p>

<h2>Questions</h2>
<p><span class="say">is any light still on?</span> <span class="say">is the garage door closed?</span> <span class="say">is the front door locked?</span> <span class="say">what is on?</span></p>
<p>DoSync asks the devices and answers. Infrared devices don't report their state, so it can't answer for those.</p>

<h2>What needs an AI</h2>
<ul>
  <li>Free-form phrases: "I'm going to bed", "it's too hot in here".</li>
  <li>Exceptions: "turn off everything except the living room".</li>
  <li>What repeats or depends on something else: "every day at 7", "tomorrow", "after dinner". For a fixed time every day, a <a href="../smart-home-scenes-and-routines-explained/">routine</a> doesn't need AI.</li>
  <li>Questions about the world: the weather, the news.</li>
</ul>
<p>You choose which AI in <em>Settings → Artificial intelligence</em>. It can be one running <a href="../smart-home-local-ai-ollama/">on your own computer</a>.</p>

<h2>Good to know</h2>
<ul>
  <li>If a word isn't clear, DoSync says so instead of guessing.</li>
  <li>"Everything" means lights, TVs, speakers, ACs and fans. Name plugs and relays; and devices marked <em>Don't turn off with groups</em>, like the fridge or the router, are left out. Set it on each device's card.</li>
  <li>It works in English, Spanish, Portuguese, French, German and Italian.</li>
</ul>
''',
    },
    'es': {
      'slug': 'que-decirle-sin-ia',
      'title': 'Qué le puedes decir a tu casa inteligente sin IA: frases que funcionan sin internet',
      'short': 'Qué le puedes decir sin IA',
      'desc': 'Luces, aire, tele, persianas, aspiradora y preguntas: las frases que DoSync entiende en el mismo teléfono, gratis y sin internet, y las que necesitan una IA.',
      'minutes': 3,
      'body': '''
<p class="lead">DoSync entiende las órdenes de todos los días en el mismo teléfono: gratis, sin cuenta y sin mandar nada a ningún lado. Escríbelas o toca el micrófono. Aquí están las frases que funcionan, por aparato, y las que necesitan una IA.</p>

<h2>Cómo decirlo</h2>
<p>Una acción y un aparato o un lugar, con los nombres que les pusiste en la app. Si dices solo el lugar, es para todo lo que hay ahí. Si dices "la luz" y hay luces en más de un lugar, DoSync te pregunta cuál. Los errores chicos de tipeo no importan. Lo que más ayuda son los buenos nombres: <a href="../como-nombrar-tus-aparatos/">cómo nombrar tus aparatos</a>.</p>

<h2>Luces</h2>
<p><span class="say">prende la luz del cuarto</span> <span class="say">apaga todas las luces</span> <span class="say">luz del living al 30 %</span> <span class="say">pon la lámpara en azul</span> <span class="say">luz del cuarto en blanco cálido</span> <span class="say">baja las luces</span></p>

<h2>Aire acondicionado</h2>
<p><span class="say">pon el aire en 22</span> <span class="say">aire en modo frío</span> <span class="say">aire a 22 en modo seco</span> <span class="say">apaga el aire</span></p>
<p>Di la temperatura que quieres, no "dos grados más": DoSync te pide el número.</p>

<h2>Tele y sonido</h2>
<p><span class="say">sube el volumen de la tele</span> <span class="say">volumen de la tele en 15</span> <span class="say">silencia la tele</span> <span class="say">abre Netflix en la tele</span></p>
<p>El volumen exacto y abrir apps funcionan en las teles conectadas por WiFi.</p>

<h2>Persianas, puertas y portones</h2>
<p><span class="say">cierra la persiana</span> <span class="say">abre la persiana a la mitad</span> <span class="say">persiana al 50 %</span> <span class="say">para la persiana</span> <span class="say">cierra el portón</span> <span class="say">cierra la cerradura</span></p>
<p>Abrir una puerta, un portón o una cerradura siempre te pide confirmar. Cerrar, no. Más en <a href="../cerraduras-portones-y-puertas/">cerraduras, portones y puertas</a>.</p>

<h2>Aspiradora y ventilador</h2>
<p><span class="say">aspira el living</span> <span class="say">que la aspiradora vuelva a la base</span> <span class="say">prende el ventilador</span></p>

<h2>Varias cosas a la vez</h2>
<p><span class="say">apaga las luces y cierra las persianas</span> <span class="say">apaga todo en el living</span></p>
<p>El nombre de una escena también sirve: si tienes una que se llama "noche", di <span class="say">noche</span></p>

<h2>Para más tarde</h2>
<p><span class="say">apaga las luces en 20 minutos</span> <span class="say">prende el aire a las 7</span> <span class="say">apaga la tele en una hora</span> <span class="say">cancela el temporizador</span></p>
<p>Una espera o una hora, sin IA. Si hay más de uno esperando, quita el que quieras en Rutinas. Para algo que se repite todos los días, una <a href="../escenas-y-rutinas-explicado-facil/">rutina</a>.</p>

<h2>Decir algo en un parlante</h2>
<p><span class="say">di "la comida está lista" en el parlante del living</span> <span class="say">di "hora de salir" en el parlante del living a las 8</span></p>
<p>Funciona con los parlantes y pantallas que tienen Chromecast integrado (Cast), en el mismo WiFi que el teléfono. Lo dice el teléfono, así que tiene que estar en casa. Si tienes un solo parlante, no hace falta nombrarlo. Si el parlante está en silencio, DoSync te avisa en vez de decir "listo". Lo que va entre comillas se dice tal cual: nunca se toma como una orden, ni en una casa sin parlante.</p>

<h2>Preguntas</h2>
<p><span class="say">¿quedó alguna luz prendida?</span> <span class="say">¿está cerrado el portón?</span> <span class="say">¿está cerrada la cerradura?</span> <span class="say">¿a cuánto está el aire?</span> <span class="say">¿qué está prendido?</span></p>
<p>DoSync les pregunta a los aparatos y te contesta. Los que van por infrarrojo no informan su estado, así que de esos no sabe.</p>

<h2>Qué necesita una IA</h2>
<ul>
  <li>Las frases libres: "me voy a dormir", "hace mucho calor aquí".</li>
  <li>Las excepciones: "apaga todo menos el living".</li>
  <li>Lo que se repite o depende de otra cosa: "todos los días a las 7", "mañana", "después de cenar". Para una hora fija de todos los días, una <a href="../escenas-y-rutinas-explicado-facil/">rutina</a> no necesita IA.</li>
  <li>Las preguntas sobre el mundo: el clima, las noticias.</li>
</ul>
<p>Qué IA usar lo eliges en <em>Ajustes → Inteligencia artificial</em>. Puede ser una que corre <a href="../domotica-ia-local-ollama/">en tu propia computadora</a>.</p>

<h2>Bueno saber</h2>
<ul>
  <li>Si una palabra no queda clara, DoSync te lo dice en vez de adivinar.</li>
  <li>"Todo" es luces, teles, parlantes, aires y ventiladores. Los enchufes y relés, nómbralos; y quedan afuera los aparatos marcados como <em>No apagar en grupo</em>, como el refrigerador o el router. Se marca en la tarjeta de cada aparato.</li>
  <li>Funciona en español, inglés, portugués, francés, alemán e italiano.</li>
</ul>
''',
    },
  },

  # ─── Sensores ───────────────────────────────────────────────────────────────
  {
    'key': 'sensors',
    'en': {
      'slug': 'door-motion-temperature-sensors',
      'title': 'Door, motion and temperature sensors: which to buy and how to use them',
      'short': 'Door, motion and temperature sensors',
      'desc': 'Sensors turn routines into something useful: the AC off when a window opens, an alert if the fridge warms up. Which ones work with DoSync and how to connect them.',
      'minutes': 3,
      'body': f'''
<p class="lead">A sensor doesn't do anything by itself: it tells your home what's going on. A window opened, someone walked by, the fridge is warming up. With that, a routine can act or warn you.</p>

<h2>What they measure</h2>
<ul>
  <li><strong>Door or window:</strong> opens or closes.</li>
  <li><strong>Motion:</strong> detects movement, or stops detecting it.</li>
  <li><strong>Temperature and humidity:</strong> goes above, goes below, or leaves a range you set.</li>
  <li><strong>Water:</strong> a leak under the sink or next to the washing machine.</li>
  <li><strong>CO₂</strong> and <strong>power</strong>, on devices that measure them.</li>
</ul>

<h2>Which ones work with DoSync</h2>
<h3>Shelly BLU: the simplest</h3>
<p>Bluetooth, with no hub and no account. They're made for doors, motion, and temperature and humidity. Tap <em>Devices → Search everything on my WiFi</em> with the sensor near the phone, and allow nearby devices (Bluetooth) when Android asks. Leave the sensor's encryption off: DoSync can't read it encrypted.</p>
<p class="note">Bluetooth reaches a few meters. If the phone leaves home, nobody hears the sensor: for that, leave an <a href="../old-phone-smart-home-hub/">old phone as a hub</a>.</p>

<h3>SwitchBot</h3>
<p>Thermometers, contact, motion and water sensors, through your SwitchBot account. In the SwitchBot app: Profile → Preferences → tap the version 10 times → Developer options, and copy the token and the secret into <em>Settings → Accounts → SwitchBot</em>. For this, the sensors need a SwitchBot Hub.</p>

<h3>Zigbee: the most variety and the best battery life</h3>
<p>Aqara, Sonoff, IKEA, Tuya Zigbee and many more. You need a USB Zigbee adapter plugged into a <a href="../dosync-hub-raspberry-pi/">DoSync hub on a Raspberry Pi or a computer</a>: in <em>Settings → DoSync hub</em>, tap <em>Use the Zigbee dongle</em> and then <em>Add Zigbee devices</em>. If you already use Zigbee2MQTT, that works too: <em>Settings → Accounts → Zigbee2MQTT</em>, with the IP of your MQTT broker.</p>

<h3>Z-Wave</h3>
<p>Door, motion, water, temperature and humidity sensors with Z-Wave work with a USB Z-Wave stick plugged into a <a href="../dosync-hub-raspberry-pi/">DoSync hub on a Raspberry Pi or a computer</a>: in <em>Settings → DoSync hub</em>, tap <em>Use the Z-Wave stick</em> and then <em>Add Z-Wave devices</em>.</p>

<h3>Already have Home Assistant?</h3>
<p>All the sensors you have there come along: <a href="../connect-home-assistant-to-dosync/">how to connect it</a>.</p>

<p>Wi-Fi sensors that run on batteries (Tuya, Shelly Door/Window) sleep most of the time and don't answer the phone, so DoSync can't read them directly. If they're in your Home Assistant, they come along with the rest.</p>

<h2>Four routines to start with</h2>
<p>All of them in <em>+ New routine → When a device changes</em>:</p>
<ol class="steps">
  <li><strong>Window open, AC off:</strong> the window sensor <em>opens</em> → a scene that turns off the AC.</li>
  <li><strong>Light in the hallway at night:</strong> the sensor <em>detects motion</em> → a scene that turns on the light. A second routine with <em>stops detecting motion</em> and, under <em>For how long</em>, <strong>3 min in a row</strong>, turns it off when nobody is really left: someone sitting still stops being seen in a minute or two.</li>
  <li><strong>The fridge is warming up:</strong> the thermometer <em>goes above</em> 8° → <em>Alert me with a sound</em>, every 15 minutes while it lasts.</li>
  <li><strong>Water on the floor:</strong> the sensor <em>detects water</em> → alert with the <em>siren</em> sound.</li>
</ol>
<p>Under <em>Only if…</em> you narrow them down: the hallway light, only if another light is off (<strong>+ A device</strong>), or only between 22:00 and 07:00 (<strong>+ A time window</strong>). And under <em>For how long</em>, the motion has to last a few minutes before the routine runs.</p>

<h2>Good to know</h2>
<ul>
  <li>DoSync doesn't replace an alarm or a monitoring service: its alerts depend on there being power, Wi-Fi and internet at the place, and on your phone.</li>
  <li>DoSync checks the sensors every half minute or so: it isn't instant. To turn on a light as you walk by, a sensor wired straight to the light responds faster.</li>
  <li>You can also ask: <span class="say">what's the temperature in the bedroom?</span></li>
  <li>To get the alerts while you're out, hand the sensor over to a <a href="../old-phone-smart-home-hub/">hub at home</a>. Shelly BLU sensors need an old phone as the hub: a Raspberry Pi can't hear them.</li>
  <li>If your sensor doesn't show up or reads wrong, tell us which model it is: <a href="mailto:rgiuliani@dosync.dev">rgiuliani@dosync.dev</a>.</li>
</ul>
''',
    },
    'es': {
      'slug': 'sensores-puerta-movimiento-temperatura',
      'title': 'Sensores de puerta, movimiento y temperatura: cuáles comprar y cómo usarlos',
      'short': 'Sensores de puerta, movimiento y temperatura',
      'desc': 'Los sensores hacen útiles a las rutinas: el aire se apaga si abres la ventana, te avisa si se calienta el refrigerador. Cuáles funcionan con DoSync y cómo conectarlos.',
      'minutes': 3,
      'body': f'''
<p class="lead">Un sensor no hace nada por sí solo: le cuenta a tu casa lo que está pasando. Se abrió una ventana, pasó alguien, se está calentando el refrigerador. Con eso, una rutina puede actuar o avisarte.</p>

<h2>Qué miden</h2>
<ul>
  <li><strong>Puerta o ventana:</strong> se abre o se cierra.</li>
  <li><strong>Movimiento:</strong> lo detecta, o deja de detectarlo.</li>
  <li><strong>Temperatura y humedad:</strong> pasa de un número, baja de otro, o sale de un rango que eliges.</li>
  <li><strong>Agua:</strong> una pérdida debajo del lavabo o al lado de la lavadora.</li>
  <li><strong>CO₂</strong> y <strong>consumo</strong>, en los aparatos que los miden.</li>
</ul>

<h2>Cuáles funcionan con DoSync</h2>
<h3>Shelly BLU: lo más simple</h3>
<p>Bluetooth, sin hub y sin cuenta. Hay de puerta, de movimiento, y de temperatura y humedad. Toca <em>Aparatos → Buscar todo en mi WiFi</em> con el sensor cerca del teléfono, y permite los dispositivos cercanos (Bluetooth) cuando Android lo pida. Deja apagado el cifrado del sensor: cifrado, DoSync no puede leerlo.</p>
<p class="note">El Bluetooth llega a unos metros. Si el teléfono sale de casa, nadie escucha al sensor: para eso, deja un <a href="../telefono-viejo-hub-domotica/">teléfono viejo como hub</a>.</p>

<h3>SwitchBot</h3>
<p>Termómetros y sensores de puerta, movimiento y agua, con tu cuenta SwitchBot. En la app SwitchBot: Perfil → Preferencias → toca 10 veces la versión → Opciones de desarrollador, y copia el token y el secreto en <em>Ajustes → Cuentas → SwitchBot</em>. Para esto, los sensores necesitan un Hub SwitchBot.</p>

<h3>Zigbee: más variedad y la pila dura más</h3>
<p>Aqara, Sonoff, IKEA, Tuya Zigbee y muchos más. Necesitas un adaptador Zigbee USB enchufado a un <a href="../hub-dosync-raspberry-pi/">hub DoSync en una Raspberry Pi o una computadora</a>: en <em>Ajustes → Hub DoSync</em>, toca <em>Usar el dongle Zigbee</em> y después <em>Sumar aparatos Zigbee</em>. Si ya usas Zigbee2MQTT, también sirve: <em>Ajustes → Cuentas → Zigbee2MQTT</em>, con la IP de tu broker MQTT.</p>

<h3>Z-Wave</h3>
<p>Los sensores de puerta, movimiento, agua, temperatura y humedad con Z-Wave funcionan con un stick Z-Wave USB enchufado a un <a href="../hub-dosync-raspberry-pi/">hub DoSync en una Raspberry Pi o una computadora</a>: en <em>Ajustes → Hub DoSync</em>, toca <em>Usar el stick Z-Wave</em> y después <em>Sumar aparatos Z-Wave</em>.</p>

<h3>¿Ya tienes Home Assistant?</h3>
<p>Vienen todos los sensores que tengas ahí: <a href="../conectar-home-assistant-a-dosync/">cómo conectarlo</a>.</p>

<p>Los sensores WiFi a pila (Tuya, Shelly Door/Window) duermen casi todo el tiempo y no le contestan al teléfono, así que DoSync no puede leerlos directo. Si los tienes en tu Home Assistant, vienen con el resto.</p>

<h2>Cuatro rutinas para empezar</h2>
<p>Todas en <em>+ Nueva rutina → Cuando un aparato cambie</em>:</p>
<ol class="steps">
  <li><strong>Ventana abierta, aire apagado:</strong> el sensor de la ventana <em>se abra</em> → una escena que apaga el aire.</li>
  <li><strong>La luz del pasillo de noche:</strong> el sensor <em>detecte movimiento</em> → una escena que prende la luz. Otra rutina con <em>deje de detectar movimiento</em> y, en <em>Que siga así</em>, <strong>3 min seguidos</strong>, la apaga cuando de verdad no queda nadie: alguien quieto deja de verse en uno o dos minutos.</li>
  <li><strong>Se está calentando el refrigerador:</strong> el termómetro <em>pase de</em> 8° → <em>Avisarme con un sonido</em>, cada 15 minutos mientras siga pasando.</li>
  <li><strong>Agua en el piso:</strong> el sensor <em>detecte agua</em> → aviso con el sonido <em>sirena</em>.</li>
</ol>
<p>En <em>Solo si…</em> las afinas: la luz del pasillo, solo si otra luz está apagada (<strong>+ Un aparato</strong>), o solo entre las 22:00 y las 07:00 (<strong>+ Un horario</strong>). Y en <em>Que siga así</em>, el movimiento tiene que durar unos minutos antes de que la rutina se haga.</p>

<h2>Bueno saber</h2>
<ul>
  <li>DoSync no reemplaza una alarma ni un servicio de monitoreo: sus avisos dependen de que haya luz, WiFi e internet en el lugar y de tu teléfono.</li>
  <li>DoSync revisa los sensores cada medio minuto, más o menos: no es instantáneo. Para prender una luz al pasar, un sensor conectado directo a la luz responde más rápido.</li>
  <li>También puedes preguntar: <span class="say">¿qué temperatura hay en el cuarto?</span></li>
  <li>Para que los avisos te lleguen cuando no estás, pásale el sensor a un <a href="../telefono-viejo-hub-domotica/">hub en casa</a>. Los Shelly BLU necesitan un teléfono viejo como hub: una Raspberry Pi no los escucha.</li>
  <li>Si tu sensor no aparece o marca mal, dinos qué modelo es: <a href="mailto:rgiuliani@dosync.dev">rgiuliani@dosync.dev</a>.</li>
</ul>
''',
    },
  },

  # ─── Cerraduras, portones y puertas ─────────────────────────────────────────
  {
    'key': 'doors',
    'en': {
      'slug': 'smart-locks-gates-garage-doors',
      'title': 'Smart locks, gates and garage doors: control them from your phone without surprises',
      'short': 'Locks, gates and garage doors',
      'desc': 'How DoSync handles what lets people in: it always asks before opening, also in routines and scenes. Who can open, and how to set up a gate on a relay.',
      'minutes': 3,
      'body': f'''
<p class="lead">A light that turns on by mistake is a nuisance. A gate that opens by mistake is a problem. That's why DoSync treats anything that lets people in differently: <strong>it asks before opening, always</strong>.</p>

<h2>What asks and what doesn't</h2>
<ul>
  <li><strong>It asks:</strong> unlocking a lock, opening a gate or a garage door, disarming an alarm.</li>
  <li><strong>It doesn't ask:</strong> locking, closing, stopping, arming. The safe side goes straight through.</li>
  <li>It doesn't matter where the order came from: typed, by voice, a scene, a routine or an AI. All of them wait for you.</li>
</ul>
<p>The request shows up on the Home tab as <em>Waiting for your confirmation</em>. It expires after 15 minutes: a door you asked for at 7 doesn't open at 7:30.</p>

<h2>Which ones you can connect</h2>
<ul>
  <li><strong>Locks:</strong> Nuki, tedee, SwitchBot, the Z-Wave ones with a stick on the <a href="../dosync-hub-raspberry-pi/">DoSync hub</a>, and the ones you have in Home Assistant, SmartThings or Zigbee2MQTT.</li>
  <li><strong>Garage doors and gates:</strong> Tailwind, Somfy TaHoma, any motor you control with a relay (Shelly, Sonoff, Tasmota, Smart Life), and the ones with a radio remote, through a Broadlink with radio: <a href="../broadlink-learn-any-remote/">how to teach it the remote</a>.</li>
</ul>
<p>Look up the brand (Nuki, Shelly, Sonoff…) in <em>Devices → Add a device</em>.</p>

<h2>A gate on a relay: one thing to check</h2>
<p>A Shelly wired to the gate's motor looks like a plug to the app. DoSync goes by its name: if it says "gate", "garage", "door" or similar, it asks before doing anything. If you named it "Relay 1", it can't know.</p>
<ol class="steps">
  <li>Open its card under <em>My devices</em>.</li>
  <li>Give it a clear name, like "Yard gate".</li>
  <li>Check that <strong>Ask for confirmation</strong> is on. You can turn it on for any plug or relay.</li>
</ol>
<p class="note">If the same pulse opens and closes the gate, the app doesn't know which of the two it's going to do, so it asks both times. To know whether it's open, add a <a href="../door-motion-temperature-sensors/">door sensor</a>.</p>

<h2>In scenes and routines</h2>
<ul>
  <li>"Night" can <strong>lock</strong> the door by itself: that doesn't ask.</li>
  <li>If a scene includes opening, everything else is done and the opening waits for you.</li>
  <li>A routine that opens at a certain time doesn't open: it sends you a notice, and you confirm in the app. It's on purpose: an order nobody is looking at doesn't open your house.</li>
</ul>

<h2>Other people at home</h2>
<p>With a <a href="../old-phone-smart-home-hub/">hub</a>, each linked phone is an <em>owner</em> or a <em>member</em>. A member can't unlock or open until an owner turns on <em>Can unlock locks and gates and disarm the alarm</em> for their phone. And only owners see who did what.</p>

<h2>If someone picks up your phone</h2>
<p>Turn on <em>Settings → Security</em>: DoSync asks for your fingerprint, your face or a PIN before showing your home. <a href="../widget-quick-settings-app-lock/">How to set it up</a>.</p>

<h2>Good to know</h2>
<ul>
  <li>Want to be warned when a door opens? It's in <a href="../smart-home-alerts-while-away/">alerts while you're away</a>.</li>
  <li>Keep a physical key. No app works without power or internet everywhere.</li>
  <li>If your lock doesn't respond as expected, tell us which model it is: <a href="mailto:rgiuliani@dosync.dev">rgiuliani@dosync.dev</a>.</li>
</ul>
''',
    },
    'es': {
      'slug': 'cerraduras-portones-y-puertas',
      'title': 'Cerraduras, portones y puertas: manéjalos desde el celular sin sorpresas',
      'short': 'Cerraduras, portones y puertas',
      'desc': 'Cómo trata DoSync lo que deja entrar a alguien: siempre pregunta antes de abrir, también en rutinas y escenas. Quién puede abrir, y cómo armar un portón con un relé.',
      'minutes': 3,
      'body': f'''
<p class="lead">Una luz que se prende por error molesta. Un portón que se abre por error es un problema. Por eso DoSync trata distinto a todo lo que deja entrar a alguien: <strong>pregunta antes de abrir, siempre</strong>.</p>

<h2>Qué pregunta y qué no</h2>
<ul>
  <li><strong>Pregunta:</strong> destrabar una cerradura, abrir un portón o un garage, desarmar una alarma.</li>
  <li><strong>No pregunta:</strong> cerrar, trabar, detener, armar. Lo seguro pasa directo.</li>
  <li>No importa de dónde vino la orden: escrita, por voz, una escena, una rutina o una IA. Todas te esperan.</li>
</ul>
<p>El pedido aparece en la pestaña Casa como <em>Esperando tu confirmación</em>. Vence a los 15 minutos: una puerta que pediste a las 7 no se abre a las 7:30.</p>

<h2>Cuáles puedes conectar</h2>
<ul>
  <li><strong>Cerraduras:</strong> Nuki, tedee, SwitchBot, las Z-Wave con un stick en el <a href="../hub-dosync-raspberry-pi/">hub DoSync</a>, y las que tengas en Home Assistant, SmartThings o Zigbee2MQTT.</li>
  <li><strong>Portones y garages:</strong> Tailwind, Somfy TaHoma, cualquier motor que manejes con un relé (Shelly, Sonoff, Tasmota, Smart Life), y los de control remoto de radio, con un Broadlink con radio: <a href="../broadlink-aprender-cualquier-control/">cómo enseñarle el control</a>.</li>
</ul>
<p>Busca la marca (Nuki, Shelly, Sonoff…) en <em>Aparatos → Agregar un aparato</em>.</p>

<h2>Un portón con un relé: algo para revisar</h2>
<p>Un Shelly conectado al motor del portón es un enchufe para la app. DoSync se guía por el nombre: si dice "portón", "garage", "puerta" o algo parecido, pregunta antes de hacer nada. Si le pusiste "Relé 1", no puede saberlo.</p>
<ol class="steps">
  <li>Abre su tarjeta en <em>Mis aparatos</em>.</li>
  <li>Ponle un nombre claro, como "Portón del patio".</li>
  <li>Fíjate que <strong>Pedir confirmación</strong> esté activado. Puedes activarlo en cualquier enchufe o relé.</li>
</ol>
<p class="note">Si el mismo pulso abre y cierra el portón, la app no sabe cuál de las dos va a hacer, así que pregunta siempre. Para saber si está abierto, suma un <a href="../sensores-puerta-movimiento-temperatura/">sensor de puerta</a>.</p>

<h2>En escenas y rutinas</h2>
<ul>
  <li>"Noche" puede <strong>cerrar con llave</strong> sola: eso no pregunta.</li>
  <li>Si una escena incluye abrir algo, hace todo lo demás y esa parte te espera.</li>
  <li>Una rutina que abre a cierta hora no abre: te manda un aviso y lo confirmas en la app. Es a propósito: una orden que nadie está mirando no abre tu casa.</li>
</ul>

<h2>Las demás personas de la casa</h2>
<p>Con un <a href="../telefono-viejo-hub-domotica/">hub</a>, cada teléfono vinculado es <em>dueño</em> o <em>miembro</em>. Un miembro no puede destrabar ni abrir hasta que un dueño activa <em>Puede abrir cerraduras, portones y desarmar la alarma</em> para su teléfono. Y solo los dueños ven quién hizo qué.</p>

<h2>Si alguien agarra tu teléfono</h2>
<p>Activa <em>Ajustes → Seguridad</em>: DoSync pide tu huella, tu cara o un PIN antes de mostrar tu casa. <a href="../widget-ajustes-rapidos-y-bloqueo/">Cómo activarlo</a>.</p>

<h2>Bueno saber</h2>
<ul>
  <li>¿Quieres que te avise cuando se abre una puerta? Está en <a href="../avisos-de-seguridad-cuando-no-estas/">avisos cuando no estás</a>.</li>
  <li>Guarda una llave de las de siempre. Sin luz o sin internet, ninguna app te garantiza abrir.</li>
  <li>Si tu cerradura no responde como esperas, dinos qué modelo es: <a href="mailto:rgiuliani@dosync.dev">rgiuliani@dosync.dev</a>.</li>
</ul>
''',
    },
  },

  # ─── Home Assistant ─────────────────────────────────────────────────────────
  {
    'key': 'haconnect',
    'en': {
      'slug': 'connect-home-assistant-to-dosync',
      'title': 'Connect Home Assistant to DoSync, step by step',
      'short': 'Connect Home Assistant',
      'desc': 'Control what you have in Home Assistant by saying what you want, next to the rest of your devices. The token, what comes along and what stays there.',
      'minutes': 2,
      'body': f'''
<p class="lead">If you already run Home Assistant, you don't have to choose. DoSync connects to it and puts its devices on the same screen as the rest, so you can control them by saying what you want. Your Home Assistant stays exactly as it is.</p>

<h2>Step by step</h2>
<ol class="steps">
  <li><strong>Create a token.</strong> In Home Assistant, tap your user at the bottom left → <em>Security</em> → <em>Long-lived access tokens</em> → <em>Create token</em>. Copy it: it's shown only once.</li>
  <li><strong>Find its address.</strong> It's the one you type in the browser, with the port, for example <code>http://192.168.1.10:8123</code>. If you use Nabu Casa, its https address works too, also away from home.</li>
  <li><strong>In DoSync,</strong> go to <em>Settings → Accounts → Home Assistant</em>, tap <em>Connect</em>, and paste the address and the token.</li>
  <li>Tap <strong>Connect and import devices</strong>. They show up under <em>My devices</em>.</li>
  <li><strong>Put each one in its room.</strong> Rooms don't come along, and with them <span class="say">turn off everything in the living room</span> reaches Home Assistant's devices too.</li>
</ol>

<h2>What comes along</h2>
<ul>
  <li>Lights, switches, fans, blinds and garage doors, locks, thermostats and ACs, media players and vacuums.</li>
  <li>Your Home Assistant scenes and scripts, to start them from their card in DoSync.</li>
  <li>Sensors: temperature, humidity, CO₂, power, door and window, motion and water. They work for <a href="../door-motion-temperature-sensors/">DoSync routines</a>.</li>
  <li>Lists, numbers and buttons you created there.</li>
</ul>

<h2>What stays in Home Assistant</h2>
<ul>
  <li>Automations and dashboards: they keep running and showing there.</li>
  <li>Cameras and alarm panels.</li>
  <li>Energy history and graphs.</li>
</ul>

<h2>Good to know</h2>
<ul>
  <li>Did you add devices later? Tap <em>Find new devices</em> on the Home Assistant account.</li>
  <li>Opening a lock or a garage door <a href="../smart-locks-gates-garage-doors/">asks you to confirm</a> in DoSync, even if Home Assistant doesn't ask.</li>
  <li>The token gives full access to your Home Assistant. DoSync stores it encrypted on your phone. If you lose the phone, delete the token in Home Assistant and that's it.</li>
  <li>Away from home, without Nabu Casa, you need a <a href="../old-phone-smart-home-hub/">DoSync hub</a> with those devices handed over.</li>
  <li>Avoid the same routine in both places: it would run twice.</li>
</ul>
<p class="note">If something of yours doesn't show up, write to us: <a href="mailto:rgiuliani@dosync.dev">rgiuliani@dosync.dev</a>.</p>
''',
    },
    'es': {
      'slug': 'conectar-home-assistant-a-dosync',
      'title': 'Conecta Home Assistant a DoSync, paso a paso',
      'short': 'Conectar Home Assistant',
      'desc': 'Maneja lo que tienes en Home Assistant diciendo lo que quieres, junto al resto de tus aparatos. El token, qué viene y qué se queda allá.',
      'minutes': 2,
      'body': f'''
<p class="lead">Si ya usas Home Assistant, no tienes que elegir. DoSync se conecta y pone sus aparatos en la misma pantalla que el resto, para que los manejes diciendo lo que quieres. Tu Home Assistant queda tal como está.</p>

<h2>Paso a paso</h2>
<ol class="steps">
  <li><strong>Crea un token.</strong> En Home Assistant, toca tu usuario abajo a la izquierda → <em>Seguridad</em> → <em>Tokens de acceso de larga duración</em> → <em>Crear token</em>. Cópialo: se muestra una sola vez.</li>
  <li><strong>Busca su dirección.</strong> Es la que escribes en el navegador, con el puerto, por ejemplo <code>http://192.168.1.10:8123</code>. Si usas Nabu Casa, su dirección https también sirve, incluso fuera de casa.</li>
  <li><strong>En DoSync,</strong> ve a <em>Ajustes → Cuentas → Home Assistant</em>, toca <em>Conectar</em> y pega la dirección y el token.</li>
  <li>Toca <strong>Conectar y traer aparatos</strong>. Aparecen en <em>Mis aparatos</em>.</li>
  <li><strong>Pon cada uno en su lugar.</strong> Los cuartos no vienen, y con ellos <span class="say">apaga todo en el living</span> también llega a los aparatos de Home Assistant.</li>
</ol>

<h2>Qué viene</h2>
<ul>
  <li>Luces, interruptores, ventiladores, persianas y portones, cerraduras, termostatos y aires, parlantes y teles, y aspiradoras.</li>
  <li>Tus escenas y scripts de Home Assistant, para arrancarlos desde su tarjeta en DoSync.</li>
  <li>Sensores: temperatura, humedad, CO₂, consumo, puerta y ventana, movimiento y agua. Sirven para las <a href="../sensores-puerta-movimiento-temperatura/">rutinas de DoSync</a>.</li>
  <li>Las listas, números y botones que creaste ahí.</li>
</ul>

<h2>Qué se queda en Home Assistant</h2>
<ul>
  <li>Las automatizaciones y los paneles: siguen corriendo y viéndose ahí.</li>
  <li>Las cámaras y las centrales de alarma.</li>
  <li>El historial y los gráficos de energía.</li>
</ul>

<h2>Bueno saber</h2>
<ul>
  <li>¿Agregaste aparatos después? Toca <em>Buscar aparatos nuevos</em> en la cuenta de Home Assistant.</li>
  <li>Abrir una cerradura o un portón te <a href="../cerraduras-portones-y-puertas/">pide confirmar</a> en DoSync, aunque Home Assistant no lo pida.</li>
  <li>El token da acceso completo a tu Home Assistant. DoSync lo guarda cifrado en tu teléfono. Si pierdes el teléfono, borra el token en Home Assistant y listo.</li>
  <li>Fuera de casa, sin Nabu Casa, necesitas un <a href="../telefono-viejo-hub-domotica/">hub DoSync</a> con esos aparatos pasados.</li>
  <li>No armes la misma rutina en los dos lados: correría dos veces.</li>
</ul>
<p class="note">Si algo tuyo no aparece, escríbenos: <a href="mailto:rgiuliani@dosync.dev">rgiuliani@dosync.dev</a>.</p>
''',
    },
  },

  # ─── Hub en una Raspberry Pi ────────────────────────────────────────────────
  {
    'key': 'pi',
    'en': {
      'slug': 'dosync-hub-raspberry-pi',
      'title': 'DoSync hub on a Raspberry Pi: install it with one command',
      'short': 'The hub on a Raspberry Pi',
      'desc': 'A small computer that stays home, runs your routines and answers you from anywhere. What you need, the install command and how to link your phones.',
      'minutes': 3,
      'body': f'''
<p class="lead">You don't need a hub to use DoSync. But if you have a Raspberry Pi or an old computer that's always on, it can control your devices when the phone isn't home: it runs the routines and answers you from outside. It's free and optional.</p>

<h2>Raspberry Pi or old phone?</h2>
<div class="compare">
  <div class="card"><h3>Raspberry Pi or computer</h3><ul>
    <li>Always on, connected by cable if you want</li>
    <li>Controls <strong>Matter</strong> devices over Wi-Fi directly, and <strong>Zigbee</strong> or <strong>Z-Wave</strong> with a USB adapter</li>
    <li>Installed with one command in the terminal</li>
    <li>For infrared, it needs a Broadlink</li>
  </ul></div>
  <div class="card"><h3>Old Android phone</h3><ul>
    <li>You don't buy anything and don't use a terminal</li>
    <li>It has its own battery, Bluetooth and often infrared</li>
    <li>It doesn't control Matter by itself</li>
    <li><a href="../old-phone-smart-home-hub/">How to set it up</a></li>
  </ul></div>
</div>

<h2>What you need</h2>
<ul>
  <li>A <strong>Raspberry Pi 3, 4 or 5</strong> with the <strong>64-bit</strong> Raspberry Pi OS, or any computer with Debian, Ubuntu or another Linux with systemd.</li>
  <li>That it's on the same network as your devices.</li>
  <li>The DoSync app on your phone.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
  <li><strong>Install the hub.</strong> In the Raspberry Pi's terminal (or over SSH), paste:<br><code>curl -fsSL https://raw.githubusercontent.com/giulianireg-spec/dosync-app-beta/main/hub/install.sh | sudo sh</code><br>It takes a couple of minutes. It checks DoSync's signature before installing anything, and leaves it starting by itself. If it asks for a password (it does on Ubuntu), it's the one for your user on that computer, the one you log in with; nothing shows while you type it, and that's normal.</li>
  <li><strong>Link your phone.</strong> When it finishes, it shows a QR code. On the same Wi-Fi, point your phone's camera at it, or type the 16-character code in <em>Settings → DoSync hub → Link a hub</em>. It works once, for 10 minutes; for another one: <code>sudo dosync-hub vincular</code></li>
  <li><strong>Hand over the devices you already have:</strong> <em>Settings → DoSync hub → Choose which devices the hub controls</em>. What you add from then on goes to the hub by itself.</li>
  <li><strong>Try it from outside:</strong> turn off your phone's Wi-Fi and turn on a light. The order goes through an encrypted relay, with no ports to open on your router.</li>
</ol>

<h2>Who does what</h2>
<p>The first phone you link is the <strong>owner</strong>: it chooses which devices the hub controls and hands it the routines. The next ones are <strong>members</strong>: they use the devices, and need your permission to open a lock or a gate. You can change it in <em>Settings → DoSync hub</em>.</p>
<p>To link another phone, you don't need the terminal: on an owner phone, <em>Settings → DoSync hub → <strong>Link another phone</strong></em>, choose owner or member, and the other phone scans the QR. The code works once.</p>

<h2>Matter devices</h2>
<p>In <em>Settings → DoSync hub</em>, tap <strong>Add a Matter device</strong> and type its 11-digit code. It works for Matter over Wi-Fi; Matter over Thread isn't supported yet.</p>

<h2>Zigbee devices</h2>
<p>With a Zigbee USB adapter (dongle) plugged into the hub, the hub runs its own Zigbee network, without Home Assistant or any other app. It knows thousands of models, Tuya's Zigbee devices included.</p>
<ol class="steps">
  <li>In <em>Settings → DoSync hub</em>, tap <strong>Use the Zigbee dongle</strong>. If the dongle already had a network (from Home Assistant, for example), it's erased and those devices have to be added again.</li>
  <li>Tap <strong>Add Zigbee devices</strong> and put the device in pairing mode (usually by holding its button for a few seconds). The network stays open for 2 minutes.</li>
</ol>
<p>Zigbee sensors report at once and set off routines without waiting. If you try it, tell us how it went: <a href="mailto:rgiuliani@dosync.dev">rgiuliani@dosync.dev</a>.</p>

<h2>Z-Wave devices</h2>
<p>With a Z-Wave USB stick plugged into the hub, the hub is the controller of its own Z-Wave network, without Home Assistant or any other app: switches, dimmers, plugs, shades, locks, garage doors, thermostats and sensors. The stick and the devices have to be from the same region: the frequency differs between the Americas and Europe.</p>
<ol class="steps">
  <li>In <em>Settings → DoSync hub</em>, tap <strong>Use the Z-Wave stick</strong>. Nothing gets erased: if the stick already had devices, they show up on their own.</li>
  <li>Tap <strong>Add Z-Wave devices</strong> and put the device in pairing mode (usually by pressing its button once, or three times in a row). The network stays open for 2 minutes. If the device asks for its PIN, type the first 5 digits of the code on its label.</li>
  <li>If none shows up, the device is probably still in another Z-Wave network: tap <strong>Remove it from its old network</strong>, press its button as if to pair it, and add it again.</li>
</ol>
<p>Z-Wave sensors report at once and set off routines without waiting. If you try it, tell us how it went: <a href="mailto:rgiuliani@dosync.dev">rgiuliani@dosync.dev</a>.</p>

<h2>Good to know</h2>
<ul>
  <li>It updates itself, only with versions signed by DoSync. If a new one doesn't start, it goes back to the previous one.</li>
  <li>To check that it's working: <code>sudo dosync-hub estado</code></li>
  <li>If someone has physical access to the Raspberry Pi, they could read its memory card. Keep it inside the house, and if you lose it, see below.</li>
  <li>If it doesn't start, run the installer again. If you installed it on or after 15 December 2026 and before version 0.4.0, you need to: those versions crashed at start and couldn't update themselves. Your data stays as it was.</li>
  <li>An AI agent that speaks MCP (like Claude Desktop) can use the hub's devices over SSH, with <code>sudo dosync-hub mcp</code>. What's sensitive, like opening a gate, waits for you to confirm it in the app. How to set it up is in the full guide.</li>
  <li>All the commands, and how to uninstall it, are in the <a href="{HUB_GUIDE_EN}">full guide on GitHub</a>.</li>
</ul>

<h2 id="lost">If you lose the hub or give it away</h2>
<p>The hub's data isn't encrypted on its memory card. Nobody can read it over the network, but whoever has the card in their hands can. If the hub is stolen or lost:</p>
<ul>
  <li>Change the AI key you gave it for the cameras: delete it on your AI provider's page and create a new one.</li>
  <li>Change the password of the brand accounts you gave the hub (Smart Life or Tuya, for example), and the access keys if you created any for DoSync.</li>
  <li>Change the cameras' passwords.</li>
  <li>On your phone, <em>Settings → DoSync hub → <strong>Unlink the hub</strong></em>.</li>
</ul>
<p>Before you give it away or sell it, erase its data: uninstall the hub (the commands are in the full guide) or format the memory card. If the hub is a phone, on that phone: <em>Settings → DoSync hub → <strong>Turn off and erase everything</strong></em>.</p>
''',
    },
    'es': {
      'slug': 'hub-dosync-raspberry-pi',
      'title': 'Hub DoSync en una Raspberry Pi: instálalo con un comando',
      'short': 'El hub en una Raspberry Pi',
      'desc': 'Una computadora chica que queda en casa, corre tus rutinas y te responde desde donde estés. Qué necesitas, el comando y cómo vincular tus teléfonos.',
      'minutes': 3,
      'body': f'''
<p class="lead">No necesitas un hub para usar DoSync. Pero si tienes una Raspberry Pi o una computadora vieja siempre prendida, puede manejar tus aparatos cuando el teléfono no está en casa: corre las rutinas y te responde desde afuera. Es gratis y opcional.</p>

<h2>¿Raspberry Pi o teléfono viejo?</h2>
<div class="compare">
  <div class="card"><h3>Raspberry Pi o computadora</h3><ul>
    <li>Siempre prendida, con cable de red si quieres</li>
    <li>Maneja directo los aparatos <strong>Matter</strong> por WiFi, y <strong>Zigbee</strong> o <strong>Z-Wave</strong> con un adaptador USB</li>
    <li>Se instala con un comando en la terminal</li>
    <li>Para el infrarrojo, necesita un Broadlink</li>
  </ul></div>
  <div class="card"><h3>Un Android viejo</h3><ul>
    <li>No compras nada ni usas una terminal</li>
    <li>Tiene batería propia, Bluetooth y muchas veces infrarrojo</li>
    <li>No maneja Matter por sí solo</li>
    <li><a href="../telefono-viejo-hub-domotica/">Cómo armarlo</a></li>
  </ul></div>
</div>

<h2>Qué necesitas</h2>
<ul>
  <li>Una <strong>Raspberry Pi 3, 4 o 5</strong> con Raspberry Pi OS de <strong>64 bits</strong>, o cualquier computadora con Debian, Ubuntu u otro Linux con systemd.</li>
  <li>Que esté en la misma red que tus aparatos.</li>
  <li>La app DoSync en tu teléfono.</li>
</ul>

<h2>Paso a paso</h2>
<ol class="steps">
  <li><strong>Instala el hub.</strong> En la terminal de la Raspberry Pi (o por SSH), pega:<br><code>curl -fsSL https://raw.githubusercontent.com/giulianireg-spec/dosync-app-beta/main/hub/install.sh | sudo sh</code><br>Tarda un par de minutos. Comprueba la firma de DoSync antes de instalar nada, y queda arrancando solo. Si te pide una contraseña (en Ubuntu pasa), es la de tu usuario en esa computadora, la que usas para entrar; mientras la escribes no se ve nada, y es normal.</li>
  <li><strong>Vincula tu teléfono.</strong> Al terminar muestra un QR. En el mismo WiFi, apúntale con la cámara del teléfono, o escribe el código de 16 caracteres en <em>Ajustes → Hub DoSync → Vincular un hub</em>. Sirve una vez, por 10 minutos; para pedir otro: <code>sudo dosync-hub vincular</code></li>
  <li><strong>Pásale los aparatos que ya tienes:</strong> <em>Ajustes → Hub DoSync → Elegir qué aparatos maneja el hub</em>. Lo que agregues desde entonces pasa solo al hub.</li>
  <li><strong>Pruébalo desde afuera:</strong> apaga el WiFi del teléfono y prende una luz. La orden va por un relevo cifrado, sin abrir puertos en el router.</li>
</ol>

<h2>Quién hace qué</h2>
<p>El primer teléfono que vinculas es el <strong>dueño</strong>: elige qué aparatos maneja el hub y le pasa las rutinas. Los que siguen son <strong>miembros</strong>: usan los aparatos, y necesitan tu permiso para abrir una cerradura o un portón. Puedes cambiarlo en <em>Ajustes → Hub DoSync</em>.</p>
<p>Para vincular otro teléfono no hace falta la terminal: en un teléfono dueño, <em>Ajustes → Hub DoSync → <strong>Vincular otro teléfono</strong></em>, elige dueño o miembro, y el otro teléfono escanea el QR. El código sirve una sola vez.</p>

<h2>Aparatos Matter</h2>
<p>En <em>Ajustes → Hub DoSync</em>, toca <strong>Agregar un aparato Matter</strong> y escribe su código de 11 dígitos. Funciona con Matter por WiFi; Matter por Thread, todavía no.</p>

<h2>Aparatos Zigbee</h2>
<p>Con un adaptador Zigbee USB (dongle) enchufado al hub, el hub arma su propia red Zigbee, sin Home Assistant ni otra app. Reconoce miles de modelos, también los Zigbee de Tuya.</p>
<ol class="steps">
  <li>En <em>Ajustes → Hub DoSync</em>, toca <strong>Usar el dongle Zigbee</strong>. Si el dongle ya tenía una red (de Home Assistant, por ejemplo), esa se borra y sus aparatos hay que volver a sumarlos.</li>
  <li>Toca <strong>Sumar aparatos Zigbee</strong> y pon el aparato en modo de emparejamiento (casi siempre, manteniendo apretado su botón unos segundos). La red queda abierta 2 minutos.</li>
</ol>
<p>Los sensores Zigbee avisan al instante y disparan las rutinas sin esperar. Si lo pruebas, cuéntanos cómo te fue: <a href="mailto:rgiuliani@dosync.dev">rgiuliani@dosync.dev</a>.</p>

<h2>Aparatos Z-Wave</h2>
<p>Con un stick Z-Wave USB enchufado al hub, el hub es el controlador de su propia red Z-Wave, sin Home Assistant ni otra app: llaves, dimmers, enchufes, persianas, cerraduras, portones, termostatos y sensores. El stick y los aparatos tienen que ser de la misma región: la frecuencia cambia entre América y Europa.</p>
<ol class="steps">
  <li>En <em>Ajustes → Hub DoSync</em>, toca <strong>Usar el stick Z-Wave</strong>. No se borra nada: si el stick ya tenía aparatos, aparecen solos.</li>
  <li>Toca <strong>Sumar aparatos Z-Wave</strong> y pon el aparato en modo de emparejamiento (casi siempre, apretando su botón una vez, o tres veces seguidas). La red queda abierta 2 minutos. Si el aparato pide su PIN, escribe los 5 primeros números del código de su etiqueta.</li>
  <li>Si no aparece ninguno, seguramente el aparato todavía está en otra red Z-Wave: toca <strong>Sacarlo de su red anterior</strong>, aprieta su botón como para emparejarlo y vuelve a sumarlo.</li>
</ol>
<p>Los sensores Z-Wave avisan al instante y disparan las rutinas sin esperar. Si lo pruebas, cuéntanos cómo te fue: <a href="mailto:rgiuliani@dosync.dev">rgiuliani@dosync.dev</a>.</p>

<h2>Bueno saber</h2>
<ul>
  <li>Se actualiza solo, siempre con versiones firmadas por DoSync. Si una nueva no arranca, vuelve a la anterior.</li>
  <li>Para ver si está funcionando: <code>sudo dosync-hub estado</code></li>
  <li>Quien tenga la Raspberry Pi en la mano podría leer su tarjeta de memoria. Déjala adentro de la casa, y si la pierdes, mira abajo.</li>
  <li>Si no arranca, vuelve a correr el instalador. Si lo instalaste desde el 15 de diciembre de 2026 y antes de la versión 0.4.0, hace falta: esas versiones se caían al arrancar y no podían actualizarse solas. Tus datos quedan como estaban.</li>
  <li>Un agente de IA que entiende MCP (como Claude Desktop) puede usar los aparatos del hub por SSH, con <code>sudo dosync-hub mcp</code>. Lo delicado, como abrir un portón, espera que lo confirmes en la app. Cómo configurarlo está en la guía completa.</li>
  <li>Todos los comandos, y cómo desinstalarlo, están en la <a href="{HUB_GUIDE_ES}">guía completa en GitHub</a>.</li>
</ul>

<h2 id="perdido">Si pierdes el hub o lo regalas</h2>
<p>Los datos del hub no están cifrados en su tarjeta de memoria. Por la red nadie puede leerlos, pero quien tenga la tarjeta en la mano, sí. Si te roban el hub o lo pierdes:</p>
<ul>
  <li>Cambia la clave de la IA que le pasaste para las cámaras: bórrala en la página de tu proveedor de IA y crea otra.</li>
  <li>Cambia la contraseña de las cuentas de marcas que le pasaste al hub (Smart Life o Tuya, por ejemplo), y las claves de acceso si creaste alguna para DoSync.</li>
  <li>Cambia las contraseñas de las cámaras.</li>
  <li>En tu teléfono, <em>Ajustes → Hub DoSync → <strong>Desvincular el hub</strong></em>.</li>
</ul>
<p>Antes de regalarlo o venderlo, borra sus datos: desinstala el hub (los comandos están en la guía completa) o formatea la tarjeta de memoria. Si el hub es un teléfono, en ese teléfono: <em>Ajustes → Hub DoSync → <strong>Apagar y borrar todo</strong></em>.</p>
''',
    },
  },

  # ─── Widget, ajustes rápidos y bloqueo ──────────────────────────────────────
  {
    'key': 'widget',
    'en': {
      'slug': 'widget-quick-settings-app-lock',
      'title': 'Control your home in one tap: the widget, quick settings and the app lock',
      'short': 'Widget, quick settings and app lock',
      'desc': 'Run a scene from the home screen or the quick settings, without opening the app. And lock DoSync with your fingerprint or a PIN so nobody else can use it.',
      'minutes': 2,
      'body': '''
<p class="lead">For what you do every day, opening an app is too much. DoSync puts your scenes on the phone's home screen and in the quick settings, one tap away. And if you share the phone or leave it lying around, you can lock it.</p>

<h2>First, a scene</h2>
<p>The shortcuts run scenes. If you don't have any, create one in the Routines tab: "night", "movie", "leaving". <a href="../smart-home-scenes-and-routines-explained/">Scenes and routines, explained</a>.</p>

<h2>The home screen widget</h2>
<ol class="steps">
  <li>Press and hold an empty spot on the home screen and tap <em>Widgets</em>.</li>
  <li>Look for <strong>DoSync</strong> and drag it wherever you like.</li>
  <li>It shows your first four scenes, and a microphone to say an order without opening the app.</li>
</ol>

<h2>Quick settings</h2>
<p>They're the buttons you see when you swipe down from the top (Wi-Fi, flashlight…). Swipe down twice, tap the pencil and drag up <strong>DoSync 1</strong>. There are three (DoSync 1, 2 and 3), one for each of your first three scenes. They're handy because they work from any app.</p>

<h2>Lock the app</h2>
<p>Anyone holding your unlocked phone could open DoSync and control your home. To prevent it, go to <em>Settings → Security</em>:</p>
<ul>
  <li><strong>With the phone's lock:</strong> your fingerprint, your face, or the PIN you already use.</li>
  <li><strong>With a DoSync PIN:</strong> a different one, from 4 to 8 digits. Useful if other people know your phone's PIN.</li>
</ul>
<p>Then choose when it asks: every time you come back, or after 1 or 5 minutes.</p>

<h2>And the shortcuts?</h2>
<ul>
  <li>With the lock on, scenes from the widget and the quick settings also ask to unlock. If you'd rather have them run directly, turn that off on the same card.</li>
  <li>The widget's microphone always asks to unlock, because by voice you can ask for anything.</li>
  <li>If a scene opens a door or a gate, that part <a href="../smart-locks-gates-garage-doors/">waits for your confirmation</a> in the app.</li>
</ul>

<h2>Good to know</h2>
<ul>
  <li>Alerts still arrive with the app locked.</li>
  <li>If you use a DoSync PIN and your phone has no screen lock, write the PIN down: if you forget it, the only way back in is to erase the app's data. <a href="../several-homes-and-backup/">Make a backup</a>.</li>
</ul>
''',
    },
    'es': {
      'slug': 'widget-ajustes-rapidos-y-bloqueo',
      'title': 'Tu casa a un toque: el widget, los ajustes rápidos y el bloqueo de la app',
      'short': 'Widget, ajustes rápidos y bloqueo',
      'desc': 'Haz una escena desde la pantalla de inicio o los ajustes rápidos, sin abrir la app. Y bloquea DoSync con tu huella o un PIN para que no lo use nadie más.',
      'minutes': 2,
      'body': '''
<p class="lead">Para lo de todos los días, abrir una app es mucho. DoSync pone tus escenas en la pantalla de inicio del teléfono y en los ajustes rápidos, a un toque. Y si compartes el teléfono o lo dejas por ahí, puedes bloquearlo.</p>

<h2>Primero, una escena</h2>
<p>Los atajos hacen escenas. Si todavía no tienes, crea una en la pestaña Rutinas: "noche", "cine", "salida". <a href="../escenas-y-rutinas-explicado-facil/">Escenas y rutinas, explicado fácil</a>.</p>

<h2>El widget de la pantalla de inicio</h2>
<ol class="steps">
  <li>Deja apretado un lugar vacío de la pantalla de inicio y toca <em>Widgets</em>.</li>
  <li>Busca <strong>DoSync</strong> y arrástralo adonde quieras.</li>
  <li>Muestra tus primeras cuatro escenas y un micrófono para decir una orden sin abrir la app.</li>
</ol>

<h2>Los ajustes rápidos</h2>
<p>Son los botones que ves al deslizar desde arriba (WiFi, linterna…). Desliza dos veces hacia abajo, toca el lápiz y arrastra <strong>DoSync 1</strong> hacia arriba. Hay tres (DoSync 1, 2 y 3), uno para cada una de tus primeras tres escenas. Son cómodos porque funcionan desde cualquier app.</p>

<h2>Bloquear la app</h2>
<p>Quien tenga tu teléfono desbloqueado en la mano podría abrir DoSync y manejar tu casa. Para evitarlo, ve a <em>Ajustes → Seguridad</em>:</p>
<ul>
  <li><strong>Con el bloqueo del teléfono:</strong> tu huella, tu cara o el PIN que ya usas.</li>
  <li><strong>Con un PIN de DoSync:</strong> uno distinto, de 4 a 8 números. Sirve si otras personas saben el PIN de tu teléfono.</li>
</ul>
<p>Después eliges cuándo pedirlo: siempre al volver, o después de 1 o 5 minutos.</p>

<h2>¿Y los atajos?</h2>
<ul>
  <li>Con el bloqueo puesto, las escenas del widget y de los ajustes rápidos también piden desbloquear. Si prefieres que se hagan directo, apágalo en la misma tarjeta.</li>
  <li>El micrófono del widget siempre pide desbloquear, porque con la voz se puede pedir cualquier cosa.</li>
  <li>Si una escena abre una puerta o un portón, esa parte <a href="../cerraduras-portones-y-puertas/">espera tu confirmación</a> en la app.</li>
</ul>

<h2>Bueno saber</h2>
<ul>
  <li>Los avisos llegan igual con la app bloqueada.</li>
  <li>Si usas un PIN de DoSync y tu teléfono no tiene bloqueo de pantalla, anótalo: si lo olvidas, la única forma de volver a entrar es borrar los datos de la app. <a href="../varias-casas-y-respaldo/">Haz un respaldo</a>.</li>
</ul>
''',
    },
  },
  # ─── Seguridad y privacidad ─────────────────────────────────────────────────
  {
    'key': 'privacy',
    'en': {
      'slug': 'is-dosync-safe-privacy-security',
      'title': 'Is DoSync safe? How it protects your home, your cameras and your data',
      'short': 'Security and privacy',
      'desc': "What stays on your phone, what always asks for confirmation, how the hub and remote access are encrypted, what happens with camera photos, and what DoSync can't protect.",
      'minutes': 4,
      'body': '''
<p class="lead">DoSync handles things that matter: the door, the gate, the cameras. This page explains what the app does to protect them, what leaves your phone and what doesn't, and what it can't protect. The app is closed source; the <a href="/">protocol it's built on</a> is open.</p>

<h2>What stays on your phone</h2>
<ul>
  <li><strong>Your devices, scenes, routines and history</strong> are stored only on your phone.</li>
  <li><strong>Passwords and keys</strong> for your devices, brand accounts and AI are stored encrypted in Android's secure storage. They only travel to the device or service they belong to.</li>
  <li><strong>There's no DoSync account.</strong> There's no server of ours with a list of your devices, and the app collects no usage data.</li>
</ul>

<h2>What always asks for confirmation</h2>
<p>Some actions wait for a person to say yes, wherever the command comes from: a button, a typed command, a routine or an AI.</p>
<ul>
  <li><strong>Unlocking a lock,</strong> on any device.</li>
  <li><strong>Opening a gate or a garage door.</strong></li>
  <li><strong>Turning on an oven or changing its temperature.</strong></li>
  <li><strong>Other risky actions,</strong> like stopping a 3D printer or sending a drone home.</li>
</ul>
<p>You can remove the confirmation for a specific device, but an AI can't. Even if an AI "decides" to open the door, the app still asks you. The same goes for an AI agent connected to the hub over MCP: what it does shows up in the history as "Agent (MCP)", and what's sensitive waits for you. And you can lock the app with your phone's fingerprint, face or PIN, or with a DoSync PIN.</p>

<h2>The history</h2>
<p>Every action is logged, with who asked for it and what happened. Each entry keeps a fingerprint (hash) of the one before it: if someone deletes or edits an entry in the middle, the app notices. It can't stop someone who rewrites the whole history on your phone, and it doesn't claim to.</p>

<h2>The hub and remote access</h2>
<ul>
  <li><strong>End-to-end encrypted.</strong> Everything between your phone and the hub is encrypted with Noise, the same scheme ESPHome uses. The first time they pair with a one-time code (the QR the hub shows); after that each phone gets its own key, kept in its secure storage.</li>
  <li><strong>The relay for remote access only sees bytes it can't read.</strong> You don't need to open router ports. The hub signs a challenge when it connects, so no one else can pose as your hub.</li>
  <li><strong>Hub updates</strong> come only from DoSync's public repository and are digitally signed (Ed25519). A file that is unsigned, signed with another key or from anywhere else is never installed. If a new version fails to start three times in a row, the hub goes back to the previous one on its own.</li>
  <li><strong>The adapter catalog</strong> the app downloads and <strong>the hub's person detector</strong> are signed too. Even with a valid signature, an adapter can only talk to your home network.</li>
</ul>

<h2>Cameras</h2>
<ul>
  <li><strong>The camera's username and password</strong> are stored encrypted and only sent to that same camera.</li>
  <li><strong>"Alert only when it sees a person":</strong> a detector on the hub checks the photo first, offline. If you set up an AI, the photo also goes to that AI, with a daily cap.</li>
  <li><strong>The hub keeps only alert photos,</strong> in a folder only it can read, and deletes old ones.</li>
  <li><strong>DoSync doesn't record video and isn't a replacement for an alarm.</strong> More in the <a href="../security-camera-as-motion-sensor/">camera guide</a>.</li>
</ul>

<h2>DoSync's servers (both optional)</h2>
<ul>
  <li><strong>The app's AI subscription</strong> forwards your command and a short list of your devices to the AI, and keeps no commands, answers or photos. It stores an identifier for your Google Play subscription and how many credits you have left. To stop abuse it counts requests per connection using a fingerprint of your internet address (not the address itself), and deletes it after a few hours.</li>
  <li><strong>The hub relay</strong> only passes encrypted bytes.</li>
</ul>

<h2>What DoSync can't protect</h2>
<ul>
  <li><strong>An unlocked phone without the app lock:</strong> whoever holds it controls the home.</li>
  <li><strong>Many local devices talk without encryption,</strong> because that's how their maker built them. Anyone on your Wi-Fi can talk to them, with or without DoSync. Protect your Wi-Fi with a strong password and, if you can, keep a separate network for guests.</li>
  <li><strong>Brand clouds</strong> (Smart Life, LG, SmartThings and others): when you connect an account, those devices' security also depends on that brand.</li>
  <li><strong>The cloud AI you choose</strong> receives what you send it. That provider's privacy policy applies.</li>
</ul>

<h2>How to report a security issue</h2>
<p>Email <a href="mailto:rgiuliani@dosync.dev?subject=Security">rgiuliani@dosync.dev</a> with the subject "Security". I'll reply within 7 days. Please don't publish it until it's fixed; I'll let you know when the fix ships and, if you like, credit you in the release notes.</p>
''',
    },
    'es': {
      'slug': 'es-seguro-dosync-privacidad-seguridad',
      'title': '¿Es seguro DoSync? Cómo protege tu casa, tus cámaras y tus datos',
      'short': 'Seguridad y privacidad',
      'desc': 'Qué se queda en tu teléfono, qué pide siempre confirmación, cómo se cifran el hub y el acceso desde afuera, qué pasa con las fotos de las cámaras y qué no puede proteger DoSync.',
      'minutes': 4,
      'body': '''
<p class="lead">DoSync maneja cosas que importan: la puerta, el portón, las cámaras. Esta página cuenta qué hace la app para protegerlas, qué sale de tu teléfono y qué no, y qué cosas no puede proteger. La app es de código cerrado; el <a href="/">protocolo en el que se basa</a> es abierto.</p>

<h2>Lo que se queda en tu teléfono</h2>
<ul>
  <li><strong>Tus aparatos, escenas, rutinas e historial</strong> se guardan solo en tu teléfono.</li>
  <li><strong>Las contraseñas y claves</strong> de tus aparatos, tus cuentas de marcas y tu IA se guardan cifradas en el almacenamiento seguro de Android. Solo viajan hacia el aparato o el servicio al que pertenecen.</li>
  <li><strong>No hay cuenta de DoSync.</strong> No hay un servidor nuestro con la lista de tus aparatos, y la app no recopila datos de uso.</li>
</ul>

<h2>Lo que siempre pide confirmación</h2>
<p>Algunas acciones esperan que una persona diga que sí, venga la orden de donde venga: un botón, una orden escrita, una rutina o una IA.</p>
<ul>
  <li><strong>Abrir una cerradura,</strong> en cualquier aparato.</li>
  <li><strong>Abrir un portón o un garaje.</strong></li>
  <li><strong>Prender un horno o cambiarle la temperatura.</strong></li>
  <li><strong>Otras acciones de riesgo,</strong> como detener una impresora 3D o mandar a volver a un dron.</li>
</ul>
<p>Puedes quitarle la confirmación a un aparato en particular, pero la IA no puede: aunque una IA "decida" abrir la puerta, la app igual te pregunta. Lo mismo un agente de IA conectado al hub por MCP: lo que hace queda en el historial como "Agente (MCP)", y lo delicado te espera. Y puedes bloquear la app con la huella, el rostro o el PIN del teléfono, o con un PIN propio de DoSync.</p>

<h2>El historial</h2>
<p>Cada acción queda anotada, con quién la pidió y qué pasó. Cada registro guarda una huella (hash) del anterior: si alguien borra o cambia uno del medio, la app lo detecta. No resiste a alguien que reescriba el historial completo dentro de tu teléfono, y no pretende hacerlo.</p>

<h2>El hub y el acceso desde afuera</h2>
<ul>
  <li><strong>Cifrado de punta a punta.</strong> Entre tu teléfono y el hub va todo cifrado con Noise, el mismo esquema que usa ESPHome. La primera vez se vinculan con un código de un solo uso (el QR que muestra el hub); después, cada teléfono recibe su propia clave, que queda en su almacenamiento seguro.</li>
  <li><strong>El relevo para usarlo desde afuera solo ve bytes que no puede leer.</strong> No hace falta abrir puertos del router. El hub firma un desafío al conectarse, para que nadie más pueda hacerse pasar por él.</li>
  <li><strong>Las actualizaciones del hub</strong> se bajan solo del repositorio público de DoSync y llevan firma digital (Ed25519). Un archivo sin firma, con otra firma o de otro lugar no se instala nunca. Si una versión nueva no arranca bien tres veces seguidas, el hub vuelve solo a la anterior.</li>
  <li><strong>El catálogo de adaptadores</strong> que baja la app y <strong>el detector de personas</strong> del hub también van firmados. Aun con una firma válida, un adaptador solo puede hablar con la red de tu casa.</li>
</ul>

<h2>Las cámaras</h2>
<ul>
  <li><strong>El usuario y la contraseña de la cámara</strong> se guardan cifrados y solo se mandan a esa misma cámara.</li>
  <li><strong>"Avisar solo si ve a una persona":</strong> la foto la revisa primero un detector que corre en el hub, sin internet. Si configuraste una IA, la foto también va a esa IA, con un tope diario.</li>
  <li><strong>El hub guarda solo las fotos de los avisos,</strong> en una carpeta que solo él puede leer, y borra las viejas.</li>
  <li><strong>DoSync no graba video y no reemplaza una alarma.</strong> Más en la <a href="../camara-ip-como-sensor-de-movimiento/">guía de cámaras</a>.</li>
</ul>

<h2>Los servidores de DoSync (los dos son opcionales)</h2>
<ul>
  <li><strong>La suscripción de IA de la app</strong> reenvía tu orden y una lista resumida de tus aparatos a la IA, y no guarda órdenes, respuestas ni fotos. Guarda un identificador de tu suscripción de Google Play y los créditos que te quedan. Para frenar abusos, cuenta los pedidos por conexión con una huella de tu dirección de internet (no la dirección), y la borra a las pocas horas.</li>
  <li><strong>El relevo del hub</strong> solo pasa bytes cifrados.</li>
</ul>

<h2>Lo que DoSync no puede proteger</h2>
<ul>
  <li><strong>Un teléfono desbloqueado y sin el bloqueo de la app:</strong> quien lo tenga en la mano maneja la casa.</li>
  <li><strong>Muchos aparatos de la red local hablan sin cifrar,</strong> porque así los hizo su fabricante. Cualquiera conectado a tu WiFi puede hablarles, con o sin DoSync. Protege tu WiFi con una buena contraseña y, si puedes, deja una red aparte para invitados.</li>
  <li><strong>Las nubes de las marcas</strong> (Smart Life, LG, SmartThings y otras): cuando conectas una cuenta, la seguridad de esos aparatos depende también de esa marca.</li>
  <li><strong>La IA en la nube que elijas</strong> recibe lo que le mandas. La rige la política de privacidad de ese proveedor.</li>
</ul>

<h2>Cómo reportar un problema de seguridad</h2>
<p>Escríbeme a <a href="mailto:rgiuliani@dosync.dev?subject=Seguridad">rgiuliani@dosync.dev</a> con el asunto "Seguridad". Contesto en 7 días como máximo. Te pido que no lo publiques hasta que esté arreglado; te cuento cuándo sale el arreglo y, si quieres, te nombro en las notas de la versión.</p>
''',
    },
  },
]
