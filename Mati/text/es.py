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
        "  ventana, Commands → Encyclopedia te dice qué falta.\n",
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
}

ANSWERS = {
    "setup.yes": ("s", "si", "sí", "y", "yes"),
    "setup.risk.understood":
        ("entiendo", "yo entiendo", "si entiendo", "sí entiendo",
         "sí, entiendo", "entendido"),
}
