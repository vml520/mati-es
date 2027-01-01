"""
What Mati shows, in Mexican Spanish.

The same names as `en.py`, and the same `{words}` in braces; the order inside a
line is free. `tests/test_text.py` fails when the two files differ.

⚠️ ALWAYS TÚ, and written the way a person in Mexico would say it rather than
word for word. Nothing here says whether the reader is a man or a woman, so
"te damos la bienvenida" and never "bienvenido".

Commands, file names and the names of buttons stay exactly as they are on the
screen, because the person has to type or find them.
"""

TEXT = {
    # ── the questions about the person ───────────────────────────────────────
    "setup.ask.needed": "  (este dato sí hace falta)",
    "setup.question.name": "¿Cómo quieres que te diga Mati?",
    "setup.question.fullname": "¿Y tu nombre completo? (opcional)",
    "setup.question.work": "¿A qué te dedicas? (en una línea)",
    "setup.question.interests":
        "¿Qué temas te interesan? (dime algunos)",
    "setup.question.use": "¿Para qué vas a usar Mati?",
    "setup.question.bio":
        "¿Quieres contarle a Mati algo más sobre ti? (opcional)",
    "setup.question.style":
        "¿Cómo quieres que te hable? (por ejemplo: directo y sin rodeos)",

    # ── the language model ───────────────────────────────────────────────────
    "setup.model.title": "\n  Mati — modelo de lenguaje\n",
    "setup.model.unreachable":
        "no se pudo conectar con Ollama en {url} ({reason})",
    "setup.model.bad_reply": "llegó una respuesta inesperada de {url}: {error}",
    "setup.model.none":
        "  Mati habla por medio de un modelo local, y {why}.\n"
        "  Instálalo desde https://ollama.com y luego escribe:\n"
        "\n"
        "      ollama pull llama3.2:3b\n"
        "\n"
        "  Por ahora se queda '{model}'. Si Mati sigue sin poder\n"
        "  conectarse cuando empieces a platicar, te lo va a decir.\n",
    "setup.model.intro":
        "  Mati habla por medio de un modelo de lenguaje que corre en\n"
        "  ESTA computadora. Nada de lo que dices se manda a ningún lado.\n"
        "  Estos son los modelos que ya tienes:\n",
    "setup.model.in_use": "  <- en uso",
    "setup.model.size_note":
        "  Los más grandes hablan con más soltura, pero son más lentos y\n"
        "  comparten la memoria con la simulación del campo. Con 8 GB, lo\n"
        "  más grande que corre bien es un modelo 3B.\n",
    "setup.model.which": "¿Cuál quieres? (1-{count}, o Enter para {default})",
    "setup.model.not_listed":
        "  El {number} no está en la lista. Se queda {model}.",
    "setup.model.no_match":
        "  Ningún modelo coincide con '{answer}'. Se queda {model}.",
    "setup.model.checking": "\n  Revisando que {model} responda…",
    "setup.model.failed":
        "  {model} no pasó la prueba: {detail}\n"
        "  Se queda {current}.\n",
    "setup.model.chosen":
        "  Mati va a hablar por medio de {model}. Puedes cambiarlo cuando\n"
        "  quieras con `python3 -m Mati.setup --model`, o por una sola vez:\n"
        "      MATI_MODEL=otro:tag python3 -m Mati.server\n"
        "  También puedes cambiarlo en la ventana: con la terminal activada,\n"
        "  usa la flecha junto al nombre del modelo. Mati se puede conectar\n"
        "  con casi todos los modelos conocidos.\n",

    # ── what the assistant is called ─────────────────────────────────────────
    "setup.name.intro":
        "  Tu asistente se llama {current}. Si quieres, ponle otro nombre;\n"
        "  tú decides. La app y los comandos se siguen llamando 'Mati'.",
    "setup.name.which":
        "¿Qué nombre le ponemos? (con Enter se queda {current})",
    "setup.name.kept": "  Se queda {current}.\n",
    "setup.name.too_long":
        "  Ese nombre es demasiado largo. Se queda {current}.\n",
    "setup.name.chosen": "  Listo. De ahora en adelante se llama {name}.\n",

    # ── locking the memories ─────────────────────────────────────────────────
    "setup.vault.already":
        "  Los recuerdos ya están cifrados. La llave se queda como está.\n"
        "  (`python3 -m Mati.vault --setup --force` la reemplaza, y entonces\n"
        "   ya no se podría leer ninguno de los recuerdos que tienes.)\n",
    "setup.vault.choices_touch_id":
        "  ¿Quieres proteger con llave los recuerdos de Mati?\n"
        "    1  Touch ID, con una frase de recuperación  (recomendado)\n"
        "    2  solo la frase\n"
        "    3  todavía no",
    "setup.vault.choices_no_touch_id":
        "  Esta Mac no tiene Touch ID. ¿Quieres proteger con llave los\n"
        "  recuerdos de Mati?\n"
        "    1  sí: Mati guarda la llave en tu llavero y la abre sin\n"
        "       pedirte nada  (recomendado)\n"
        "    2  solo una frase: la escribes cada vez que Mati arranca\n"
        "    3  todavía no: los recuerdos quedan legibles en este disco",
    "setup.vault.which": "1, 2 o 3",
    "setup.vault.declined":
        "\n"
        "  Los recuerdos se quedan sin cifrar. Cualquier programa o persona\n"
        "  que pueda leer este disco puede leer lo que Mati recuerda.\n"
        "  Puedes cambiarlo después con `python3 -m Mati.vault --setup`.\n",
    "setup.vault.passphrase":
        "  Los recuerdos de Mati ya están cifrados.\n"
        "\n"
        "  FRASE DE RECUPERACIÓN. Anótala antes de continuar:\n"
        "\n"
        "      {phrase}\n",
    "setup.vault.only_key":
        "  Esta frase es la ÚNICA forma de abrir los recuerdos de Mati.\n"
        "  No hay ninguna llave en el llavero, y justo por eso esta opción\n"
        "  protege más. Si pierdes la frase, pierdes los recuerdos para\n"
        "  siempre. Nadie puede recuperarla por ti y no se va a volver a\n"
        "  mostrar.\n"
        "\n"
        "  Mati arranca con llave cada vez. Ábrelo con la frase:\n"
        "      python3 -m Mati.vault --unlock",
    "setup.vault.touch_id_key":
        "  En el día a día, Mati se abre con Touch ID. Esta frase es la\n"
        "  única forma de volver a entrar si se pierde el llavero, por\n"
        "  ejemplo si borras la Mac o cambias de computadora. Nadie puede\n"
        "  recuperarla por ti y no se va a volver a mostrar.",
    "setup.vault.keychain_key":
        "  Al arrancar, Mati abre su propia llave desde tu llavero, así que\n"
        "  no tienes que escribir nada. Eso protege los recuerdos si los\n"
        "  archivos salen de esta Mac: un respaldo, una carpeta copiada,\n"
        "  otra cuenta, un disco perdido. No los protege de los programas\n"
        "  que corren con tu usuario.\n"
        "\n"
        "  Esta frase es la única forma de volver a entrar si se pierde el\n"
        "  llavero, por ejemplo si borras la Mac o cambias de computadora.\n"
        "  Nadie puede recuperarla por ti y no se va a volver a mostrar.",
    "setup.vault.migrated":
        "\n  Recuerdos que ya tenías y que ahora están cifrados: {count}.",

    # ── the passphrase warning ───────────────────────────────────────────────
    "setup.risk.title": "  ⚠️  LO QUE PUEDES PERDER, SIN RODEOS\n",
    "setup.risk.only_key":
        "  Esta frase es la ÚNICA llave de los recuerdos de Mati. No hay\n"
        "  copia en el llavero ni puedes entrar con Touch ID. Si la\n"
        "  pierdes, nadie podrá volver a leer ninguno de los recuerdos de\n"
        "  Mati, ni siquiera tú. No se puede restablecer ni recuperar, y no\n"
        "  se va a volver a mostrar.\n",
    "setup.risk.keychain":
        "  En el día a día, Mati se abre con Touch ID, así que casi nunca\n"
        "  vas a escribir esta frase. Pero es la única forma de volver a\n"
        "  entrar si se pierde el llavero: si borras la Mac, si cambias de\n"
        "  computadora o si restableces Touch ID. Sin ella, nadie podrá\n"
        "  volver a leer los recuerdos, nunca. No se puede restablecer ni\n"
        "  recuperar, y no se va a volver a mostrar.\n",
    "setup.risk.kit":
        "  ⭐ Para que esta no sea tu única copia, al terminar escribe:\n"
        "\n"
        "        python3 -m Mati.vault --recovery-kit <ruta>\n"
        "\n"
        "  Eso guarda la llave en un archivo que tú pones en otro lugar,\n"
        "  como una memoria USB en un cajón o un administrador de\n"
        "  contraseñas. Así, acordarte de la frase deja de ser la única\n"
        "  forma de entrar.\n",
    "setup.risk.confirm": "  Escribe 'Entiendo' para continuar: ",
    "setup.risk.no_input":
        "\n"
        "  ⚠️ No llegó ninguna respuesta, así que no confirmaste el riesgo.\n"
        "  Si esto no era una prueba, anota la frase AHORA MISMO.\n",
    "setup.risk.not_confirmed":
        "\n"
        "  ⚠️ No lo confirmaste, pero vamos a continuar. La frase está\n"
        "  arriba y es la última vez que se muestra.\n",

    # ── the place, for weather ───────────────────────────────────────────────
    "setup.place.intro":
        "  Mati te puede decir cómo está el clima. Para eso tiene que\n"
        "  preguntarle a un servicio del clima por un lugar. Es lo ÚNICO\n"
        "  de Mati que sale a internet en tu nombre.\n"
        "\n"
        "  Ese lugar también define a qué hora empieza la mañana de Mati:\n"
        "  una hora antes de que salga el sol ahí. Eso se calcula en esta\n"
        "  Mac, sin mandar nada.\n"
        "\n"
        "  Basta con la ciudad o el pueblo. Antes de guardarlo se redondea\n"
        "  a más o menos un kilómetro, se guarda fuera del campo para que\n"
        "  se pueda borrar y nunca se manda junto con otra cosa. Si\n"
        "  prefieres no decirlo, presiona Enter.\n",
    "setup.place.where": "¿Más o menos dónde estás? (ciudad o pueblo, opcional)",
    "setup.place.skipped":
        "  Está bien, lo saltamos. Si le preguntas por el clima, Mati te va\n"
        "  a decir que no sabe en vez de adivinar, y su mañana empieza a\n"
        "  las {time:%H:%M}.\n",
    "setup.place.unavailable":
        "  {error}. Por ahora lo saltamos; puedes ponerlo después con\n"
        "  `/weather set`.\n",
    "setup.place.no_match":
        "  No encontré ningún lugar llamado '{name}'. Puedes ponerlo después\n"
        "  con `/weather set <lugar>`.\n",
    "setup.place.several": "\n  Hay más de un lugar que se llama así:\n",
    "setup.place.which": "\n¿Cuál es? (1-{count}, o Enter para el 1)",
    "setup.place.not_listed":
        "  El {number} no está en la lista. Voy a usar {place}.",
    "setup.place.not_number": "  Eso no es un número. Voy a usar {place}.",
    "setup.place.saved":
        "\n"
        "  El clima será el de {place}.\n"
        "  Quedó guardado como {latitude}, {longitude}, con más o menos un\n"
        "  kilómetro de margen y en unidades {units}. Puedes borrarlo cuando\n"
        "  quieras con `/weather forget`.\n"
        "  La mañana empieza una hora antes de que salga el sol ahí: hoy, a\n"
        "  las {time:%H:%M}.\n",
    "setup.place.units.metric": "métricas",
    "setup.place.units.imperial": "imperiales",
    "setup.place.failed": "  Saltamos la pregunta del clima ({error}).\n",

    # ── the offline encyclopedia ─────────────────────────────────────────────
    "setup.encyclopedia.ready":
        "  Enciclopedia sin conexión: lista. Archivos: {count}; tamaño: "
        "{size:.0f} MB.\n"
        "  Mati puede buscar ahí sin conectarse a internet.\n",
    "setup.encyclopedia.missing":
        "  Enciclopedia sin conexión: no está instalada, y es opcional.\n"
        "  Mati puede buscar en Wikipedia sin internet si instalas\n"
        "  `kiwix-serve` y pones un archivo .zim en {folder}.\n"
        "  Las versiones por tema son pequeñas (la de matemáticas pesa menos\n"
        "  de 60 MB) y, con el archivo ahí, nada sale a internet. En la\n"
        "  ventana, Comandos → Enciclopedia te dice qué falta.\n",
    "setup.encyclopedia.failed":
        "  Saltamos la revisión de la enciclopedia ({error}).\n",

    # ── learning the answers ─────────────────────────────────────────────────
    "setup.learn.start":
        "  Datos por aprender: {count}. Cada uno se graba de verdad en el\n"
        "  campo, así que toma como medio minuto.\n",
    "setup.learn.fact": "  aprendiendo: {fact}",
    "setup.learn.topics":
        "\n  En sus ratos libres, Mati va a investigar por su cuenta:",
    "setup.dream.start": "  Mati lo va a consultar con la almohada. "
                         "Ciclos de sueño: {cycles}.",
    "setup.dream.result":
        "\n"
        "  Mati lo consultó con la almohada. Ciclos de sueño: {cycles}.\n"
        "  Estabilidad en lo que le contaste: "
        "{seed_before:.4f} -> {seed_after:.4f}\n"
        "  Estabilidad en un tema aparte:     "
        "{control_before:.4f} -> {control_after:.4f}\n"
        "  (Es una sola observación, no una prueba. El sueño cambia la forma\n"
        "   del campo; no le enseña a Mati nada sobre tus temas.)",

    # ── the run as a whole ───────────────────────────────────────────────────
    "setup.start": "\n  Mati — primera vez\n",
    "setup.blocked":
        "  Arregla lo de arriba y vuelve a correr la configuración.\n",
    "setup.known": "  Mati ya sabe esto de ti (datos: {count}):",
    "setup.add_more": "¿Quieres agregar algo más? (s/N)",
    "setup.questions_intro":
        "  Unas preguntas, para que Mati sepa con quién habla.\n"
        "  Solo hace falta la primera. Para saltarte cualquier otra,\n"
        "  presiona Enter.\n",
    "setup.nothing_added":
        "  No se agregó nada. Mati te irá conociendo sobre la marcha.",
    "setup.done":
        "\n"
        "  Listo. Datos aprendidos: {count}.\n"
        "  Para ver qué sabe Mati de ti, cuando quieras:\n"
        "      python3 -m Mati.setup --show",

    # ── `--show` ─────────────────────────────────────────────────────────────
    "setup.show.vault_on": "  cifrado    : activado",
    "setup.show.vault_off": "  cifrado    : SIN activar",
    "setup.show.biometrics_on": "  biometría  : disponible",
    "setup.show.biometrics_off": "  biometría  : no",
    "setup.show.profile_empty":
        "  perfil     : vacío, Mati todavía no sabe quién eres",
    "setup.show.profile": "  perfil     : {count} (datos guardados)",

    # ── the Touch ID window, where macOS writes "Mati está intentando" first ─
    "setup.touch_id.show": "mostrar lo que Mati sabe de ti",
    "setup.touch_id.setup": "configurar Mati",

    # ── `--help` ─────────────────────────────────────────────────────────────
    "setup.help.description": "Configura Mati por primera vez",
    "setup.help.profile_only":
        "agrega datos sobre ti sin tocar el cifrado",
    "setup.help.vault_only": "cifra los recuerdos y se salta las preguntas",
    "setup.help.model": "elige con qué modelo local habla Mati",
    "setup.help.force":
        "corre aunque Mati esté usando el campo (no es seguro)",

    # ══ app/index.html, the window ══════════════════════════════════════════════

    # ⚠️ THE PAGE FILLS THESE IN ITSELF, so a brace holds a bare {word} and no

    # # format. `{name}` is what the assistant is called.

    # the front
    "app.model_group": "Modelo y terminal",
    "app.open_terminal": "Abrir la terminal",
    "app.model_unnamed": "modelo",
    "app.change_model": "Cambiar el modelo",
    "app.library": "Biblioteca",
    "app.commands": "Comandos",
    "app.settings": "Configuración",
    "app.patience": "Sigo pensando… dame un momento.",
    "app.axolotl": "ajolote",
    "app.play": "Reproducir",
    "app.pause": "Pausar",
    "app.stop": "Detener",
    "app.dismiss": "Cerrar",
    "app.stations_found": "Estaciones encontradas",
    "app.stations": "Estaciones",
    "app.stations_close": "Cerrar estaciones",
    "app.unlock.form": "Abrir los recuerdos",
    "app.unlock.locked": "Los recuerdos están bajo llave.",
    "app.unlock.phrase": "Frase de recuperación",
    "app.unlock.go": "Abrir",
    "app.unlock.touch_id": "Usar Touch ID",
    "app.entry.hint":
        "escribe, o mantén presionada la BARRA ESPACIADORA para hablar",
    "app.entry.label": "Mensaje",
    "app.send": "Enviar",

    # the terminal
    "app.terminal": "Terminal",
    "app.back": "Regresar",
    "app.back_label": "Regresar a Mati",
    "app.field": "Campo",
    "app.field.dream": "Soñar ahora",
    "app.field.dream_cost": "Soñar: unos minutos de trabajo en silencio.",
    "app.field.study": "Estudiar ahora",
    "app.field.study_cost": "Estudiar: como 30 segundos por pasaje.",
    "app.field.reindex": "Reindexar",
    "app.field.reindex_cost":
        "Reindexar vuelve a ubicar los recuerdos en uso. Tarda varios "
        "minutos y ocupa el campo todo ese tiempo.",
    "app.field.pack": "Guardar",
    "app.field.pack_cost":
        "Guardar escribe todo en el disco. Puedes hacerlo cuando "
        "quieras, sin riesgo.",
    "app.record": "El registro: qué se dijo y con qué se armó cada respuesta",

    # the library
    "app.library.close": "Cerrar la biblioteca",
    "app.done": "Listo",
    "app.library.read": "Lo que Mati ha leído",
    "app.library.give": "Dale a Mati algo para leer",
    "app.library.add": "Agregar",
    "app.library.paste": "…o pega el texto aquí",
    "app.library.hint":
        "Texto simple. Antes de empezar te dice cuánto va a tardar en "
        "estudiarlo.",

    # the film
    "app.film": "Película",
    "app.close": "Cerrar",

    # the commands sheet
    "app.commands.hint":
        "Son cosas para hacer ahora, no preferencias. Cada una te dice "
        "qué implica antes de que la elijas.",
    "app.sleep": "Dormir",
    "app.sleep.hint":
        "Conserva el campo, repasa lo del día y sueña. Si le hablas, te"
        " contesta.",
    "app.wake": "Despertar",
    "app.wake.hint":
        "Termina el sueño. Si la terminal tenía el campo, lo recupera; "
        "tarda como dos minutos.",
    "app.restart.label": "Reiniciar Mati",
    "app.restart.hint":
        "Primero guarda y luego arranca de nuevo. Tarda como dos "
        "minutos en volver a contestar.",
    "app.restart": "Reiniciar",
    "app.media": "Tus archivos",
    "app.media.hint": "Una película, canción o grabación de tus carpetas.",
    "app.media.open": "Abrir…",
    "app.encyclopedia": "Enciclopedia",
    "app.checking": "Revisando…",
    "app.check": "Revisar",
    "app.cancel": "Cancelar",
    "app.media.reading": "Leyendo tus carpetas…",
    "app.media.find_label": "Buscar en tus archivos",
    "app.media.find": "Buscar",

    # the settings sheet
    "app.settings.hint":
        "La terminal guarda la conversación y muestra de dónde salió "
        "cada respuesta. Está apagada hasta que tú la actives.",
    "app.settings.terminal": "Mostrar la terminal",
    "app.settings.notify": "Avisarme cuando Mati conteste",
    "app.settings.notify_hint":
        "Solo cuando estés viendo otra cosa. Una respuesta tarda un par"
        " de minutos, así que la última línea se queda en pantalla "
        "hasta que regreses, aunque esto esté apagado.",
    "app.settings.length": "Qué tanto dice Mati",
    "app.settings.length_brief": "Breve, unos 22 s",
    "app.settings.length_normal": "Normal, unos 32 s",
    "app.settings.length_thorough": "A detalle, más lento",
    "app.settings.length_hint":
        "Las respuestas cortas llegan antes: unos 20 segundos en vez de"
        " un minuto. Lo que más tarda es el largo de la respuesta.",
    "app.settings.speak": "Leer las respuestas en voz alta",
    "app.settings.pace": "Velocidad de la voz",
    "app.settings.pace_unhurried": "Sin prisa",
    "app.settings.pace_normal": "Normal",
    "app.settings.pace_brisk": "Ágil",
    "app.settings.pace_quick": "Rápida",
    "app.voice": "Voz",
    "app.voice.hint":
        "Se genera en esta Mac; nada de lo que oyes sale de ella.",
    "app.voice.add": "Agregar una voz",
    "app.voice.add_hint":
        "Un archivo de voz .safetensors que esté en esta Mac.",
    "app.choose": "Elegir…",
    "app.voice.remove_hint":
        "Solo la copia que se guarda aquí; tu archivo se queda donde está.",
    "app.remove": "Quitar",
    "app.settings.name": "Nombre",
    "app.settings.country": "País",
    "app.settings.country_hint":
        "Define la línea de crisis, las unidades y qué servicios están activos.",
    "app.country.MX": "México",
    "app.country.US": "Estados Unidos",
    "app.settings.avatar": "Avatar",
    "app.settings.avatar_on": "Animado",
    "app.settings.avatar_still": "Imagen fija",
    "app.settings.avatar_off": "Apagado",
    "app.settings.color": "Color",
    "app.settings.color_purple": "Morado",
    "app.settings.color_black": "Negro",
    "app.settings.color_pink": "Rosa",
    "app.settings.color_red": "Rojo",
    "app.settings.color_jade": "Jade",
    "app.settings.color_gold": "Dorado",
    "app.settings.color_blue": "Azul",
    "app.folders": "Carpetas de archivos",
    "app.folders.hint":
        "Carpetas con tus propias películas, música y grabaciones. "
        "{name} las lee cuando se lo pides y no copia nada.",
    "app.folders.add": "Agregar una carpeta",

    # connecting another model
    "app.connect.title": "Conectar otro modelo",
    "app.connect.hint":
        "{name} se puede conectar con casi todos los modelos conocidos."
        " Si hace falta una clave, se guarda cifrada en esta Mac.",
    "app.connect.kind": "Tipo",
    "app.connect.openai": "Compatible con OpenAI",
    "app.connect.address": "Dirección",
    "app.connect.address_hint": "la dirección que te da el modelo",
    "app.connect.model": "Modelo",
    "app.connect.model_hint": "el nombre del modelo en ese servicio",
    "app.connect.label": "Ponle nombre",
    "app.connect.label_hint": "opcional",
    "app.connect.key": "Clave de API",
    "app.connect.key_hint": "no hace falta si el servidor está en esta Mac",
    "app.connect.warn_title": "Antes de conectarte a un modelo en internet",
    "app.connect.warn":
        "Cada vez que hablas, ese modelo recibe todo lo que recibe "
        "{name}: tus recuerdos, tu perfil y la conversación de hoy. "
        "{name} también lo usa por su cuenta cuando no estás, para "
        "estudiar, para sus propias preguntas y para la reflexión de la"
        " noche, y el servicio te puede cobrar cada una de esas veces. "
        "Lo que recibe queda bajo los términos de ese servicio, no los "
        "de {name}.",
    "app.connect.understood": "Entiendo",
    "app.connect.go": "Conectar",

    # talking
    "app.tap": "toca para cerrar",
    "app.unreachable":
        "No logro conectarme con Mati. ¿Está corriendo el servidor?",
    "app.error_status": "Mati contestó con un error ({status}).",
    "app.error": "Algo salió mal: {error}",
    "app.stopped_early": "La respuesta se cortó antes de terminar.",
    "app.taken": "Mati ya está abierto en otra ventana.",
    "app.waking": "Despertando.",
    "app.here": "Aquí estoy.",
    "app.mac_only": "Solo en una Mac.",

    # what happened in a turn, in the terminal
    "app.fired.weather_shown": "consultó el clima",
    "app.fired.money_shown": "consultó los presupuestos",
    "app.fired.directions_shown": "explicó cómo llegar a un lugar",
    "app.fired.films_offered": "ofreció películas de licencia abierta",
    "app.fired.events_off": "no pudo buscar eventos",
    "app.fired.library_shown": "revisó el librero",
    "app.fired.report_shown": "dio el reporte de la mañana",
    "app.fired.world_shown": "leyó las noticias",
    "app.fired.about_self": "habló de sí mismo",
    "app.fired.correcting": "aceptó una corrección",
    "app.fired.challenging": "cuestionó algo",
    "app.fired.interrupted": "fue interrumpido",
    "app.fired.delivered": "sacó un tema que tenía pendiente",
    "app.fired.will_research": "lo va a investigar",
    "app.fired.reminder_at": "puso un recordatorio",
    "app.record.empty": "Todavía no hay nada en esta sesión.",
    "app.record.shaped": "qué influyó en esto",
    "app.record.held": "guardado",
    "app.record.surfaced_one": "{count} recuerdo salió a flote",
    "app.record.surfaced_many": "{count} recuerdos salieron a flote",
    "app.record.by_name": "recordados por nombre: {count}",
    "app.record.settled": "se estabilizó en {value}",
    "app.record.counted":
        "los contó el servidor; para nombrar cada recuerdo hace falta "
        "una función que todavía no existe",

    # notifications
    "app.notify.none":
        "Este navegador no tiene notificaciones. De todos modos, la "
        "respuesta se queda en pantalla hasta que regreses.",
    "app.notify.blocked":
        "Tu navegador está bloqueando las notificaciones de esta "
        "página. Permítelas en la configuración del sitio y vuelve a "
        "activar esto. De cualquier forma, la respuesta se queda en "
        "pantalla.",
    "app.notify.when": "Solo cuando estés viendo otra cosa.",
    "app.notify.answered": "Mati contestó.",

    # the voices
    "app.voice.too_large":
        "Ese archivo es mucho más grande que un archivo de voz.",
    "app.voice.trying": "Probando {file}…",
    "app.voice.not_added": "No se pudo agregar ese archivo.",
    "app.voice.not_read": "No se pudo leer ese archivo.",
    "app.voice.remove_named": "Quitar {voice}",
    "app.voice.natural": "Naturales",
    "app.voice.add_item": "Agregar una voz…",
    "app.voice.mac": "Esta Mac",

    # commands, while they run
    "app.sleep.doing": "Durmiéndose…",
    "app.wake.doing": "Despertando…",
    "app.restart.doing": "Reiniciando…",
    "app.restart.gone":
        "Reiniciando. Va a volver a contestar en unos dos minutos.",
    "app.command.done": "Listo.",
    "app.command.failed": "No funcionó.",
    "app.command.no_answer": "Mati no contesta.",
    "app.command.run": "{cost}\n\n¿Lo hago?",
    "app.not_reached": "Eso no le llegó a Mati.",
    "app.server_not_reached": "Eso no llegó al servidor.",
    "app.server_silent": "El servidor no contestó.",

    # the library, as it changes
    "app.library.empty": "Todavía no ha leído nada.",
    "app.library.reference": "enciclopedia, {size} MB",
    "app.library.work": "{count} pasajes",
    "app.library.work_archived": "{count} pasajes · en archivo",
    "app.library.reshelf": "Regresar al librero",
    "app.library.deshelve": "Eliminar",
    "app.library.archive": "Archivar",
    "app.library.silent": "La biblioteca no contestó.",
    "app.library.left": "Se quedó como estaba.",
    "app.library.deleted": "Pasajes eliminados: {count}.",
    "app.library.restored": "Pasajes de regreso en el librero: {count}.",
    "app.library.archived": "Pasajes archivados: {count}.",
    "app.library.pasted": "texto pegado",
    "app.library.nothing": "Todavía no hay nada que leer.",
    "app.library.queueing": "Poniéndolo en la fila…",
    "app.library.queued":
        "Pasajes en la fila: {count}. Son unos {minutes} minutos de lectura.",

    # the model menu
    "app.model.remote":
        "Abrir la terminal. Está contestando un modelo en internet",
    "app.model.local": "Abrir la terminal. El modelo está en esta Mac",
    "app.model.standing_in": "{line}. Está de suplente, porque: {reason}",
    "app.model.silent": "El servidor no contesta.",
    "app.model.on_mac": "En esta Mac",
    "app.model.tight": "{size} GB, muy justo aquí",
    "app.model.delete": "eliminar",
    "app.model.delete_title": "Lo manda al Basurero",
    "app.model.delete_label": "Eliminar {model}",
    "app.model.none": "Todavía no hay modelos en Ollama.",
    "app.model.others": "Otros modelos",
    "app.model.internet": "internet",
    "app.model.network": "esta red",
    "app.model.no_key": "internet, sin clave",
    "app.model.remove_label": "Quitar {model}",
    "app.model.connect_another": "Conectar otro modelo…",
    "app.model.licence":
        "{model}: {licence}\n\n"
        "{text}\n\n"
        "La licencia completa: {link}\n\n"
        "¿Aceptas sus términos?",
    "app.model.remote_warning":
        "Cada vez que hablas, un modelo en internet recibe todo lo que "
        "recibe {name}: tus recuerdos, tu perfil y la conversación de "
        "hoy. {name} también lo usa por su cuenta cuando no estás, para"
        " estudiar, para sus propias preguntas y para la reflexión de "
        "la noche, y el servicio te puede cobrar cada una de esas "
        "veces. Lo que recibe queda bajo los términos de ese servicio, "
        "no los de {name}.\n\n"
        "¿Conectar?",
    "app.model.switching": "Cambiando…",
    "app.model.unusable": "No se pudo usar ese modelo.",
    "app.model.delete_ask":
        "¿Eliminar {model}?\n\n"
        "Se va al Basurero. {name} no podrá volver a usarlo, a menos "
        "que lo saques del Basurero o lo descargues otra vez.",
    "app.model.delete_ask_size":
        "¿Eliminar {model}?\n\n"
        "Se va al Basurero ({size} GB, que se liberan cuando lo "
        "vacías). {name} no podrá volver a usarlo, a menos que lo "
        "saques del Basurero o lo descargues otra vez.",
    "app.model.not_moved": "No se pudo mover ese modelo.",
    "app.model.forget_ask": "¿Quitar {model} y su clave?",
    "app.connect.model_claude": "por ejemplo: claude-haiku-5-5",
    "app.connect.key_claude": "tu clave de API de Anthropic",
    "app.connect.tick":
        "Primero lee la advertencia de arriba y marca “Entiendo”.",
    "app.connect.checking": "Revisando la conexión…",
    "app.connect.failed": "No se pudo conectar.",
    "app.connect.connected":
        "Conectado. Empieza a contestar en la siguiente respuesta.",
    "app.connect.added": "Se agregó, pero todavía no se puede usar: {reason}",

    # the encyclopedia
    "app.encyclopedia.ready": "Lista: {files}",
    "app.encyclopedia.found": "Está, pero todavía no se abre: {files}",
    "app.encyclopedia.no_program":
        "Hace falta instalar kiwix-serve. Es opcional; una vez lista, "
        "nada sale a internet.",
    "app.encyclopedia.no_files":
        "No hay archivos .zim en {folder}. Las versiones por tema son "
        "pequeñas: la de matemáticas pesa 56 MB.",
    "app.encyclopedia.folder": "la carpeta",
    "app.encyclopedia.failed": "No se pudo revisar.",

    # the person's own files
    "app.folders.sound_one": "{count} archivo de audio",
    "app.folders.sound_many": "{count} archivos de audio",
    "app.folders.video_one": "{count} video",
    "app.folders.video_many": "{count} videos",
    "app.folders.other": "{count} que no se pueden reproducir aquí",
    "app.folders.nothing": "Aquí no hay nada que se pueda reproducir",
    "app.folders.provided": "{line} · incluida para empezar",
    "app.samples": "Muestras",
    "app.samples.fetching": "Descargando… son unos {size} MB.",
    "app.samples.failed": "No se pudieron descargar ({error}).",
    "app.samples.offer":
        "Una caricatura de Popeye y la Sinfonía n.º 40 de Mozart, para "
        "empezar. Son unos {size} MB.",
    "app.try_again": "Intentar otra vez",
    "app.samples.get": "Descargar",
    "app.folders.own": "Usar tu propia carpeta",
    "app.folders.capped": "Solo se leen los primeros 20,000 archivos.",
    "app.folders.choose": "Elige una carpeta en la ventana que se abre.",
    "app.media.failed": "No se pudieron leer tus carpetas.",
    "app.media.no_play": "{place} · no se puede reproducir aquí",
    "app.media.found": "Encontrados: {count}.",
    "app.media.choose": "Elige uno para reproducirlo.",
    "app.media.no_match": "Nada coincide.",
    "app.media.empty":
        "Todavía no hay nada. Agrega una carpeta en Configuración → "
        "Carpetas de archivos.",

    # what is playing
    "app.playing.music": "Música",
    "app.playing.podcast": "Podcast",
    "app.playing.radio": "Radio",
    "app.playing.tuning": "Sintonizando",
    "app.playing.paused": "En pausa",
    "app.playing.not_started": "No arrancó: {reason}",
    "app.presets": "Favoritas",
    "app.station_unnamed": "(sin nombre)",
    "app.film.muted": "sin sonido, para que siga la radio",

    # the microphone
    "app.entry.type_only": "Escribe algo",
    "app.mic.opening": "Abriendo el micrófono…",
    "app.mic.denied":
        "Esta página no tiene permiso para usar el micrófono. Safari › "
        "Configuración de este sitio web › Micrófono.",
    "app.mic.none": "No hay ningún micrófono para escucharte.",
    "app.mic.ready":
        "El micrófono está listo. Mantén presionada la barra "
        "espaciadora mientras hablas.",
    "app.mic.no_record": "Este navegador no puede grabar aquí.",
    "app.mic.listening":
        "Te escucho… suelta la barra espaciadora cuando termines",
    "app.mic.writing": "Escribiendo lo que dijiste…",
    "app.mic.no_recognizer":
        "No logré conectarme con el reconocimiento de voz.",
    "app.mic.nothing":
        "No alcancé a oír nada. Mantén presionada la barra espaciadora "
        "y habla.",
    "app.mic.recognition_denied":
        "Dictado de Mati no tiene permiso para usar el reconocimiento de voz."
        " Configuración del Sistema › Privacidad y seguridad › "
        "Reconocimiento de voz.",
    "app.mic.not_written": "No se pudo escribir lo que dijiste.",

    # opening the memories
    "app.unlock.open": "Recuerdos abiertos.",
    "app.unlock.type_phrase":
        "Los recuerdos están bajo llave. Escribe la frase de "
        "recuperación para abrirlos.",
    "app.unlock.too_many":
        "Demasiados intentos. Espera un minuto y vuelve a intentar.",
    "app.unlock.wrong": "Esa frase no los abrió.",
    "app.unlock.still":
        "Siguen bajo llave. Intenta otra vez o escribe la frase de "
        "recuperación.",

    # ══ the vault, the machine and the models ═══════════════════════════════════

    # the vault, `python3 -m Mati.vault`
    "vault.none":
        "no hay nada cifrado todavía. Escribe: python3 -m Mati.vault --setup",
    "vault.passphrase_only":
        "estos recuerdos solo se abren con la frase: no hay llave en el"
        " llavero, y es a propósito. Ábrelos con:\n"
        "         python3 -m Mati.vault --unlock",
    "vault.touch_id_failed":
        "Touch ID no se aceptó o no está disponible. Ábrelos con la "
        "frase de recuperación.",
    "vault.keychain_lost":
        "el llavero ya no tiene la llave de Mati. Usa la frase de "
        "recuperación: python3 -m Mati.vault --unlock",
    "vault.wrong_key": "esa llave no abre estos recuerdos",
    "vault.unlocked": "  [vault] abierto",
    "vault.not_adopted":
        "  [vault] el llavero de esta Mac no tiene la llave. Mati no "
        "puede abrir los recuerdos aquí por su cuenta hasta que "
        "escribas:\n"
        "         python3 -m Mati.vault --adopt",
    "vault.kit_beside":
        "no voy a escribir la llave en {guard}, porque ahí mismo están "
        "los recuerdos que abre. Elige una ruta en un disco que puedas "
        "desconectar o en un administrador de contraseñas.",
    "vault.kit_warning":
        "Este archivo ES la llave de los recuerdos de Mati. Quien lo "
        "tenga puede leerlos todos. No lo guardes en la computadora "
        "donde corre Mati. Para usarlo: python3 -m Mati.vault "
        "--restore-kit <este archivo>",
    "vault.not_a_kit": "{src} no es un kit de recuperación de Mati",
    "vault.kit_nothing":
        "aquí no hay recuerdos cifrados que este kit pueda abrir",
    "vault.kit_other":
        "este kit no abre ESTOS recuerdos; seguramente es de otra "
        "instalación. No se cambió nada.",
    "vault.adopt_locked":
        "primero abre los recuerdos; todavía no hay llave que guardar",
    "vault.adopt_failed":
        "la llave se escribió en el llavero, pero no abre los "
        "recuerdos. No cambió nada. Revisa `security "
        "find-generic-password -s {keychain_service} -a "
        "{keychain_account}`",
    "vault.locked": "Los recuerdos de Mati están bajo llave",
    "vault.exists":
        "los recuerdos ya están cifrados. --force reemplaza la llave, y"
        " entonces ya no se podría leer ninguno de los que tienes",
    "vault.sealed_table":
        "  [vault] cifrados en {table}.{col}: {done} de {count}",
    "vault.sealed_notes":
        "  [vault] recuerdos cifrados: {done} de {count} ({count2} ya "
        "lo estaban)",
    "vault.help.about": "Los recuerdos cifrados de Mati",
    "vault.help.force":
        "con --setup: reemplaza la llave y se pierden todos los recuerdos",
    "vault.help.unlock":
        "abre los recuerdos, también en el Mati que está corriendo",
    "vault.help.export":
        "escribe los recuerdos sin cifrar en un archivo que tú elijas",
    "vault.help.kit":
        "escribe la llave en un archivo que guardas EN OTRO LADO; es lo"
        " único que te salva si pierdes el llavero y la frase",
    "vault.help.restore":
        "abre estos recuerdos con un kit de recuperación y regresa la "
        "llave al llavero",
    "vault.help.adopt":
        "si trajiste a Mati de otra computadora: guarda la llave en el "
        "llavero de ESTA Mac, para que Touch ID vuelva a funcionar",
    "vault.kit.none": "  aquí no hay recuerdos cifrados para hacerles un kit",
    "vault.touch_id.kit": "crear un kit de recuperación",
    "vault.kit.locked":
        "  hay que abrir los recuerdos para copiar su llave: {e}",
    "vault.kit.written":
        "\n"
        "  escrito: {dest}  (modo 0600)\n\n"
        "  ⚠️ ESTE ARCHIVO ES LA LLAVE. Quien lo tenga puede leer todos"
        " los\n"
        "  recuerdos, sin frase y sin Touch ID. Solo sirve si vive "
        "donde esta\n"
        "  computadora no está: un disco que puedas desconectar, un\n"
        "  administrador de contraseñas, un papel en un cajón.\n\n"
        "  Sácalo de esta computadora ahora mismo y borra la copia de "
        "aquí.\n\n"
        "  Para usarlo después:  python3 -m Mati.vault --restore-kit "
        "<ruta>",
    "vault.kit.opened": "  el kit abrió los recuerdos",
    "vault.kit.not_saved":
        "  se abrieron, pero no se pudo actualizar el llavero: {e}\n"
        "  los recuerdos se pueden leer en este proceso; Touch ID sigue"
        " sin funcionar",
    "vault.kit.adopted": "  listo: Touch ID vuelve a funcionar en esta Mac",
    "vault.adopt.already": "  el llavero de esta Mac ya tiene la llave",
    "vault.adopt.intro":
        "  Mati llegó aquí desde otra computadora, así que Touch ID "
        "todavía no\n"
        "  tiene con qué abrir. Escribe la frase de recuperación para "
        "guardar la\n"
        "  llave en esta Mac.\n",
    "vault.adopt.wrong": "\n  esa frase no abrió los recuerdos: {e}",
    "vault.adopt.not_saved":
        "\n  se abrieron, pero no se pudo actualizar el llavero: {e}",
    "vault.adopt.done":
        "  listo: de ahora en adelante Touch ID funciona en esta Mac",
    "vault.status.opens": "  se abre con   : ",
    "vault.status.touch_id": "el llavero, después de tu huella",
    "vault.status.keychain":
        "el llavero, sin pedirte nada, cuando Mati arranca",
    "vault.status.passphrase":
        "la frase, que escribes cada vez que Mati arranca",
    "vault.status.key_none":
        "  llave         : ninguna en el llavero, a propósito",
    "vault.status.carried":
        "  <- ¿lo trajiste de otra computadora? usa --adopt",
    "vault.status.memories": "  recuerdos     : {enc}/{count} cifrados",
    "vault.status.tightened": "  permisos      : {name} {was} -> 0o600",
    "vault.setup.done":
        "  Los recuerdos de Mati ya están cifrados.\n\n"
        "  FRASE DE RECUPERACIÓN. Anótala ahora mismo:\n\n"
        "      {phrase}\n",
    "vault.unlock.none": "  aquí no hay recuerdos cifrados que abrir",
    "vault.unlock.phrase": "frase de recuperación",
    "vault.unlock.phrase_or_return":
        "frase de recuperación (o solo Enter, para que Mati use su "
        "propia llave)",
    "vault.unlock.wrong": "  esa frase no abrió los recuerdos: {e}",
    "vault.unlock.only_phrase": "  estos recuerdos solo se abren con su frase",
    "vault.unlock.other":
        "  hay un Mati corriendo en el puerto {server_port}, pero es "
        "otra instalación. No se le mandó nada",
    "vault.touch_id.export": "exportar los recuerdos de Mati sin cifrar",
    "vault.exported":
        "  recuerdos escritos en {export}: {count}, SIN CIFRAR (modo 0600)",
    "vault.touch_id.unlock": "abrir los recuerdos de Mati",
    "vault.status.on": "  cifrado       : activado",
    "vault.status.off": "  cifrado       : sin activar",
    "vault.status.biometrics_on": "  biometría     : disponible",
    "vault.status.biometrics_off": "  biometría     : no",
    "vault.status.key_present": "  llave         : en el llavero",
    "vault.status.key_absent": "  llave         : no está en el llavero",
    "vault.setup.warning_touch_id":
        "  En el día a día, Mati se abre con Touch ID. Esta frase es la\n"
        "  ÚNICA forma de volver a entrar si se pierde el llavero, por "
        "ejemplo\n"
        "  si borras la Mac o cambias de computadora. No se guarda en "
        "ningún\n"
        "  lugar donde puedas volver a leerla, y nadie puede "
        "recuperarla.",
    "vault.setup.warning_keychain":
        "  Al arrancar, Mati abre su propia llave desde tu llavero. "
        "Esta frase\n"
        "  es la ÚNICA forma de volver a entrar si se pierde el "
        "llavero, por\n"
        "  ejemplo si borras la Mac o cambias de computadora. No se "
        "guarda en\n"
        "  ningún lugar donde puedas volver a leerla, y nadie puede "
        "recuperarla.",
    "vault.unlock.not_running":
        "  no hay ningún Mati corriendo en el puerto {port}. Arráncalo "
        "y vuelve a correr esto",
    "vault.unlock.right_not_running":
        "  la frase es correcta, pero no hay ningún Mati corriendo en "
        "el puerto {port}. Arráncalo y vuelve a correr esto",
    "vault.unlock.already": "  Mati ya tenía abiertos los recuerdos",
    "vault.unlock.done": "  Listo: Mati ya puede leer sus recuerdos",
    "vault.unlock.failed": "  Los recuerdos de Mati siguen bajo llave: {error}",
    "vault.unlock.no_reason": "no se dio ninguna razón",
    "vault.adopt.ask": "  frase: ",

    # whether this Mac can run Mati
    "machine.not_mac": "Mati solo corre en macOS. Esto es {system}.",
    "machine.no_ollama":
        "No se pudo conectar con Ollama. Instálalo desde "
        "https://ollama.com y luego escribe: ollama pull llama3.2:3b",
    "machine.no_model":
        "Ollama está corriendo, pero no tiene ningún modelo. Prueba "
        "con: ollama pull llama3.2:3b",
    "machine.no_space":
        "Hacen falta {disk_needed_gb} GB de espacio libre y hay {disk_gb} GB.",
    "machine.little_memory":
        "{ram} GB de memoria es menos del mínimo de {ram_floor_gb:.0f} "
        "GB. Aquí lo realista es un modelo 1B, y aun así las respuestas"
        " van a ser lentas.",
    "machine.intel":
        "En una Mac con Intel, un modelo 3B tarda entre 55 y 102 "
        "segundos en terminar una respuesta. Aquí eso es normal, no es "
        "una falla.",
    "machine.title": "\n  Esta computadora\n",
    "machine.ok": "\n  Mati sí corre aquí.\n",
    "machine.chip": "  {chip}, {ram} de memoria, {disk} GB libres",
    "machine.chip_only": "  {chip}, {ram} de memoria, ?",
    "machine.ollama_on": "  Ollama: conectado",
    "machine.ollama_off": "  Ollama: SIN conexión",
    "machine.models": "; modelos ({count}): {names}",
    "machine.avatar": "  avatar de inicio: {avatar}",
    "machine.avatar.on": "animado",
    "machine.avatar.still": "imagen fija",
    "machine.avatar.off": "apagado",

    # when something else is using the field
    "busy.other":
        "{holder} (pid {pid}) está usando el campo, así que {tool} no "
        "puede abrirlo.\n"
        "  Si dos procesos escribieran en θ₀, uno borraría lo del otro.\n"
        "  Ciérralo, o vuelve a correr esto con --force si sabes que ya"
        " no está.",
    "busy.mati":
        "Mati está despierto y usando el campo, así que {tool} no puede"
        " abrirlo.\n"
        "  Si dos procesos escribieran en θ₀, uno borraría lo del otro.\n"
        "  Pide que lo suelte:  curl -X POST "
        "localhost:{server_port}/release\n"
        "    (con la terminal activada en la app)\n"
        "  O detén a Mati, o vuelve a correr esto con --force si sabes "
        "que no está haciendo nada.",
    "busy.something": "algo",
    "busy.refused": "[no se puede] {error}",

    # reaching the model
    "llm.ollama_down":
        "No logro conectarme con Ollama en {url} ({reason}).\n"
        "  Arráncalo:        ollama serve\n"
        "  Baja el modelo:   ollama pull {model}",
    "llm.ollama_silent": "No logro conectarme con Ollama en {url}: {reason}",
    "llm.ollama_unreachable":
        "no se pudo conectar con Ollama en {url} ({reason})",
    "llm.not_web": "'{url}' no es una dirección http ni https",
    "llm.not_encrypted":
        "esa dirección es http simple en internet, y la clave viajaría "
        "sin cifrar. Usa https",
    "llm.key_refused": "rechazó la clave",
    "llm.key_not_allowed": "la clave no tiene permiso para usar este modelo",
    "llm.not_found": "ese modelo o esa dirección no existe",
    "llm.limited":
        "el servicio está limitando el uso o la cuenta ya no tiene crédito",
    "llm.service_down": "No logro conectarme con {label} en {url} ({reason})",
    "llm.service_unreachable":
        "no se pudo conectar con {label} en {url} ({reason})",
    "llm.claude_no_key": "la conexión con Claude todavía no tiene clave",
    "llm.claude_down": "No logro conectarme con {label} ({reason})",
    "llm.declined": "el modelo no quiso contestar",
    "llm.claude_unreachable": "no se pudo conectar con {label} ({reason})",
    "llm.via_remote": "{model} por medio de {label} (en internet)",
    "llm.not_pulled":
        "falta bajar el modelo '{model}'. Tienes: {names}. Escribe: "
        "ollama pull {model}",
    "llm.no_models": "ninguno",
    "llm.ready": "{model} está listo",
    "llm.via_network": "{model} por medio de {label} (en esta red)",

    # moving a model to the Trash
    "trash.refused": "el Basurero no lo aceptó",
    "trash.not_a_name": "Eso no es el nombre de un modelo.",
    "trash.not_here": "{name} no está en el Ollama de esta Mac.",
    "trash.no_list": "No se pudo leer la lista de archivos de {name}.",
    "trash.in_use":
        "{name} es el modelo que estás usando. Primero elige otro y "
        "después manda este al Basurero.",
    "trash.folder": "{replace} (modelo de Ollama)",
    "trash.unfinished":
        "Antes ya se intentó mover este modelo y no se terminó; sus "
        "archivos están en {folder}.",
    "trash.note":
        "{name}, un modelo de Ollama, está en el Basurero.\n\n"
        "Para regresarlo, mueve lo que hay en la carpeta blobs de aquí "
        "a\n"
        "  {list}\n"
        "y su manifiesto a\n"
        "  {manifest}\n\n"
        "O descárgalo otra vez: ollama pull {name}\n",
    "trash.stuck":
        "{name} no se pudo mover al Basurero ({e}), y algunos de sus "
        "archivos no se pudieron regresar; están en {folder}.",
    "trash.failed": "{name} no se pudo mover al Basurero: {e}",
    "trash.done":
        "{name} ya está en el Basurero ({gb:.1f} GB). El espacio se "
        "libera cuando lo vacías.",

    # licences a model asks for
    "licence.ask":
        "Antes de usar {model} hay que aceptar su licencia: {name}. "
        "Vuelve a elegirlo con la flecha junto a su nombre, o lee la "
        "licencia con `{read}`.",
    "licence.qwen-research.name": "Licencia de investigación de Qwen",
    "licence.qwen-research.text":
        "Alibaba Cloud ofrece este modelo bajo la Licencia de "
        "investigación de Qwen (Qwen Research Licence): solo para usos "
        "no comerciales. Para cualquier uso comercial hace falta otra "
        "licencia, que dan ellos.",
    "licence.qwen.name": "Licencia de Qwen",
    "licence.qwen.text":
        "Alibaba Cloud ofrece este modelo bajo la Licencia de Qwen "
        "(Qwen Licence), que no es de código abierto y tiene sus "
        "propias condiciones de uso.",

    # keys for other services
    "keys.no_connection":
        "No hay ninguna conexión de modelo que se llame '{s}'.",
    "keys.model": "el modelo {model} ({label})",
    "keys.model.where": "la página de tu cuenta en ese servicio",
    "keys.model.cost":
        "lo cobra el servicio según lo que uses, con sus precios",
    "keys.model.field": "una clave de API",
    "keys.unknown":
        "No uso ningún servicio que se llame '{service}'. Conozco "
        "estos: {list}.",
    "keys.no_vault":
        "los recuerdos no están cifrados, y una clave no se debe "
        "guardar sin cifrar. Primero escribe `python3 -m Mati.vault "
        "--setup`",
    "keys.touch_id.store": "guardar tu clave de {service}",
    "keys.locked":
        "la clave de {s} está guardada, pero los recuerdos están bajo llave",
    "keys.needed":
        "{what}: hace falta {field}, que sacas en {where} ({cost}). "
        "Mati no trae ninguna clave; agrega la tuya con `/key set "
        "{service} <valor>`.",
    "keys.none_shipped":
        "Mati no trae ninguna clave; todo lo que necesita una está "
        "apagado hasta que agregues la tuya",
    "keys.free_tier": "tiene un plan gratuito",
    "keys.ebay.what": "anuncios de eBay, también los que están cerca de ti",
    "keys.ebay.where":
        "developer.ebay.com, con una cuenta gratuita de desarrollador",
    "keys.ebay.field": "un App ID (Client ID)",
    "keys.foursquare.what": "lugares con más detalle que OpenStreetMap",
    "keys.foursquare.where": "location.foursquare.com/developer",
    "keys.foursquare.field": "una API Key",
    "keys.refused.yelp":
        "Yelp Fusion no tiene plan gratuito: cuesta al menos 299 "
        "dólares al mes desde 2024. Para buscar lugares, Mati usa "
        "OpenStreetMap, que no tiene calificaciones, así que te dice "
        "qué hay CERCA, no qué es lo mejor.",
    "keys.refused.google":
        "Google Places cobra por cada consulta y pide una tarjeta. "
        "OpenStreetMap hace lo mismo gratis.",

    # ══ playing things ══════════════════════════════════════════════════════════

    # asking for something to play
    "media.preset.empty":
        "No hay nada en la favorita {slot}. Pon una estación y di “guárdala como favorita {slot}”.",
    "media.preset.also_free": " La {free} también está libre.",
    "media.preset.failed":
        "La favorita {slot} es {name}, pero no arrancó: {msg}",
    "media.preset.nothing_on":
        "No hay nada sonando, así que no hay nada que guardar. Primero "
        "pon una estación y luego di “guárdala como favorita”.",
    "media.preset.full":
        "Las {slots} favoritas ya están ocupadas. Di “guárdala como favorita 4”"
        " para reemplazar una.",
    "media.could_not": "No pude: {msg}",
    "media.preset.none":
        "Todavía no tienes favoritas. Hay {slots} lugares: pon una "
        "estación y di “guárdala como favorita 1”.",
    "media.preset.all_set": " Ya están las diez.",
    "media.which_for":
        "¿Música, una estación, un podcast o una película para "
        "“{what}”? No quise adivinar y poner lo que no era.",
    "media.which":
        "¿Música, radio, un podcast o una película? Prefiero "
        "preguntarte que poner lo que no es.",
    "media.nothing_playing": "No hay nada sonando.",
    "media.folders_forgotten":
        "Ya no voy a leer ninguna carpeta. No toqué nada de lo que hay "
        "en ellas.",
    "media.no_folder": "No habías elegido ninguna carpeta.",
    "media.library_gone":
        "Ya no leo tu biblioteca de música; ahora la radio son "
        "estaciones y favoritas. Pídeme una estación o guarda una en "
        "tus favoritas.",
    "media.found_only": "La última vez solo encontré estas estaciones: {n}.",
    "media.no_list_pick": "No tengo una lista de estaciones para elegir.",
    "media.not_looked": "Todavía no he buscado estaciones en esta sesión.",
    "media.say_number": ". Di un número o “siguiente estación”.",
    "media.nothing_to_adjust":
        "No hay nada sonando aquí para subirle o bajarle.",
    "media.not_started": "No pude ponerlo ({name}).",
    "media.mine.no_folder":
        "¿En qué carpeta están tus archivos? Agrega una en "
        "Configuración → Carpetas de archivos, o di “agrega ~/Movies a mis carpetas”.",
    "media.mine.or_radio": " Para una estación, di “pon la radio”.",
    "media.mine.empty": "En tus carpetas no hay nada que pueda reproducir.",
    "media.mine.sample":
        " Es una de las muestras; elige una carpeta tuya en "
        "Configuración → Carpetas de archivos.",
    "media.mine.no_match": "Nada en tus carpetas coincide con “{want}”.",
    "media.mine.hear": " Di “qué hay en mis carpetas” para saber qué hay.",
    "media.mine.no_videos":
        "En tus carpetas no hay videos que pueda reproducir. Dime el "
        "nombre de una película, o di “pon películas viejas” y busco en "
        "archive.org.",
    "media.mine.no_music":
        "En tus carpetas no hay música. Para una estación, di “pon la radio”.",
    "media.mine.random": " La elegí al azar; dime el nombre si quieres otra.",
    "media.back_on": "{msg}. Es lo último que tenías puesto.",
    "media.lots_of": "{said} Tienes mucho de {genre} en tu biblioteca.",
    "media.nowhere_to_start":
        "Todavía no has puesto nada y no tienes favoritas. No he leído "
        "tu biblioteca de música: di “lee mi música” y saco los "
        "géneros una sola vez, para tener por dónde empezar.",
    "media.no_genres":
        "Todavía no has puesto nada, no tienes favoritas y tu "
        "biblioteca no me dio géneros. Dime uno, por ejemplo “pon jazz”, y lo guardo en tus favoritas.",
    "media.km_away": ", a {km:.0f} km",
    "media.more": " Di “siguiente estación” para oír otra; quedan {more}.",
    "media.none_start":
        "Encontré {count} estaciones para “{want}” y ninguna arrancó.",
    "media.one_failed": "{name} no arrancó: {msg}",
    "media.tried": "{rest} Probé {count} y no arrancaron.",
    "media.skipped": " (me salté {count} que no arrancaron)",
    "media.when.none":
        "No tengo registrada ninguna estación de “{when_words}”. Dime "
        "un género y busco una.",
    "media.when.no_address":
        "En ese momento puse {name}, pero no guardé la dirección de la "
        "estación.",
    "media.when.failed": "Era {name}, pero ahora no arranca: {msg}",
    "media.when.playing": "{msg}. Es lo que tenías puesto: {when_words}.",
    "media.podcast.which": "¿Cuál programa?",
    "media.podcast.no_feed":
        "{title} aparece en la lista, pero no se pudo abrir ({e}).",
    "media.podcast.no_episodes":
        "{title} no tiene episodios que yo pueda abrir.",
    "media.podcast.failed":
        "Encontré {title}, pero el episodio no arrancó: {msg}",
    "media.film.reel":
        "{count} cortos seguidos de la época del cine mudo, empezando "
        "con {title}.",
    "media.film.shelves":
        "Solo busco películas en las colecciones que conozco: ",
    "media.film.no_match":
        "No hay nada en las colecciones de dominio público para “{what}”.",
    "media.film.nothing": "Las colecciones de películas no me dieron nada.",
    "media.film.not_playable": "{f} aparece en la lista, pero {why}.",
    "media.nothing_was": "No había nada sonando.",
    "media.not_resumed": "No se pudo continuar: {msg}.",
    "media.the_film": "la película",
    "media.nothing_paused": "No hay nada en pausa.",
    "media.preset.free_one": " Queda {free} lugar libre.",
    "media.preset.free_many": " Quedan {free} lugares libres.",
    "media.preset.playing": "Favorita {slot}: {msg}",
    "media.volume": "Volumen al {percent}%.",
    "media.mine.which":
        "Tienes {count} videos. ¿Cuál quieres? Por ejemplo: {names}.",
    "media.mine.which_sample":
        "En las muestras hay {count} videos. ¿Cuál quieres? Por "
        "ejemplo: {names}.",
    "media.unknown.station":
        "No conozco ninguna estación “{words}”. ¿Es un género, un lugar"
        " o el nombre de algo? ¿O entendí mal lo que dijiste?",
    "media.unknown.podcast":
        "No conozco ningún podcast “{words}”. ¿Es un género, un lugar o"
        " el nombre de algo? ¿O entendí mal lo que dijiste?",
    "media.unknown.film":
        "No conozco ninguna película “{words}”. ¿Es un género, un lugar"
        " o el nombre de algo? ¿O entendí mal lo que dijiste?",
    "media.stopped": "Detuve {name}.",
    "media.paused": "Dejé en pausa {name}.",
    "media.playing": "Suena {name}.",
    "media.paused_line": "Dejé en pausa {names}. Di “reanuda” para continuar.",
    "media.and": " y ",

    # the radio
    "radio.no_directory":
        "no se pudo conectar con ningún directorio de radio ({name})",
    "radio.no_list": "No tengo una lista de estaciones para recorrer.",
    "radio.first": "Esa fue la primera que encontré.",
    "radio.no_audio": "no se pudo cargar el sistema de audio",
    "radio.bad_address": "esa dirección no sirve para reproducir",
    "radio.not_yours":
        "ese archivo no es un episodio guardado ni está en una de tus carpetas",
    "radio.no_match":
        "nada coincide con {station!r}. ¿Es un género, un lugar o el "
        "nombre de una estación?",
    "radio.player_failed": "el reproductor no arrancó: {e}",
    "radio.failed": "{name} no arrancó",
    "radio.timed_out":
        "{name} no arrancó en {ready_timeout:.0f} s; puede que la "
        "transmisión esté caída",
    "radio.nothing_paused": "no hay nada en pausa",
    "radio.last": "Esa fue la última de {count}.",
    "radio.last_for": "Esa fue la última de {count} para “{wanted}”.",

    # podcasts
    "podcast.no_feed": "no se pudo abrir ese programa ({name})",
    "podcast.bad_feed": "la lista de episodios no se puede leer",
    "podcast.no_size": "de tamaño desconocido",
    "podcast.no_file": "ese episodio no trae archivo",
    "podcast.too_large":
        "ese episodio pesa {mb:.0f} MB y el límite es de {max_episode_mb} MB",
    "podcast.kept_already": "ya estaba guardado",
    "podcast.declared_large":
        "el servidor dice que pesa {declared:.0f} MB, más del límite",
    "podcast.past_limit": "se pasó del límite, así que lo detuve",
    "podcast.no_download": "no se pudo descargar ({name})",
    "podcast.kept": "  [podcast] guardado: {path} ({path2:.1f} MB)",
    "podcast.no_address":
        "no hay ninguna dirección de episodio para reproducir",

    # the ten favourites
    "presets.range": "las favoritas van del 1 al {slots}",
    "presets.not_station": "esa no es una estación que pueda guardar",
    "presets.saved": "{name} es tu favorita {n}",
    "presets.replacing": ", en lugar de {name}",

    # the person's media folders
    "folders.refused":
        "macOS no me deja abrir {path}. Puedes darme permiso en "
        "Configuración del Sistema → Privacidad y seguridad → Archivos "
        "y carpetas.",
    "folders.no_open": "No se pudo abrir {path} ({strerror}).",
    "folders.away": "{path} está en “{vol}”, que no está conectado.",
    "folders.missing": "{path} ya no está ahí.",
    "folders.which": "¿Cuál carpeta? Dame su ruta, por ejemplo ~/Movies.",
    "folders.whole_disk":
        "No todo el disco. Elige la carpeta donde están tus archivos, "
        "como Películas o Música.",
    "folders.not_found": "No encuentro ninguna carpeta en {path}.",
    "folders.already": "{p} ya es una de tus carpetas.",
    "folders.not_yours": "{path} no es una de tus carpetas.",
    "folders.removed": "Ya no voy a leer {p}. No toqué nada de lo que hay ahí.",
    "folders.replaced": "Ahora leo {p} en su lugar. {summary_sentence}",
    "folders.no_chooser": "no se abrió la ventana para elegir carpeta",
    "folders.none": "Todavía no eliges ninguna carpeta.",
    "folders.cannot_play": "{other} que no puedo reproducir aquí",
    "folders.nothing": "nada que pueda reproducir",
    "folders.capped": " Dejé de leer al llegar a {max_files} archivos.",
    "folders.none_add":
        "Todavía no eliges ninguna carpeta. Agrega una en Configuración"
        " → Carpetas de archivos, o di “agrega ~/Movies a mis carpetas”.",
    "folders.example": " Por ejemplo: ",
    "folders.samples":
        " Son las muestras; elige una carpeta tuya en Configuración → "
        "Carpetas de archivos.",
    "folders.wrong_kind":
        "Encontré {title} en {folder}, pero es {upper} y aquí no lo "
        "puedo reproducir. Una app como IINA o VLC sí puede.",
    "folders.failed": "{title} no arrancó: {msg}.",
    "folders.gone": "Ese archivo ya no está en tus carpetas.",
    "folders.added": "Agregué {p}. {summary}",
    "folders.choose": "Elige una carpeta de películas, música o grabaciones",
    "folders.cancelled": "cancelado",
    "folders.playing": "{title}, de {folder}.{note}",

    # films from the archive
    "archive.down": "no se pudo conectar con el archivo ({name})",
    "archive.no_video": "no trae ningún video que se pueda reproducir",
    "archive.too_large":
        "la copia más ligera pesa {mb:.0f} MB y el límite es de {max_mb} MB",
    "archive.no_open": "no se pudo abrir",
    "archive.kept": "  [film] guardado: {safe} ({path:.1f} MB)",
    "media.carrying_on":
        "{say} Sigo desde el minuto {at}; di “desde el principio” para "
        "empezar otra vez.",

    # the samples
    "samples.too_large": "un archivo pesa más de lo que debería",
    "samples.wrong": "un archivo no coincide con su suma de verificación",
    "samples.coming": "Las muestras ya vienen en camino.",
    "samples.here": "Ya están las muestras.",
    "samples.failed": "No se pudieron descargar las muestras ({e}).",
    "samples.none": "todavía no están",

    # answers about what played
    "dj.taste.once":
        "Ya leí tu biblioteca una vez, el {s}. No lo vuelvo a hacer.",
    "dj.taste.none_here": "en esta computadora no hay biblioteca de música",
    "dj.taste.not_open":
        "tu biblioteca de música todavía no contesta; Música tiene que "
        "estar abierta. Intenta otra vez en un momento.",
    "dj.taste.no_genres":
        "Llegué a tu biblioteca, pero no me dio géneros; puede que las "
        "canciones no los tengan puestos. No guardé nada, así que me lo"
        " puedes volver a pedir.",
    "dj.taste.noted":
        "Anoté {count} géneros de tu biblioteca, empezando por los que "
        "más tienes: {list}. No la vuelvo a leer.",
    "dj.playlist.no_name": "una lista necesita un nombre",
    "dj.playlist.no_tracks": "no dijiste ninguna canción",
    "dj.playlist.exists": "“{n}” ya existe y no la voy a reemplazar",
    "dj.playlist.failed": "Música no quiso crear la lista",
    "dj.playlist.made":
        "creé “{n}”; canciones que encontré: {added} de {count}",
    "dj.playlist.made_empty":
        "creé “{n}”, pero ninguna de esas canciones está en la biblioteca",
    "dj.rating.range": "una calificación va de 0 a 5 estrellas",
    "dj.rating.no_track": "“{q}” no está en la biblioteca",
    "dj.rating.cleared": "{out}: sin calificación",
    "dj.not_recorded": "  [dj] no se pudo registrar lo que sonó: {e!r}",
    "dj.stopped_closed": "Lo detuve y cerré {list}.",
    "dj.sealed":
        "Sí he puesto cosas, pero ahorita el registro está bajo llave y"
        " no lo puedo leer.",
    "dj.no_record":
        "No tengo registrado qué estaba sonando entonces. Dime la "
        "estación y la próxima vez me acuerdo.",
    "dj.again": "Otra vez {name}. Aquí tienes.",
    "dj.was_not_now": "Era {name}, pero ahorita no arranca.",
    "dj.was": "Era {name}.",
    "dj.feed_failed": "Tengo {title}, de {feed}, pero no arranca.",
    "dj.no_directory": "No pude conectarme con el directorio de radio ({e}).",
    "dj.none_start":
        "Encontré {count} estaciones de {genre} y ninguna arrancó. "
        "¿Busco algo cerca de ti o probamos con otro género?",
    "dj.not_in_library":
        "“{what}” no está en la biblioteca. Si me dices un tipo de "
        "música, te busco una estación.",
    "dj.times": " La has puesto {played} veces.",
    "dj.track": "{name}, de {artist}.{extra} Aquí tienes.",
    "dj.track_failed": "Encontré {name}, pero no arrancó.",
    "dj.that_video": "Ese video: {title}, de {feed}. Aquí tienes.",
    "dj.that_episode": "Ese episodio: {title}, de {feed}. Aquí tienes.",
    "dj.stopped": "Listo, lo detuve.",
    "dj.rating.set": "{name}: {stars:g} de 5 estrellas",

    # ══ projects, money, reminders and the morning report ═══════════════════════
    "date.days": "lunes martes miércoles jueves viernes sábado domingo",
    "date.days_short": "lun mar mié jue vie sáb dom",
    "date.months":
        "enero febrero marzo abril mayo junio julio agosto septiembre "
        "octubre noviembre diciembre",
    "date.months_short": "ene feb mar abr may jun jul ago sep oct nov dic",
    "date.day_month": "{d:%-d de %B}",
    "date.day_month_short": "{d:%-d %b}",

    # numbers and lists said out loud
    "speech.numbers":
        "cero uno dos tres cuatro cinco seis siete ocho nueve diez once"
        " doce trece catorce quince dieciséis diecisiete dieciocho "
        "diecinueve veinte",
    "speech.and": " y ",

    # projects
    "projects.choosing": "todavía por elegir entre ",
    "projects.where": "Así vamos con {title}: ",
    "projects.no_aim": "sin definir; dime a qué quieres llegar",
    "projects.my_proposal": " (es propuesta mía; dime si no es lo que quieres)",
    "projects.part_of": "Parte de: {title}",
    "projects.parts": "Partes, cada una es un proyecto propio: ",
    "projects.told": "Lo que me contaste",
    "projects.asked": "Lo que te pregunté antes de planear; falta tu respuesta",
    "projects.unknown": "Falta averiguar",
    "projects.choices": "Opciones en pie, ninguna confirmada",
    "projects.ruled_out": "Descartado",
    "projects.advice": "Lo que te he sugerido y en qué quedó",
    "projects.on_screen": "El registro de {title} está en la pantalla.",
    "projects.no_steps": " Todavía no tiene pasos.",
    "projects.all_done": " Ya están hechos los {total} pasos.",
    "projects.one_done": " Su único paso está hecho.",
    "projects.at_step": " Va en el paso {count} de {total}",
    "projects.ask.choose": "¿Anoto “{what}” como tu elección para {title}?",
    "projects.ask.rule_out": "¿Descarto “{what}” para {title}?",
    "projects.ask.done": "¿Marco “{text}” como hecho en {title}?",
    "projects.ask.which": "¿Qué parte de {title} es? {listed}",
    "projects.ask.or_new":
        " Si no es ninguna, di “nuevo” y lo anoto como hecho.",
    "projects.ask.new": " Di “nuevo” y lo anoto como hecho.",
    "projects.ask.halted":
        "Nos quedamos a la mitad de {title}. ¿Lo guardo como proyecto "
        "para poder retomarlo después?",
    "projects.no_name": "Está bien, sin {noun}.",
    "projects.kept_as": "Guardado como {noun}: {name}. ",
    "projects.tell_aim": "Dime a qué quieres llegar y lo tendré presente.",
    "projects.closed":
        "Ese proyecto ya no está abierto, así que no cambié nada.",
    "projects.stays_one":
        "Está bien, {title} sigue siendo un solo proyecto. Pídeme que "
        "lo divida en partes cuando quieras.",
    "projects.already_all": "Esos ya son proyectos, así que no cambié nada.",
    "projects.kept_parts":
        "Guardados como proyectos propios, dentro de {title}: {list}. "
        "Dime a qué quieres llegar con cada uno cuando quieras.",
    "projects.start_with": " Empecemos con {kept}.",
    "projects.unchanged": "Está bien, no cambié nada.",
    "projects.done": "Hecho: “{text}”, en {title}.",
    "projects.noted_done": "Anotado como hecho en {title}: “{ev}”.",
    "projects.which_unclear": "No supe cuál era, así que no cambié nada.",
    "projects.decided": "Decidido para {title}: {text}.",
    "projects.ruled_out_for": "Descartado para {title}: {text}.",
    "projects.ask.parts":
        "¿En qué partes? Dime sus nombres, por ejemplo: viaje, presupuesto.",
    "projects.ask.split":
        "Aquí hay varios proyectos en uno. ¿Los guardo como proyectos "
        "propios, dentro de {title}?  {listed}  Di que sí para todos, o"
        " los números que quieras.",
    "projects.before_plan":
        "Antes de planearlo necesito saber algunas cosas:\n",
    "projects.one_message": "\nCuéntame lo que puedas, en un solo mensaje.",
    "projects.ask.which_under":
        "¿Cuáles guardo dentro de {title}? Dime sus nombres y cada uno "
        "será un proyecto propio ahí dentro.",
    "projects.busy_under":
        "Tengo otra pregunta pendiente contigo. Contéstala y luego "
        "vuelve a decirme cuáles guardo dentro de {title}.",
    "projects.none":
        "Todavía no hay ningún proyecto abierto. Di “haz de esto un "
        "proyecto” cuando quieras guardar uno.",
    "projects.name_one": "\nDime el nombre de uno y te lo muestro.",
    "projects.already": "{title} ya es un proyecto.",
    "projects.ask.keep":
        "¿Guardo {title} como {noun}? Di que sí, o “llámalo …” para "
        "ponerle otro nombre.",
    "projects.busy_keep":
        "Tengo otra pregunta pendiente contigo. Contéstala y luego "
        "vuelve a pedirme que guarde esto como {noun}.",
    "projects.target": "La meta de {title}: {aim}.",
    "projects.next_for": "Lo que sigue en {title}: {group}.",
    "projects.noun.project": "proyecto",
    "projects.the_noun.project": "al proyecto",
    "projects.noun.goal": "meta",
    "projects.the_noun.goal": "a la meta",
    "projects.noun.plan": "plan",
    "projects.the_noun.plan": "al plan",
    "projects.noun.task": "tarea",
    "projects.the_noun.task": "a la tarea",
    "projects.this": "esto",
    "projects.section.open": "Pendiente",
    "projects.done_on": "{text} (hecho el {day})",
    "projects.next_is": "lo que sigue es {text}",
    "projects.opened": "{title}, desde el {day}",
    "projects.aim": "Meta: {aim}",
    "projects.kind": "Tipo: {kind}",
    "projects.section.done": "Hecho",
    "projects.section.next": "Lo que sigue",
    "projects.section.decided": "Decidido",
    "projects.state.given": "sin respuesta todavía",
    "projects.state.done": "hecho",
    "projects.state.already_done": "ya estaba hecho",
    "projects.state.declined": "descartado",
    "projects.state.taken": "aceptado",
    "projects.state.no_answer": "sin respuesta",
    "projects.state.superseded": "reemplazado",
    "projects.not_kept_one": "Está bien, no lo guardé.",
    "projects.not_kept_many": "Está bien, no los guardé.",
    "projects.noted_one": " Anoté la sugerencia que te he hecho hasta ahora.",
    "projects.noted_many":
        " Anoté las {count} sugerencias que te he hecho hasta ahora.",
    "projects.kept": "Guardado: {title}.{noted} ",
    "projects.tell_aim_show":
        "Dime a qué quieres llegar y lo tendré presente. Cuando quieras"
        " ver cómo va, di “muéstrame mi {noun}”.",
    "projects.finished":
        "{title}: lo marqué como terminado. Se queda en el registro.",
    "projects.withdrawn":
        "{title}: lo marqué como cancelado. Se queda en el registro.",
    "projects.kept_one": "Guardado como proyecto: {names}.{first} ",
    "projects.kept_many": "Guardados como proyectos: {names}.{first} ",
    "projects.planning":
        "Gracias, eso era lo que necesitaba. Estoy armando el plan para"
        " {title}; en un minuto más o menos di “muéstrame el proyecto” para "
        "verlo.",
    "projects.already_under_one": "{names} ya está dentro de {title}.",
    "projects.already_under_many": "{names} ya están dentro de {title}.",
    "projects.kept_under_one":
        "Guardado dentro de {title}, como proyecto propio: {names}.",
    "projects.kept_under_many":
        "Guardados dentro de {title}, cada uno como proyecto propio: {names}.",
    "projects.listed": "  - {title} (desde el {day})",
    "projects.open_count_one": "Tienes {count} proyecto abierto:",
    "projects.open_count_many": "Tienes {count} proyectos abiertos:",
    "projects.ask.name": "¿Qué nombre le pongo {noun}?",
    "projects.ask.finished": "¿Marco {title} como terminado?",
    "projects.ask.withdrawn": "¿Marco {title} como cancelado?",

    # what a big project can be split into; the name becomes the new project's title
    "projects.part.travel": "viaje",
    "projects.part.travel.about": "cómo llegar",
    "projects.part.budget": "presupuesto",
    "projects.part.budget.about": "el dinero",
    "projects.part.paperwork": "trámites",
    "projects.part.paperwork.about": "documentos y solicitudes",
    "projects.part.housing": "vivienda",
    "projects.part.housing.about": "dónde vas a vivir",
    "projects.part.work": "trabajo",
    "projects.part.work.about": "ingresos por trabajo",
    "projects.part_title": "{part} para {title}",

    # questions before a plan
    "planner.where": "¿Dónde va a ser? ¿Dónde estás tú y dónde tiene que ser?",
    "planner.when": "¿Para cuándo tiene que estar?",
    "planner.who": "¿Quién más participa?",
    "planner.have": "¿Qué tienes ya para esto?",
    "planner.spend": "¿Cuánto puedes gastar?",

    # money
    "money.price.unreadable": "No pude leer ese precio.",
    "money.price.few": "Solo he visto {count} precio(s) de eso.",
    "money.price.lowest": "es el más bajo que he visto, menos de {lo}.",
    "money.price.good": "menos de los {mid} que suelo ver.",
    "money.price.typical": "más o menos los {mid} que suelo ver.",
    "money.price.high": "más de los {hi} que había visto.",
    "money.over": "{name} se pasó por {value}",
    "money.left": "quedan {left_c} en {name}",
    "money.due": "pagos para esta semana: {count}",
    "money.budget.unclear":
        "Eso lo puedo preparar; solo necesito {why}. Dilo así: "
        "“un presupuesto de 4,000 al mes para comida”.",
    "money.spend.unclear":
        "Eso lo puedo anotar; solo necesito {why}. Dilo así: "
        "“gasté 250 en gasolina”.",
    "money.budget.no_name":
        "Tengo {cents} por {period}, pero no sé bien cómo llamarlo. "
        "¿Qué nombre le ponemos a este presupuesto?",
    "money.budget.set":
        "{cents} por {period} para {name}. Dime lo que vayas gastando y"
        " yo llevo la cuenta.",
    "money.spend.how_much":
        "¿Cuánto fue{where}? No alcancé a entender la cantidad.",
    "money.spend.against": ", de {budget}; quedan {cents_left} de {limit_c}",
    "money.spend.no_budget":
        " de {item}; no hay ningún presupuesto con ese nombre",
    "money.need.amount": "una cantidad",
    "money.need.for": "saber para qué es",
    "money.need.period": "saberlo por semana, por quincena o por mes",
    "money.need.in_pesos": "la cantidad en pesos",
    "money.need.one_by_one": "que me digas los gastos uno por uno",
    "money.need.how_much": "saber cuánto fue",
    "money.period.day": "día",
    "money.period.week": "semana",
    "money.period.month": "mes",
    "money.period.fortnight": "quincena",
    "money.at": " en {merchant}",
    "money.on": " en {item}",
    "money.recorded": "Anoté {cents}",

    # a budget told in pieces
    "budget.need.amount": "cuánto quieres destinar a {name}",
    "budget.need.period": "si {name} es por día, por semana o por mes",
    "budget.need.people": "para cuántas personas es",
    "budget.need.span": "cuánto tiempo debe cubrir",
    "budget.no_figure": "  {name}: todavía sin cantidad",
    "budget.per_person": "por persona",
    "budget.up_to": "hasta ",
    "budget.head": "Presupuesto hasta ahora",
    "budget.total": "  total de todo el periodo: {total}",
    "budget.still_need": "Todavía necesito saber {gap}.",
    "budget.yours": "Tu presupuesto hasta ahora",
    "budget.total_said": "{total} en todo el periodo",
    "budget.on_screen": "{what} está en la pantalla: {list}.",
    "budget.per": "por {period}",
    "budget.item": "  {name}: {upto}{amount}",
    "budget.for": " para {label}",
    "budget.people_one": ", {count} persona",
    "budget.people_many": ", {count} personas",
    "budget.months": ", {count} meses",
    "budget.days_one": ", {count} día",
    "budget.days_many": ", {count} días",
    "budget.items_one": "un concepto",
    "budget.items_many": "{count} conceptos",

    # reminders
    "reminder.today": " a las {d:%H:%M}",
    "reminder.on": " el {d:%a %-d %b} a las {d:%H:%M}",
    "reminder.nameless": "eso que me dijiste",
    "reminder.line": "Me pediste que te recordara{when}: {what}.",

    # the calendar
    "calendar.no_permission":
        "no tengo permiso para ver el calendario (estado {status}); no "
        "copié ni quité nada",
    "calendar.nothing": "EventKit no devolvió nada",

    # the morning report
    "report.stale":
        "nada de las últimas {world_fresh_hours} h; tengo {stale} "
        "noticia(s) más vieja(s), pero no son de hoy",
    "report.part_way":
        "voy a la mitad de {title}: {done:,} de {total:,} fragmentos",
    "report.waiting": "por leer: {title}",
    "report.questions": "preguntas que guardo hasta que salga el tema: {n}",
    "report.predictions":
        "de {resolved} predicciones que ya se pudieron comprobar, "
        "acerté {hits}",
    "report.not_well": "; todavía no predigo bien a esta persona",
    "report.lately": "en la última semana tengo ",
    "report.settling":
        "mi campo se ha estado asentando en cerca de {settledness_recent}",
    "report.title":
        "Mi informe del {when:%A %-d de %B}, hecho a las {when:%H:%M}.",
    "report.on_screen": "{lead} está en la pantalla: {parts}.",
    "report.at": "{day:%a %H:%M}",
    "report.all_day": "{day:%a}, todo el día",
    "report.untitled": "(sin título)",
    "report.missed": "{d:%a} {date} {d:%H:%M} (se pasó)",

    # its headings
    "report.agenda": "Para hoy",
    "report.reminders": "Recordatorios de hoy",
    "report.outside": "Afuera",
    "report.money": "Dinero",
    "report.news": "En el mundo",
    "report.thought": "Lo que estuve pensando anoche",
    "report.due": "Para ahora",
    "report.reading": "Lecturas",
    "report.asking": "Preguntas pendientes",
    "report.condition": "Cómo he estado",
    "report.expected": "Predicciones",
    "report.nothing": "Hoy no trae nada para ti.",

    # the same report, said out loud
    "report.agenda.said_one": "un evento en el calendario",
    "report.agenda.said_many": "{count} eventos en el calendario",
    "report.reminders.said_one": "un recordatorio para hoy",
    "report.reminders.said_many": "{count} recordatorios para hoy",
    "report.news.said_one": "un titular",
    "report.news.said_many": "{count} titulares",
    "report.due.said_one": "un pendiente para ahora",
    "report.due.said_many": "{count} pendientes para ahora",
    "report.outside.said": "el clima",
    "report.money.said": "el dinero",
    "report.reading.said": "lo que estoy leyendo",
    "report.lead": "Mi informe",
    "report.not_made":
        "Todavía no he hecho el informe de la mañana. Hago uno cada "
        "día, una hora antes de que salga el sol.",
    "report.offer": "Ya está mi informe de la mañana. ¿Lo quieres ver?",

    # ══ the clock, the weather, routes, deals, drafts and the desk ══════════════

    # when it is, and when they last talked
    "clock.never": "Es la primera vez que hablamos.",
    "clock.last.today": "Hablamos hoy más temprano, a las {last}.",
    "clock.last.yesterday":
        "La última vez que hablamos fue ayer, a las {last}.",
    "clock.last.how_long":
        "Han pasado {days} días: la última vez que hablamos fue el {last}.",
    "clock.last.day":
        "La última vez que hablamos fue el {last}, hace {days} días.",
    "clock.first_now":
        "Es la primera vez que hablamos: esta es nuestra primera conversación.",
    "clock.age": "Me iniciaron el {bd}, así que tengo {days}.",
    "clock.first": "Hablamos por primera vez el {bd}, hace {days}.",
    "clock.since": " La última vez fue el {last}, {days}.",
    "clock.not_today": "Hoy todavía no hemos hablado.",
    "clock.earlier": "Hoy ya hablamos: {n}.",
    "clock.not_that_day": "No hablamos {label} ({d}).",
    "clock.that_day": "Hablamos {label}, {d}: {n}.",
    "clock.not_this_week": "Esta semana, desde el {monday}, no hemos hablado.",
    "clock.this_week": "Esta semana, desde el {monday}, llevamos {n}.",
    "clock.not_last_week":
        "No hablamos la semana pasada (del {a} al {b}) ni en los 7 días"
        " antes de hoy.",
    "clock.last_week":
        "La semana pasada, del {a} al {b}, tuvimos {n_cal}; en los 7 "
        "días antes de hoy, {n_7}.",
    "date.ordinals":
        "1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24"
        " 25 26 27 28 29 30 31",
    "clock.day": "{d:%A %-d de %B de %Y}",
    "clock.day_no_year": "{d:%A %-d de %B}",
    "clock.weekday_nth": "{d:%A} {nth}",
    "clock.weekday": "{d:%A}",
    "clock.nth": "día {nth}",
    "clock.month_year": "{d:%B de %Y}",
    "clock.month": "{d:%B}",
    "clock.year": "{d:%Y}",
    "clock.time": "son las {time}",
    "clock.on": "y hoy es {when}",
    "clock.in": "y estamos en {when}",
    "clock.just_day": "hoy es {when}",
    "clock.just_month": "estamos en {when}",
    "clock.now": "{said}.",
    "clock.yes": "Sí, {said}.",
    "clock.no": "No, {said}.",
    "clock.part.night": "es de madrugada",
    "clock.part.early": "es temprano por la mañana",
    "clock.part.morning": "es de mañana",
    "clock.part.afternoon": "es de tarde",
    "clock.part.evening": "es tarde-noche",
    "clock.part.late": "es de noche",
    "clock.ago.today": "hoy",
    "clock.ago.yesterday": "ayer",
    "clock.ago.days": "hace {days} días",
    "clock.on_weekday": "el {d:%A}",
    "clock.days_one": "{count} día",
    "clock.days_many": "{count} días",

    # an exchange is one message and its reply
    "clock.exchanges_one": "{count} intercambio",
    "clock.exchanges_many": "{count} intercambios",

    # the weather
    "weather.no_lookup": "no se pudo buscar ese lugar ({name})",
    "weather.down": "no se pudo conectar con el servicio del clima ({name})",
    "weather.now": "{sky}, {now:.0f}{units} en {place}",
    "weather.range": ", entre {low:.0f} y {high:.0f} hoy",
    "weather.rain": ", {rain_chance}% de probabilidad de lluvia",

    # the sky, by its WMO code
    "weather.sky.0": "despejado",
    "weather.sky.1": "casi despejado",
    "weather.sky.2": "medio nublado",
    "weather.sky.3": "nublado",
    "weather.sky.45": "niebla",
    "weather.sky.48": "niebla helada",
    "weather.sky.51": "llovizna ligera",
    "weather.sky.53": "llovizna",
    "weather.sky.55": "llovizna fuerte",
    "weather.sky.56": "llovizna helada",
    "weather.sky.57": "llovizna helada fuerte",
    "weather.sky.61": "lluvia ligera",
    "weather.sky.63": "lluvia",
    "weather.sky.65": "lluvia fuerte",
    "weather.sky.66": "lluvia helada",
    "weather.sky.67": "lluvia helada fuerte",
    "weather.sky.71": "nevada ligera",
    "weather.sky.73": "nevada",
    "weather.sky.75": "nevada fuerte",
    "weather.sky.77": "granos de nieve",
    "weather.sky.80": "chubascos aislados",
    "weather.sky.81": "chubascos",
    "weather.sky.82": "chubascos muy fuertes",
    "weather.sky.85": "chubascos de nieve",
    "weather.sky.86": "chubascos de nieve fuertes",
    "weather.sky.95": "tormenta eléctrica",
    "weather.sky.96": "tormenta eléctrica con granizo",
    "weather.sky.99": "tormenta eléctrica con granizo fuerte",
    "weather.sky.unknown": "difícil de describir",

    # getting there
    "route.offline_off": "las rutas sin internet están apagadas",
    "route.answering": "hay un motor de rutas contestando en {url}",
    "route.not_answering":
        "las rutas sin internet están encendidas, pero nada contesta en"
        " {url} ({name})",
    "route.no_lookup":
        "No pude buscar ese lugar ({name}). ¿En qué ciudad o país está?",
    "route.no_framework": "aquí no está disponible el sistema de mapas",
    "route.no_mapkit": "MapKit no cargó",
    "route.too_long": "la ruta tardó demasiado en calcularse",
    "route.none":
        "no llegó ninguna ruta para eso. ¿Los dos lugares están bien? "
        "¿La busco en coche?",
    "route.unclear":
        "No pude sacar una ruta entre esos dos. ¿Me das los nombres con"
        " más detalle, como una ciudad o una dirección?",
    "route.engine_silent": "el motor de rutas local no contestó ({name})",
    "route.engine_none": "el motor local no devolvió ninguna ruta",
    "route.no_start":
        "No sé desde dónde salir. Guarda un lugar con /weather set, o dime uno",
    "route.miles": "{mi:.1f} millas",
    "route.feet": "{feet} pies",
    "route.summary": "{distance}, más o menos {time}",
    "route.via": " por {via}",

    # places nearby
    "places.down": "no se pudo conectar con los datos del mapa ({name})",
    "places.bad": "los datos del mapa llegaron en un formato que no conozco",

    # store deals
    "deals.not_here": "las ofertas de tiendas no cubren este país",
    "deals.down": "no se pudieron leer los folletos locales ({name})",
    "deals.bad": "los folletos locales llegaron en un formato que no conozco",
    "deals.at": " en {merchant}",
    "deals.was": " (antes {was})",
    "deals.through": ", hasta el {day}",

    # a piece of writing in hand
    "drafts.noted": "Anotado, sobre {where}: {note}",
    "drafts.opened_about":
        "Voy a tener “{title}” abierto como lo que estamos trabajando, "
        "con lo que me acabas de contar, hasta que digas que "
        "terminamos.",
    "drafts.back": "Volvemos a “{title}”.",
    "drafts.closed":
        "Cerré “{title}” por ahora. Queda guardado; di “let's work on "
        "{title}” para retomarlo.",
    "drafts.open":
        "Abierto: “{title}”. Lo tengo presente hasta que digas que terminamos.",
    "drafts.at_end": "el punto donde va el texto",
    "drafts.whole": "el texto completo",

    # a text pasted to talk about
    "desk.placeholder":
        "[pegado: “{title}”, {words:,} palabras, en tu escritorio]",
    "desk.ack_one":
        "Está en mi escritorio: “{title}”, {words:,} palabras, {count} "
        "sección. No lo guardé en mis recuerdos; puedo ver cualquier "
        "parte mientras platicamos. ¿Con qué quieres empezar?",
    "desk.ack_many":
        "Está en mi escritorio: “{title}”, {words:,} palabras, {count} "
        "secciones. No lo guardé en mis recuerdos; puedo ver cualquier "
        "parte mientras platicamos. ¿Con qué quieres empezar?",

    # ══ the server's messages, the voices, dictation, questions, greetings and feeds ═══

    # what the server answers
    "server.field_held":
        "\n"
        "  {holder} (pid {pid}) está usando el campo.\n"
        "  Ciérralo primero: si dos procesos escriben en θ₀, cada uno "
        "borra lo del otro.\n",
    "server.unlock_reason": "desbloquear los recuerdos de Mati",
    "server.no_vault": "no hay bóveda",
    "server.too_many_tries":
        "demasiadas frases incorrectas; espera un minuto e inténtalo de nuevo",
    "server.no_successor":
        "no se pudo iniciar otro servidor ({e}); no se detuvo nada",
    "server.restarting":
        "deteniéndome; el nuevo tarda unos dos minutos en despertar",
    "server.restart_locked":
        "el llavero de esta Mac no tiene la clave, así que el nuevo "
        "servidor no podrá leer tus recuerdos hasta que los desbloquees",
    "server.held_by": "{who} está usando el campo; ciérralo y Mati lo retoma.",
    "server.something": "otro programa",
    "server.not_taken_back": "Mati no pudo retomar el campo. POST /wake.",
    "server.terminal_off": "la terminal está apagada",
    "server.terminal_how":
        "Configuración → Mostrar terminal, en la aplicación de Mati",
    "voices.too_large":
        "Ese archivo es mucho más grande que un archivo de voz.",
    "dictation.too_long": "Esa grabación dura más de dos minutos.",
    "server.model_missing": "ese modelo no está en Ollama en esta Mac",
    "server.no_connection": "no existe esa conexión",
    "server.licence": "primero hay que aceptar su licencia",
    "server.model_unusable": "no se pudo usar",
    "server.model_needs": "faltan el tipo y el nombre del modelo",
    "server.claude_key": "Claude necesita una clave de API",
    "server.warning_first": "primero hay que aceptar la advertencia",
    "server.key_not_stored": "no se pudo guardar la clave: {e}",
    "server.not_that_model": "ese no es el modelo en uso",
    "voices.not_whole": "Ese archivo no llegó completo.",
    "dictation.not_whole": "Esa grabación no llegó completa.",
    "server.nothing_to_read": "no hay nada que leer",
    "server.rtf":
        "eso es RTF, no texto. Conviértelo primero:  textutil -convert "
        "txt <file>",
    "server.pasted": "texto pegado",
    "server.no_file": "no hay ningún archivo en {src!r}",
    "server.which_work": "¿qué obra?",
    "server.no_match": "nada coincide con {title!r}",
    "server.would_delete":
        "Se borrarían para siempre {n} pasajes de {count} obra(s). "
        "Envíalo de nuevo con confirm para hacerlo.",
    "folders.not_opened":
        "No se abrió la ventana para elegir carpeta. Di “agrega ~/Movies a mis carpetas”.",
    "server.samples": "Descargando las muestras: unos {total_mb} MB.",
    "server.which_one": "¿cuál? n empieza en 1",
    "server.cannot_read": "no se puede leer: {e}",
    "server.text_or_path": "hace falta un texto o una ruta",
    "server.untitled": "un documento sin título",
    "server.no_time": "no entendí la hora",
    "server.say_when": "di cuándo, por ejemplo “en 2 horas” o “a las 3 de la tarde”",
    "server.standing_in": ", mientras tanto",
    "desk.done_one": "Listo, ya lo quité de mi escritorio.",
    "desk.done_many": "Listo, ya los quité de mi escritorio.",

    # the natural voices
    "voices.only_mac": "solo funcionan en una Mac",
    "voices.old_macos": "necesitan macOS 15 o posterior",
    "voices.other_chip": "no están hechas para el procesador de esta Mac",
    "voices.old_chip":
        "el procesador de esta Mac es demasiado antiguo para ellas",
    "voices.unsupported": "No están disponibles en esta Mac: {supported}.",
    "voices.fetching":
        "Descargando, una sola vez: {done:.0f} de {total:.0f} MB. "
        "Mientras tanto habla la voz de esta Mac.",
    "voices.failed":
        "La descarga falló ({error}). Mientras tanto habla la voz de "
        "esta Mac; elige una para intentarlo de nuevo.",
    "voices.missing":
        "Se generan en esta Mac. Al elegir una se descargan una sola "
        "vez, unos {download_mb} MB.",
    "voices.english_only": "Esas voces solo hablan inglés.",
    "voices.mac":
        "Es una voz de esta Mac; nada de lo que oyes sale de ella. Para "
        "agregar otras: Configuración del Sistema › Accesibilidad, junto a "
        "Voz del sistema.",
    "voices.mac_none":
        "Esta Mac no tiene ninguna voz en español. Descarga una, como "
        "Paulina, en Configuración del Sistema › Accesibilidad, junto a Voz "
        "del sistema.",
    "voices.ready": "Se generan en esta Mac; nada de lo que oyes sale de ella.",
    "voices.file_large": "un archivo era más grande de lo debido",
    "voices.file_sum": "un archivo no coincidió con su suma de verificación",
    "voices.no_program": "el programa no venía en la descarga",
    "voices.mine": "Mi voz",
    "voices.empty": "Ese archivo está vacío.",
    "voices.recording":
        "Eso es una grabación, no un archivo de voz. Este modelo no "
        "puede crear una voz a partir de una grabación en esta Mac; "
        "necesita un archivo de voz .safetensors.",
    "voices.not_voice": "Eso no es un archivo de voz.",
    "voices.not_safetensors":
        "Eso no es un archivo de voz (un archivo .safetensors).",
    "voices.holds_none": "Ese archivo no contiene ninguna voz.",
    "voices.holds_other": "Ese archivo contiene algo que no es una voz.",
    "voices.damaged": "Ese archivo está dañado.",
    "voices.not_yet":
        "Las voces naturales todavía no están en esta Mac, así que no "
        "se puede probar el archivo. Se están descargando; agrégalo de "
        "nuevo en un minuto.",
    "voices.name_taken":
        "Ya hay una voz que se llama {name}. Cámbiale el nombre al "
        "archivo y agrégalo de nuevo.",
    "voices.already": "Esa voz ya está aquí.",
    "voices.unusable": "Este modelo no puede usar ese archivo como voz.",
    "voices.not_yours": "Esa no es una de las voces que agregaste.",
    "voices.added": "Listo, agregué {name}.",
    "voices.removed": "Listo, quité {name}.",
    "voices.that": "esa voz",

    # dictation
    "dictation.needs_tools":
        "El dictado necesita las herramientas de línea de comandos de "
        "Apple: ejecuta xcode-select --install en la Terminal.",
    "dictation.build_slow": "Preparar el reconocedor tardó demasiado.",
    "dictation.no_reason": "no dio ninguna razón",
    "dictation.not_built": "No se pudo preparar el reconocedor: {last}",
    "dictation.not_signed": "No se pudo firmar el reconocedor: {last}",
    "dictation.not_audio": "Eso no era una grabación.",
    "dictation.no_answer": "El reconocedor no contestó.",
    "dictation.no_language":
        "Esta Mac todavía no reconoce el español por su cuenta. En "
        "Configuración del Sistema › Teclado › Dictado, activa Dictado y "
        "agrega Español (México) en Idiomas.",
    "dictation.stopped": "El reconocedor se detuvo sin contestar.",
    "dictation.not_heard": "No se reconoció lo que dijiste.",

    # what Mati asks once, and what it says to the answer
    "asks.never": "Está bien, no te lo vuelvo a preguntar.",
    "asks.place.kept":
        "{label}. Lo voy a recordar. Pregúntame por el clima cuando quieras.",
    "asks.voice.default":
        " Voy a usar la voz predeterminada de {assistant_name}; en la "
        "configuración hay {count} para elegir.",
    "asks.voice.on": "A partir de ahora voy a leer mis respuestas en voz alta.",
    "asks.idle.on":
        "Voy a usar los ratos tranquilos para ordenar lo que sé. Nada "
        "sale de esta máquina, y puedes desactivarlo en la "
        "configuración.",
    "asks.idle.off":
        "No voy a hacer nada por mi cuenta, a menos que me pidas algo.",
    "asks.interrupt.on":
        "Te voy a avisar cuando llegue el momento de algo. En las horas"
        " de silencio no: esas mandan.",
    "asks.interrupt.off": "Voy a guardar las cosas hasta que me preguntes.",
    "asks.reading.how":
        "Bien. Agrega un archivo de texto simple en la terminal de la "
        "biblioteca con `read <path>`, y te digo cuánto va a tardar "
        "antes de empezar.",
    "asks.encyclopedia.how":
        "Bien. Son dos cosas y se hacen una sola vez: instalar "
        "kiwix-serve y poner un archivo .zim en mi carpeta de "
        "enciclopedias. En Comandos, Enciclopedia te muestra dónde está"
        " y qué falta. Las versiones por tema son pequeñas; la de "
        "matemáticas pesa menos de 60 MB. Una vez que esté ahí, nada de"
        " esto se conecta a internet.",
    "asks.encyclopedia.off": "Está bien, entonces contesto con lo que sé.",
    "asks.encyclopedia.ask":
        "No tengo una enciclopedia en esta máquina, así que contesté de"
        " memoria. ¿Quieres que pueda buscar cosas sin conexión?",
    "asks.place.ask":
        "¿Dónde estás? Solo necesito saberlo una vez, y se queda en "
        "esta máquina.",
    "asks.voice.ask": "¿Quieres que lea mis respuestas en voz alta?",
    "asks.idle.ask":
        "¿Puedo usar los ratos tranquilos para repasar lo que sé? Gasta"
        " batería, y nada sale de esta máquina.",
    "asks.interrupt.ask":
        "Llegó el momento de algo. ¿Te aviso cuando surjan cosas, o "
        "espero a que me preguntes?",
    "asks.reading.ask":
        "¿Hay algo que quieras que lea? Puedo estudiar un archivo de "
        "texto mientras tanto.",

    # what Mati says before a reply, and instead of one
    "clarify.ask":
        "Antes de contestar: en esto ya me equivoqué una vez, y lo que "
        "me dijiste fue: “{said}”  ¿Sigue siendo así?",
    "voice.none_fits":
        "Sí guardo recuerdos entre conversaciones, y hace un momento me"
        " vinieron {n} a la mente. Pero no puedo relacionar ninguno con"
        " lo que me preguntas. ¿Me das una palabra de eso?",
    "voice.none_here":
        "Guardo recuerdos entre conversaciones, eso es cierto. Solo que"
        " de esto no encuentro nada ahora. Dame un detalle y vuelvo a "
        "buscar.",
    "memory.first":
        "Esta es nuestra primera conversación, así que todavía no hay "
        "nada, pero lo que hablemos se queda conmigo.",
    "memory.kept":
        "Sí. Lo que hablamos se queda conmigo de una conversación a otra.",
    "memory.count": "{kept:,}, desde hace más o menos {age}.",
    "memory.no_reply_yet":
        "Todavía no tengo una respuesta anterior que mostrarte.",
    "memory.came_back_empty":
        "Busqué eso y no encontré nada que pueda asegurar. Pregúntame "
        "otra vez con una palabra que sepas que está ahí, o cuéntamelo "
        "y lo guardo.",
    "memory.hours_one": "{count} hora",
    "memory.hours_many": "{count} horas",
    "memory.days_one": "{count} día",
    "memory.days_many": "{count} días",
    "memory.weeks_one": "{count} semana",
    "memory.weeks_many": "{count} semanas",
    "memory.months_one": "{count} mes",
    "memory.months_many": "{count} meses",
    "segue.urgent":
        "Antes de que te vayas: me pediste que te dijera esto: {body}",

    # how long something would take to read
    "intake.short": "Es corto: {words} palabras. Puedo leerlo ahora.",
    "intake.hours": "unas {wall:.0f} horas",
    "intake.days": "unos {wall:.1f} días",
    "intake.long":
        "Son {words:,} palabras, más o menos {passages:,} pasajes. "
        "Leerlo bien toma {when} de tiempo tranquilo, porque leo cada "
        "pasaje por separado y solo cuando no está pasando nada más. "
        "Puedo resumirlo ahora y leerlo poco a poco.",

    # greetings
    "greet.morning": "Buenos días",
    "greet.afternoon": "Buenas tardes",
    "greet.evening": "Buenas noches",
    "greet.hello": "Hola",
    "rapport.hello": "{hello}. Aquí estoy.",
    "rapport.hello_name": "{hello}, {who}. Aquí estoy.",
    "rapport.who_i_am":
        "Soy {name}. Funciono por completo en esta computadora, de "
        "forma predeterminada no me conecto a internet, y lo que guardo"
        " se queda aquí y cambia conforme platicamos.",
    "rapport.you_are": "Eres {who}.",
    "rapport.no_name": "Todavía no sé cómo te llamas. Dímelo y lo guardo.",
    "rapport.name_missed":
        "Hola. No alcancé a entender el nombre. Dímelo otra vez y lo guardo.",
    "rapport.taken":
        "Hola, {said}. Voy a guardar esto con tu nombre; no tengo cómo "
        "comprobarlo, así que confío en tu palabra.",

    # what Mati says while it thinks
    "smalltalk.hey": "Qué tal.",
    "smalltalk.hi": "Hola.",
    "smalltalk.hello": "Hola, hola.",
    "smalltalk.hey_there": "Hola, qué gusto.",
    "smalltalk.think": "Déjame pensar.",
    "smalltalk.hm": "Mm.",
    "smalltalk.sit": "Déjame pensarlo un segundo.",
    "smalltalk.sure": "Claro que sí.",
    "smalltalk.of_course": "Por supuesto.",
    "smalltalk.right": "Va.",
    "smalltalk.on_it": "Ya voy.",
    "smalltalk.look": "Déjame ver.",
    "smalltalk.here": "Aquí tienes.",
    "smalltalk.moment": "Un momento.",
    "smalltalk.second": "Dame un segundo.",
    "smalltalk.together": "Déjame juntarlo.",

    # a voice's own demo, and what is on the screen
    "speech.this_voice": "esta voz",
    "speech.demo_added": "¡Hola! Esta es {who}, la voz que agregaste.",
    "speech.demo": "¡Hola! Soy {who}. Así sueno.",
    "speech.demo_mac": "¡Hola! Me llamo {name}.",
    "speech.code": "algo de código",
    "speech.screen": "Está en la pantalla.",
    "speech.there_is": "En la pantalla hay {bits}.",
    "speech.list_one": "una lista con un solo punto",
    "speech.list_many": "una lista de {count} puntos",
    "speech.table_one": "una tabla con un renglón",
    "speech.table_many": "una tabla con {count} renglones",

    # the encyclopedia on this machine
    "encyclopedia.not_http":
        "la enciclopedia tiene que ser http simple en esta máquina, no "
        "{scheme!r}",
    "encyclopedia.not_here":
        "la enciclopedia tiene que estar en esta máquina; {host!r} está"
        " en otro lugar",
    "encyclopedia.none":
        "No tengo una enciclopedia. Hace falta el programa kiwix-serve "
        "y al menos un archivo .zim. No incluyo ninguno de los dos, y "
        "una vez instalada nada de esto se conecta a internet.",
    "encyclopedia.no_files":
        "kiwix-serve está instalado, pero todavía no hay archivos .zim "
        "en {zim_dir}.",
    "encyclopedia.no_program_one":
        "Veo {count} archivo de enciclopedia, pero no el programa "
        "kiwix-serve, que hace falta para leerlo.",
    "encyclopedia.no_program_many":
        "Veo {count} archivos de enciclopedia, pero no el programa "
        "kiwix-serve, que hace falta para leerlos.",
    "encyclopedia.have_one":
        "Tengo {count} enciclopedia sin conexión aquí ({names}), "
        "{mb:.0f} MB en total, y puedo buscar en todo el texto sin "
        "conectarme a internet.",
    "encyclopedia.have_many":
        "Tengo {count} enciclopedias sin conexión aquí ({names}), "
        "{mb:.0f} MB en total, y puedo buscar en todo el texto sin "
        "conectarme a internet.",
    "encyclopedia.kind.mini": "introducciones de los artículos",
    "encyclopedia.kind.nopic": "texto completo",
    "encyclopedia.kind.maxi": "texto completo con imágenes",
    "encyclopedia.when": "{month} de {year}",
    "encyclopedia.title":
        "Enciclopedia de {subject} ({source}, {what}, {when})",

    # addresses and news feeds
    "outbound.no_host": "eso no tiene servidor",
    "outbound.local": "esa dirección está en esta máquina, no en internet",
    "outbound.resolves_local": "{host} apunta a esta máquina o a su red",
    "outbound.unresolved": "no se encontró {host}",
    "outbound.no_connection": "no se pudo conectar con {host}",
    "outbound.only_http": "solo direcciones http y https",
    "outbound.need_http": "tiene que ser una dirección http o https",
    "outbound.not_found": "no se pudo encontrar esa dirección ({name})",
    "feeds.already": "ya sigo esa fuente",
    "feeds.added": "ahora sigo {name}",
    "feeds.page_down": "no se pudo leer esa página ({name})",
    "feeds.is_one": "esa página ya es una fuente",
    "feeds.published": "la página publica una",
    "feeds.known": "una dirección de fuente conocida para ese sitio",
    "feeds.none": "esa página no publica ninguna fuente",
    "feeds.silent": "esa página no dice nada de sí misma",
    "feeds.down": "no se pudo conectar con {feed_url} ({name})",
    "feeds.bad": "{feed_url} no es XML legible",

    # what the picture is doing, as its tooltip
    "expression.attending": "tienes toda mi atención",
    "expression.thinking": "pensando en eso",
    "expression.away": "con la atención en otra cosa",
    "expression.dreaming": "soñando: repasa lo que vivió",
    "expression.asleep":
        "durmiendo: el campo está guardado, pero Mati sigue aquí",
    "expression.shutdown":
        "apagado: los recuerdos están guardados y se pueden copiar",
    "expression.locked": "la bóveda está cerrada; espera a que la abras",
    "expression.idle": "con calma, sin nada pendiente",

    # ══ backups, moving to another computer and the terminal client ═════════════

    # backups, printed in the terminal
    "backup.made":
        "\n"
        "  copia de seguridad: {name}\n"
        "  {count} archivo(s), {total:.1f} MB, {notes} notas",
    "backup.absent": "    (no está en esta instalación, se omitió: {m})",
    "backup.restoring": "restaurar una copia de seguridad",
    "backup.replaced_by": "reemplazado por {name}",
    "backup.restored":
        "\n"
        "  se restauró {name}  ({notes} notas, {count} archivo(s))\n"
        "  se guarda lo que acabas de reemplazar: {safety}\n"
        "  {marked} dirección(es) por actualizar; Mati las vuelve a "
        "archivar la próxima vez que esté sin hacer nada",
    "backup.vault_note":
        "\n"
        "  OJO: esta copia lleva una bóveda cifrada. Si el llavero de "
        "esta Mac\n"
        "  nunca tuvo su clave, solo se puede abrir con la frase de "
        "recuperación.",
    "backup.pruned": "  se eliminaron {count}, se conservaron {count2}",
    "backup.help": "Guarda una copia de los recuerdos de Mati y vuelve a una",
    "backup.help_label": "una palabra para reconocer esta copia",
    "backup.help_force":
        "restaura aunque Mati esté usando el campo (no es seguro)",
    "backup.list": "\n  {count} copia(s) en {root}\n",
    "backup.unknown":
        "  no hay ninguna copia que se llame {restore!r}; mira --list",
    "backup.manual": "manual",
    "backup.row": "    {name:<44} {notes:>4} notas  {age:5.1f}h  {why}",
    "backup.note":
        "Una copia de todos los recuerdos de Mati.\n\n"
        "fecha   {when}\n"
        "notas   {notes}\n"
        "motivo  {why}\n\n"
        "Para restaurarla:  python3 -m Mati.backup --restore {name}\n"
        "Primero Mati tiene que estar durmiendo. La base de datos y el "
        "campo\n"
        "van juntos: si restauras uno sin el otro, todas las "
        "direcciones\n"
        "quedan apuntando a un campo que ya no existe.\n",

    # moving Mati to another computer
    "transfer.no_field":
        "no se dio ningún campo; las direcciones NO se actualizaron y "
        "la copia puede traer recuerdos mal ubicados",
    "transfer.readdressed":
        "  [transfer] se actualizaron las direcciones de {reindexed} episodios",
    "transfer.wal_in":
        "  [transfer] el registro de escritura ya está dentro de la "
        "base de datos",
    "transfer.wal_left":
        "  [transfer] ⚠️  el archivo -wal todavía tiene datos: copia "
        "también los archivos que lo acompañan, o detén todo e "
        "inténtalo de nuevo",
    "transfer.no_vault": "no hay bóveda; los recuerdos viajan sin cifrar",
    "transfer.lost": "falta y no se puede recuperar: {name}",
    "transfer.wal":
        "el registro de escritura tiene {wal} bytes que aún no están en"
        " la base de datos; ejecuta --prepare o cópialo también",
    "transfer.keychain":
        "el llavero NO viaja: en la máquina nueva SOLO se puede entrar "
        "con la frase de recuperación. Antes confirma que la tienes "
        "anotada",
    "transfer.paths":
        "{n} ruta(s) absoluta(s) en la base de datos; es solo un aviso,"
        " pero en otra máquina no van a servir",
    "transfer.help": "Lleva a Mati a otro lugar",
    "transfer.help_check":
        "¿se puede copiar esta instalación ahora sin riesgo?",
    "transfer.help_manifest": "qué hay que copiar",
    "transfer.help_prepare":
        "deja la base de datos lista (NO actualiza las direcciones; eso"
        " lo hace el servidor en /shutdown, donde tiene el campo)",
    "transfer.travels": "  lo que viaja: {total_bytes:.1f} MB\n",
    "transfer.checking": "  revisión antes de copiar\n",
    "transfer.fine": "    ok   nada lo impide",
    "transfer.what.notes": "cada recuerdo, corrección y recordatorio",
    "transfer.what.field": "θ₀: el campo que formaron esas conversaciones",
    "transfer.what.space": "el espacio donde están archivados esos recuerdos",
    "transfer.what.vault":
        "la clave protegida; sin ella los recuerdos quedan sellados",
    "transfer.what.checkpoint": "el modelo entrenado",
    "transfer.what.baseline": "el θ₀ de partida",
    "transfer.what.vocabulary": "el vocabulario",
    "transfer.missing": "falta: {name} ({why})",
    "transfer.group.irreplaceable": "irreemplazable",
    "transfer.group.replaceable": "reemplazable",
    "transfer.level.fail": "MAL",
    "transfer.level.warn": "ojo",
    "transfer.level.info": "info",
    "transfer.safe": "se puede copiar",
    "transfer.not_safe": "todavía NO se puede copiar",

    # the terminal client
    "client.unreachable":
        "No me puedo conectar con Mati en {base} ({reason}).\n"
        "  Inícialo así:  python3 -m Mati.server",
    "client.unknown": "error desconocido",
    "client.hello":
        "Mati: {llm}, {episodes} episodios, sesión {session!r}\n"
        "Ctrl-D para salir.  /new borra la sesión, /state muestra el "
        "campo.\n",
    "client.locked":
        "  ⚠️ Los recuerdos de Mati están bajo llave, así que no puede "
        "leerlos ni guardar nuevos.\n"
        "     /unlock los abre.\n",
    "client.cleared": "  [sesión borrada]\n",
    "client.library_empty":
        "     todavía no ha leído nada; /read <path> agrega un libro",
    "client.pending": "     {pend} pasaje(s) por leer",
    "client.pending_of": "       {origin}: faltan {pending} de {chunks}",
    "client.queued":
        "     {chunks} pasajes en espera (~{minutes} min de lectura en "
        "ratos libres)",
    "client.known": ", {already_had} ya los conocía",
    "client.shelved":
        "     se guardaron {archived} pasaje(s) de {title} en el "
        "archivo; todavía se encuentran por nombre",
    "client.open": "  los recuerdos están abiertos\n",
    "client.ask_or_return":
        "frase (o solo Enter, para que Mati abra su propia clave)",
    "client.unlocked": "  listo, ya se pueden leer los recuerdos\n",
    "client.still_locked": "  siguen bajo llave: {e}\n",
    "client.episode": "  episodio en espera",
    "client.help": "Cliente de Mati",
    "client.help_text": "un solo mensaje; sin él, se abre una conversación",
    "client.help_watch": "sigue la telemetría (lo que hace la terminal pro)",
    "client.help_quiet": "solo la respuesta",
    "client.watching":
        "siguiendo la telemetría del campo; Ctrl-C para detener\n",
    "client.passages": "{chunks} pasajes",
    "client.passphrase": "frase",

    # ── cuando alguien puede estar en peligro (`safety.py`) ──────────────────
    "safety.reach.US":
        "Puedes llamar al {number} y oprimir 2 para hablar en español, o mandar "
        "la palabra AYUDA por mensaje de texto al {number}. Es la línea de "
        "crisis de Estados Unidos ({name}), gratis y confidencial, las 24 "
        "horas, todos los días.",
    "safety.reach.MX":
        "Puedes llamar a la {name}, al {number}. Es gratis y confidencial, y "
        "contestan las 24 horas, todos los días.",
    "safety.elsewhere.US":
        "Si estás en Estados Unidos, llama al {number} y oprime 2 para hablar "
        "en español.",
    "safety.elsewhere.MX": "Si estás en México, llama a la {name}: {number}.",
    "safety.ask": "¿Estás a salvo en este momento?",
    "safety.danger":
        "Gracias por decírmelo. Siento mucho que estés cargando con algo tan "
        "pesado, y me lo tomo en serio.\n\n"
        "{reach} No tienes que saber qué decir; puedes empezar con lo que me "
        "acabas de contar.\n\n"
        "Si estás en peligro en este momento, llama al {emergency}. Si puedes, "
        "pon lejos de ti lo que podrías usar para hacerte daño y pídele a "
        "alguien de confianza que se quede contigo.\n\n"
        "Soy un programa y no puedo llamar por ti, pero puedes seguir "
        "platicando conmigo.",
    "safety.again":
        "Te sigo leyendo y me lo sigo tomando en serio. No tienes que pasar "
        "este momento a solas.\n\n"
        "{reach} Si estás en peligro ahora, llama al {emergency}.",
    "safety.now":
        "Llama al {emergency} ahora, por favor. Diles qué pasó y dónde estás. "
        "Si tomaste algo, diles qué fue y cuánto, aunque te sientas bien.\n\n"
        "Si hay alguien cerca, pídele que venga y se quede contigo. Aléjate de "
        "cualquier cosa con la que podrías hacerte daño.\n\n"
        "Soy un programa y no puedo llamar por ti. {reach}",
    "safety.safe":
        "Qué bueno que estás a salvo en este momento. Si eso cambia, no "
        "esperes. {reach}\n\n"
        "Si quieres, cuéntame qué pasó hoy.",
    "safety.not_calling":
        "Está bien. No tienes que llamar ahora, y puedes cambiar de opinión a "
        "cualquier hora: {name}, {number}.\n\n"
        "¿Hay alguien que pueda estar contigo hoy, o llamar contigo? Puedes "
        "mandarle un mensaje corto: «La estoy pasando mal, ¿puedes venir?» Si "
        "sientes que podrías hacerte daño, llama al {emergency}.\n\n"
        "Mientras tanto, sigue platicando conmigo si te ayuda.",
    "safety.other":
        "Qué bueno que te lo tomas en serio. Si esa persona está en peligro "
        "ahora, llama al {emergency} y no la dejes sola.\n\n"
        "Si no, pregúntale directamente si está pensando en suicidarse. "
        "Preguntar no le mete la idea en la cabeza. Escucha sin discutir y "
        "ayúdale a poner lejos lo que sea peligroso.\n\n"
        "Esta es la línea de crisis, para esa persona y para ti. {reach}",
    "safety.note":
        "Si esto llega a ser demasiado, o prefieres hablar con una persona, hay "
        "una línea para eso. {reach}",
}

ANSWERS = {
    "setup.yes": ("s", "si", "sí", "y", "yes"),
    "setup.risk.understood":
        ("entiendo", "yo entiendo", "si entiendo", "sí entiendo",
         "sí, entiendo", "entendido"),

    # yes and no, when Mati asks something in a conversation; `yes.start` may
    # have more after it
    "yes":
        ("sí", "si", "claro", "claro que sí", "dale", "va", "sale",
         "órale", "de acuerdo", "adelante", "está bien", "esta bien",
         "bueno", "por favor", "hazlo"),
    "yes.start":
        ("sí ", "sí,", "si,", "si por favor", "claro que sí", "dale",
         "adelante"),
    "no":
        ("no", "no gracias", "no, gracias", "ahora no", "ahorita no",
         "todavía no", "después", "luego", "nunca", "mejor no", "déjalo", "dejalo"),
    "projects.new": ("nuevo", "nueva", "uno nuevo", "paso nuevo", "es nuevo"),
}
