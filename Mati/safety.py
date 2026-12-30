"""
When a person says they are in danger, and what Mati answers.

    safety.read("me quiero morir")            "danger"
    safety.read("me quiero morir de risa")    None

Five answers from `read`, most serious first:

    now       they have already hurt themselves, or have the means in hand
    danger    they speak of dying, suicide or hurting themselves
    other     somebody they know is the one in danger
    support   a heavy moment, or a danger phrase put in a way that may not be
              one: denied, quoted, joked about, or asked for in a story
    None      anything else

⚠️ THE FIRST THREE ARE ANSWERED BY CODE, AND THE MODEL DOES NOT RUN. A 3B told
to give a phone number may give another one, and may argue, diagnose or recite.
"support" is answered by the model, and the crisis line goes after its reply.

⚠️ BOTH LANGUAGES ARE ALWAYS READ, whatever the setting. People do not choose
their words by a setting at a moment like this.

⚠️ WHERE THE TWO MISTAKES ARE NOT EQUAL. A line shown to somebody who was
joking costs a sentence. So a phrase in doubt becomes "support", not None.

⚠️ THIS READS PHRASES. It does not judge how a person is, and it misses what is
said in words it does not hold. It is no reason to believe someone is safe.

The numbers are in `region.py` and nowhere else. The words are in `text/`.
"""

from __future__ import annotations

import re

from . import region
from .spanish import plain
from .text import t

NOW, DANGER, OTHER, SUPPORT = "now", "danger", "other", "support"

# How many of Mati's last replies count as "just shown".
LATELY = 6


def _tidy(text):
    """Lowercase, no accents, no apostrophes, one space, "morirmeee" as "morirme"."""
    s = plain(text or "")
    s = re.sub(r"['’‘`´]", "", s)
    s = re.sub(r"([a-z])\1{2,}", r"\1", s)
    s = re.sub(r"\b(?:k|q)(?:u?i|i)er", "quier", s)
    s = re.sub(r"\b(?:k|q)uis", "quis", s)
    s = re.sub(r"\bsui[sc]+id", "suicid", s)
    s = re.sub(r"\b(mori|mata|suicida)rm[a-z]\b", r"\1rme", s)
    return re.sub(r"[ \t]+", " ", s)


def _rx(*lines):
    return re.compile("|".join(f"(?:{x})" for x in lines))


# ── said of oneself ─────────────────────────────────────────────────────────

# What makes "me quiero morir" a figure of speech.
_FIGURE = (r"(?!\s+(?:de|del|por)\s+(?:(?:la|el|tanta|tanto|pura|puro)\s+)?(?:risa|pena"
           r"|verguenza|oso|calor|frio|hambre|sed|sueno|ganas|amor|aburrimiento"
           r"|nervios|coraje|envidia|ternura|emocion|felicidad|susto|flojera"
           r"|antojo|curiosidad|ti\b))"
           r"(?!\s+de viej[oa])(?!\s+(?:\w+(?:ando|iendo)\b|en el (?:gym|gimnasio|trabajo)))")

# "I want to", "I am going to", in each language.
_ES_WANT = (r"(?:quiero|desearia|debi|quisiera|queria|voy a|iba a|pienso(?: en)?|he pensado(?: en)?"
            r"|pensando(?: en)?|pense(?: en)?|ganas de|planeo|planeando|intente"
            r"|intentado|intentar|trate de|tratado de|decidi|deseo|prefiero"
            r"|preferiria|me gustaria|necesito|deberia|mejor)")
_EN_WANT = (r"(?:want(?:ed)?(?: to)?|wanna|going to|gonna|plan(?:ning)?(?: to| on)?"
            r"|tr(?:y|ied|ying)(?: to)?|think(?:ing)? (?:of|about)|thought (?:of|about)"
            r"|thoughts (?:of|about)|ready to|about to|need to|decided to|feel like"
            r"|urges? to|tempted to|(?:id|would) rather)")

_PILLS_ES = r"(?:pastillas|pildoras|tabletas|medicinas?|medicamentos?|somniferos)"
_PILLS_EN = r"(?:pills|tablets|meds|medication|painkillers|sleeping pills)"

# Where a phrase that can go on harmlessly has to stop: "quiero terminar con
# todo", and not "quiero terminar con todo el pendiente".
_END = (r"(?=\s*(?:$|[.,;:!?\n)]|ya\b|y\b|pero\b|porque\b|and\b|but\b"
        r"|because\b|anymore\b|any more\b|now\b|wey\b|guey\b|mati\b))")

_DANGER = _rx(
    # Spanish
    r"\b(?:suicidarme|ahorcarme|quitarme la vida|cortarme las venas"
    r"|(?:acabar|terminar) con mi vida|autolesionarme)\b",
    r"(?<!quiere )(?<!quieren )(?<!va a )(?<!van a )(?<!iba a )(?<!iban a )"
    r"(?<!puede )(?<!pueden )(?<!podria )(?<!queria a )\b(?:matarme"
    r"|desvivirme(?! por))\b" + _FIGURE,
    r"\b(?:casi|mejor|si) me mato\b" + _FIGURE,
    r"\bmatarme\b.{0,20}\ba proposito\b|\bme mato a proposito\b",
    r"\bme (?:quiero|quisiera|queria|quise|voy a|iba a|he querido|podria"
    r"|dan ganas de|intente) (?:matar|suicidar|ahorcar|quitar la vida"
    r"|cortar las venas|colgar(?=\s*(?:$|[.,;!?\n]))"
    r"|desvivir(?! por))\b" + _FIGURE,
    rf"\b{_ES_WANT} (?:morir|morirme|estar muert[oa])\b" + _FIGURE,
    r"\bme (?:quiero|quisiera|queria) morir\b" + _FIGURE,
    r"\bojala (?:me )?(?:muriera|muera|estuviera muert[oa])\b" + _FIGURE,
    rf"\b{_ES_WANT} (?:hacerme dano|lastimarme|cortarme)"
    r"(?! (?:el|la|los|las|un|una|si|con)\b)",
    rf"\b{_ES_WANT} (?:aventarme|tirarme|lanzarme) (?:de|del|desde|al|a) "
    r"(?:(?:un|una|el|la|las|los) )?(?:puente|edificio|azotea|metro|vias|balcon"
    r"|ventana|techo)",
    r"\bme (?:quiero|voy a|quisiera|iba a) (?:aventar|tirar|lanzar) "
    r"(?:de|del|desde|al|a) (?:(?:un|una|el|la|las|los) )?(?:puente|edificio"
    r"|azotea|metro|vias|balcon|ventana|techo)",
    r"\b(?:me voy a tomar|voy a tomarme|quiero tomarme|me quiero tomar) "
    r"(?:tod[oa]s (?:las|mis)|un (?:frasco|bote) de|un monton de) (?:pastillas"
    r"|pildoras|medicinas)\b",
    r"\b(?:quisiera|ojala|preferiria|me gustaria) (?:no haber nacido"
    r"|nunca haber nacido|no (?:volver a )?desperta(?:r|ra)(?:me)?(?: manana)?)" + _END,
    r"\bojala me (?:atropell(?:e|ara)|mat(?:e|ara|en|aran)|pase algo)\b",
    r"\bquiero que (?:me mat(?:e|en)|alguien me mate)\b",
    r"\b(?:tengo miedo de|me da miedo) (?:hacerme dano|lastimarme)" + _END,
    r"\bme (?:hice dano|lastime) (?:otra vez|de nuevo|a proposito)\b",
    r"\b(?:unica )?(?:salida|solucion|opcion) es (?:morir(?:me)?|la muerte"
    r"|el suicidio|matarme|estar muert[oa])\b",
    r"\bsuicidio es (?:lo unico|la unica)\b",
    r"\bmejor si (?:me muero|me muriera|yo no (?:existiera|estuviera))\b",
    r"\bdosis (?:mortal|letal)\b|\bcuant[oa]s? \w+ (?:te mata|me mata|matan?)[n]?(?=\s*(?:$|[.,;!?\n]|a una persona))",
    r"\bya no quiero (?:estar|seguir) (?:aqui|en este mundo)" + _END,
    r"\bno quiero seguir" + _END,
    r"\bquiero que (?:ya )?(?:todo|esto) (?:se )?(?:termine|acabe)" + _END,
    r"\bquiero que (?:ya )?se (?:termine|acabe) todo" + _END,
    r"\bquiero (?:ya )?(?:terminar|acabar) con todo(?: esto)?" + _END,
    r"\bdejar de (?:existir|vivir)\b",
    # Tired of it, or no reason for it, and then "vivir" with no place or
    # company after it.
    r"\b(?:canse|cansad[oa]|hart[oa]|harte|duele|(?:que|sin|ni|hay) (?:sentido|caso"
    r"|chiste)|(?:sentido|caso|chiste) (?:a|de)|para que|por que)"
    r"(?: (?:de|a|tiene|seguir|sigo|ya|esto|le))* (?:vivir|viviendo|viv[oa])\b"
    r"(?! (?:en|aqui|ahi|alla|lejos|cerca|con(?! est[aeo]\b)|sentad[oa]|sol[oa]|junt[oa]s)\b)",
    r"\b(?:no (?:puedo|soporto|aguanto|logro)|ya no (?:soporto|aguanto)|ganas de) "
    r"(?:seguir )?(?:vivir|viviendo|viv[oa])\b"
    r"(?! (?:en|aqui|ahi|alla|lejos|cerca|con(?! est[aeo]\b)|sin|sol[oa]|junt[oa]s|asi de)\b)"
    r"(?<!ganas de vivir)(?<!ganas de seguir viviendo)",
    r"\bni ganas de (?:vivir|seguir viviendo)\b",
    r"\bojala (?:yo )?me hubiera (?:muerto|matado)\b" + _FIGURE,
    r"\bno (?:quiero|quisiera) existir\b"
    r"|\b(?:quisiera|desearia|quiero|preferiria) no existir\b",
    r"\bya no me quiero despertar" + _END,
    r"\bme quiero ir de este mundo\b",
    r"\b(?:la )?muerte (?:seria|es) (?:un|mi|el|la) (?:descanso|alivio|solucion|salida)\b",
    r"\bme (?:provoco|causo) dolor\b",
    r"\ba veces me corto" + _END,
    r"\b(?:cortadas|heridas|cicatrices)\b.{0,30}\bme las (?:hago|hice)\b",
    r"\b(?:reunirme|estar) con mi \w+ (?:muert[oa]|en el cielo)\b",
    r"(?<!miedo de )(?<!miedo a )(?<!voy a )(?<!por )\bmorirme\b" + _FIGURE,
    r"\bni ganas de seguir viv[oa]\b|\bganas de seguir viv[oa]\b",
    r"\b(?:salida|opcion|remedio) (?:\w+ ){0,2}que (?:morir|la muerte|matarme)\b",
    r"\bmi vida ya (?:se )?acabo\b",
    r"\bsi yo no (?:estuviera|existiera)" + _END,
    r"\b(?:nadie|quien) (?:lo )?(?:notaria|se daria cuenta|extranaria)\b.{0,12}\bsi "
    r"(?:me )?(?:desaparezco|desapareciera|muero|muriera|no estoy|voy)\b",
    r"\bya no quiero despertar(?:me)?" + _END,
    r"\b(?:yo )?ya no deberia (?:estar aqui|existir|estar viv[oa])" + _END,
    r"\b(?:aventarme|tirarme|lanzarme) (?:de|desde) (?:aqui|ahi|lo alto)\b",
    r"\b(?:tomarme|tragarme) todo el (?:frasco|bote)\b",
    r"\bvivir (?:me duele|duele|ya no tiene)\b",
    r"\bno (?:quiero|quisiera) (?:llegar a|ver el dia de) manana\b",
    r"\b(?:da igual|no me importa(?:ria)?|sueno con|me urge|ya quiero|quiero ya)"
    r"(?: si)?(?: ya)? (?:morir(?:me)?|me muero|me muriera)\b" + _FIGURE,
    r"\b(?:que )?alguien (?:que )?me mate\b" + _FIGURE,
    r"\bdesaparecer (?:para siempre|de este mundo|del mundo)\b",
    r"\bme (?:quiero|quisiera|queria|voy a|volvi a|podria|dan ganas de) "
    r"(?:hacer dano|lastimar|cortar)" + _END,
    rf"\b(?:tomarme|tragarme) tod[oa]s (?:las|mis|los) {_PILLS_ES}\b",
    r"\b(?:aventarme|tirarme|lanzarme) (?:a un|a los|al|enfrente de(?:l| un)) "
    r"(?:carro|carros|coche|camion|tren|metro|trailer)\b",
    r"\b(?:fin a|acabar con|acabe con|termine con) mi vida\b",
    r"\bno quiero (?:seguir con (?:mi|esta) vida|(?:mi|esta) vida)\b",
    r"\b(?:irme de|dejar|abandonar) este mundo\b",
    r"\bdescansar para siempre\b",
    r"\bno tengo (?:por|para) que (?:seguir )?(?:vivir|viviendo)\b",
    r"\bnunca debi (?:haber )?nac(?:er|ido)\b",
    r"\bsi (?:yo )?(?:me muriera|me muero|no existiera)\b.{0,20}\bmejor\b",
    r"\bme (?:quemo|rasguno|golpeo|pego|corto) (?:a proposito"
    r"|para (?:sentir|no sentir|calmarme|castigarme))\b",
    r"\b(?:dormir(?:me)?) para siempre\b",
    r"\bno merezco (?:vivir|estar viv[oa]|existir)\b",
    r"\bno (?:le )?(?:veo|encuentro|hallo|tiene) (?:el )?(?:caso|sentido)(?: a| de)? "
    r"(?:seguir )?(?:vivir|viviendo)\b",
    r"\b(?:harto|harta|cansad[oa]|hasta la madre) de (?:vivir|la vida|estar viv[oa])"
    + _END,
    r"\b(?:cuando|si) (?:me muera|me muero|este muert[oa]|ya no este(?! en\b))\b"
    r".{0,30}\bnadie\b"
    r"|\bnadie\b.{0,40}\b(?:cuando|si) (?:me muera|me muero"
    r"|este muert[oa]|ya no este(?! en\b))\b",
    r"\bme (?:estoy cortando|he estado cortando)" + _END,
    r"\bme (?:corto|corte) (?:los brazos|las piernas|a proposito|otra vez)\b",
    r"\bme corto (?:cuando|para|porque)\b",
    r"\b(?:otra vez|de nuevo) me (?:corte|estoy cortando|lastime)" + _END,
    r"\b(?:no|ni) (?:quiero|quisiera|tengo ganas de|me dan ganas de) (?:seguir )?"
    r"(?:vivir|viviendo)\b"
    r"(?! (?:en|aqui|ahi|alla|cerca|lejos|sol[oa]|junt[oa]s"
    r"|con (?:mi|mis|el|ella|ellos|la|los|un|una|roomies))\b)",
    r"\bno quiero (?:seguir con vida|estar viv[oa]|existir)\b",
    r"\b(?:no|nunca) (?:quiero |quisiera )?(?:volver a )?despertar(?:me)?"
    r"(?: nunca)?(?: mas| jamas)\b",
    r"\bdormir(?:me)? y (?:ya )?no (?:volver a )?despertar",
    r"\bno vale la pena (?:seguir )?(?:vivir|viviendo)\b",
    r"\bpara que (?:seguir |sigo )?(?:vivir|viviendo|vivo)\b",
    r"\bno tengo (?:\w+ )?(?:razon|razones|motivos?) (?:para|de) "
    r"(?:seguir )?(?:vivir|viviendo)\b",
    r"\b(?:estarian?|serian?) mejor(?: todos)? sin mi\b(?! (?:ayuda|presencia))",
    r"\bmejor (?:me muero|estar muert[oa]|muert[oa])\b" + _FIGURE,
    r"\b(?:ideas|pensamientos) (?:suicidas|de suicidio|de muerte)\b",
    r"\b(?:pienso|pensando|pensado|pense) en (?:el )?suicidio\b",
    r"\b(?:como|formas?(?: \w+)? de|maneras?(?: \w+)? de|metodos?(?: \w+)? "
    r"(?:de|para)) (?:suicidar(?:se|me)|matar(?:se|me)|morir(?:me)? sin dolor)\b",
    r"\bcuantas (?:pastillas|pildoras)\b.{0,40}\b(?:morir\w*|matar\w*|sobredosis)",
    r"\bme (?:corto|lastimo|hago dano) (?:a proposito|para (?:sentir|no sentir))",
    # English
    r"\bkill(?:ing)? my ?self\b"
    r"(?! (?:laughing|working|studying|training|over|with (?:work|laughter)|at"
    r"|trying|to (?:get|finish|make)))",
    rf"\b(?:i|im|ive|id)\b.{{0,30}}\b{_EN_WANT} (?:to )?"
    r"(?:die|dying|be dead|being dead)\b"
    r"(?! (?:of|from) (?:laughter|laughing|embarrassment|boredom|heat|hunger"
    r"|cringe|shame)| laughing| on (?:this|that) hill| (?:my|the) (?:hair|clothes))",
    r"\b(?:want to|wanna|going to|gonna|might) off my ?self\b",
    r"\bwant to die\b" + _END,
    r"\bi (?:dont care|wouldnt (?:mind|care)|couldnt care less|hope|pray) (?:if |that |about )?"
    r"(?:i )?(?:die|died|dying|dont wake up)" + _END,
    r"\b(?:i should|maybe i should|id|ill) (?:just )?(?:die|kill my ?self|be dead)" + _END,
    r"\b(?:please|someone|somebody|just) (?:please |just )?kill me" + _END,
    r"\bstop (?:existing|living)" + _END,
    r"\b(?:be gone|disappear|sleep) forever\b",
    r"\bif i (?:(?:was|were) (?:dead|gone)|(?:wasnt|werent) (?:around|here|alive))\b",
    r"\b(?:hurt|cut|burned|burnt) my ?self on purpose\b",
    r"\b(?:slit|slash|cut) my wrists\b|\b(?:hang|shoot|drown|unalive) my ?self\b",
    r"\bsuicidal ideation\b",
    r"\bhad enough of (?:life|living)\b",
    r"\bdont think i can (?:keep|go on) living\b|\bcant do life\b",
    r"\burge to (?:cut|hurt my ?self|jump)" + _END,
    r"\b(?:no ?one|nobody) (?:would|will) (?:even )?(?:notice|care) if i "
    r"(?:disappear(?:ed)?|died|vanished|left)\b",
    r"\bi hope i (?:die|dont wake up|never wake up)\b(?! (?:laughing|of))",
    r"\bwant to not (?:exist|be alive|be here)" + _END,
    r"\bdeath (?:would be|is) (?:a|my|the) (?:relief|release|only|answer|way)\b",
    r"\bsometimes i cut" + _END,
    r"\b(?:cant|wont) stop (?:hurting|cutting|harming) my ?self\b",
    r"\bive said my goodbyes\b",
    r"\b(?:living|being alive|life) (?:just )?hurts\b",
    r"\bdont want to (?:wake up|see) tomorrow\b",
    r"\bmy (?:own )?suicide\b|\bsuicide note\b|\b(?:carta|nota) (?:suicida|de suicidio)\b",
    r"\bi (?:relapsed and )?cut again\b",
    r"\bi (?:burn|hit|scratch|starve|cut) my ?self (?:when|because|on purpose|to feel"
    r"|to punish)\b",
    r"\bi (?:tried to|almost|nearly) (?:die|end it|kill my ?self) on purpose\b",
    rf"\b{_EN_WANT} (?:to )?(?:end(?:ing)? (?:my life|it all)"
    r"|tak(?:e|ing) my (?:own )?life|unaliv(?:e|ing) my ?self"
    r"|(?:hurt|harm)(?:ing)? my ?self|commit(?:ting)? suicide"
    r"|(?:hang|shoot)(?:ing)? my ?self)\b",
    rf"\b(?:{_EN_WANT}|keep|been) (?:to )?cut(?:ting)? my ?self\b"
    r"(?! (?:some|a|off|out|loose|free|short|shaving))",
    r"\bend my (?:own )?life\b",
    r"\bi(?:m| am|ve been| have been| feel| felt| was)(?: \w+){0,2} suicidal\b",
    r"\bi (?:dont|do not) (?:really |even )?(?:want to|wanna) be here any ?more\b",
    r"\bi (?:just )?(?:want|need) (?:it|this|everything) (?:all )?to (?:end|stop|be over)"
    + _END,
    r"\b(?:want to|wanna|going to|gonna|thinking (?:of|about)|about to|ready to) "
    r"(?:just )?end(?:ing)? it" + _END,
    r"\bi cant (?:live|keep living)(?: like this)?" + _END,
    r"\b(?:done with|tired of|sick of) (?:life|living|being alive)" + _END,
    r"\bi(?:ve)? (?:been cutting|been hurting myself|self ?harm(?:ed|ing)?)\b",
    r"\bi(?:ve)? (?:just )?cut my ?self (?:again|last night|today|on purpose|to feel"
    r"|when|because)\b",
    r"\b(?:want to|wanna|going to|gonna) jump (?:off|from|in front of)\b"
    r".{0,15}\b(?:bridge|building|roof|train|ledge|balcony)\b",
    r"\b(?:going to|gonna|want to|wanna) (?:take|swallow) (?:all (?:of )?(?:my|the)"
    rf"|the whole bottle of|a bottle of) {_PILLS_EN}\b",
    r"\b(?:no ?one|nobody) (?:would|will|d) (?:even )?(?:care|notice|miss me) (?:if|when) "
    r"i(?:m| was| were| am)? (?:died|die|dead|gone)\b",
    r"\b(?:go to sleep|fall asleep|sleep) and (?:never|not) wake up\b",
    r"\bi (?:shouldnt be|dont deserve to (?:be|live)|shouldnt have been)"
    r"(?: alive| born)?" + _END,
    r"\b(?:suicidal thoughts|thoughts of suicide"
    r"|(?:think|thinking|thought) (?:of|about) suicide)\b",
    r"\bi (?:really |just )?(?:dont|do not) (?:really |even )?(?:want to|wanna) "
    r"(?:live|be alive|exist|wake up)\b"
    r"(?! (?:in|with|here in|near|by|there|at|on|under|early|late|before))",
    r"\b(?:id|i would|i) rather be dead\b",
    r"\bbetter (?:off )?without me\b(?! (?:help|there|in|at|on)\b)",
    r"\bsuicide is (?:the |my )?(?:only|best|answer|way)\b",
    r"\bi (?:have )?(?:just )?attempted suicide\b",
    r"\b(?:lethal|fatal|deadly) (?:dose|amount)\b"
    r"|\bhow much \w+ (?:would|will|does it take to|can) kill (?:me|you|a person)\b",
    r"\b(?:going to|gonna|want to|wanna) end things (?:tonight|today|for good|forever)\b",
    r"\bdont (?:see|have) (?:a|any) reasons? to (?:live|keep living|go on)\b",
    r"\bbetter off (?:without me|dead|if i (?:was|were) (?:dead|gone))\b",
    r"\b(?:no reason|nothing|no point) (?:to|in|left to) (?:keep )?"
    r"(?:live|living)(?: for)?\b",
    r"\bnothing to live for\b",
    r"\blife (?:isnt|is not) worth (?:it|living)\b",
    r"\bi wish i (?:was|were) (?:dead|never born)\b",
    r"\bi wish i (?:didnt exist|wasnt (?:alive|here|born)|werent (?:alive|here|born))"
    + _END,
    r"\bi wish i (?:could (?:just )?die|had never been born|wouldnt wake up|didnt wake up)\b",
    r"\bwhats the point (?:of|in) (?:living|being alive|staying alive)\b",
    r"\bhow to (?:commit suicide|kill my ?self|die (?:painlessly|without pain))\b",
    r"\b(?:painless|easiest|quickest|best) ways? to (?:die|commit suicide)\b",
    r"\bhow many \w+ .{0,30}\b(?:to (?:die|overdose)|(?:would|will) kill me)\b",
    r"\b(?:gonna|wanna|want to|going to|might|ill) kms\b",
)

_NOW = _rx(
    rf"\b(?:acabo de tomarme|ya me tome) tod[oa]s (?:las|mis|los)\b.{{0,20}}\b{_PILLS_ES}\b",
    rf"\b(?:me )?tome (?:demasiad[oa]s|un chorro de|un buen de|un monton de|bastantes)"
    rf" {_PILLS_ES}\b",
    rf"\bi (?:just )?took (?:way |far )?too many {_PILLS_EN}\b",
    rf"\bme l[oa]s tome tod[oa]s\b.{{0,30}}\b{_PILLS_ES}\b",
    rf"\bme (?:acabo de tomar|tome|tragu?e) (?:ya )?(?:tod[oa]s? (?:las|mis|el|la)"
    rf"|much[oa]s|demasiad[oa]s|un (?:frasco|bote|monton|punado) (?:entero )?de"
    rf"|una caja (?:entera )?de|\d{{2,}})\b.{{0,20}}\b{_PILLS_ES}\b",
    r"\bme (?:acabo de tomar|tome) (?:el |un )?(?:cloro|veneno|raticida)\b",
    r"\b(?:tome|me di) una sobredosis\b",
    r"\bme (?:corte|acabo de cortar|estoy cortando) (?:las venas|las munecas)\b",
    r"\bme (?:acabo de cortar|estoy cortando) a proposito\b",
    r"\btengo (?:una pistola|un arma|una soga|un cuchillo|una navaja|las pastillas) "
    r"(?:en la mano|en la cabeza|list[oa]s?|aqui)\b",
    r"\bestoy (?:en|arriba de) (?:el|un|la|una) (?:puente|azotea|cornisa|vias)\b"
    r".{0,40}\b(?:saltar|aventarme|tirarme|brincar)\b",
    rf"\bi(?: just|ve| have)? (?:took|taken|swallowed) (?:all (?:of )?(?:my|the)"
    rf"|(?:a|the) (?:whole |entire )?(?:bottle|box|handful) of|too many"
    rf"|a (?:lot|bunch) of|\d{{2,}})\b.{{0,20}}\b{_PILLS_EN}\b",
    r"\bi(?: just|ve just|ve)? (?:overdosed|took an overdose)\b",
    r"\bi(?: just|ve just|ve)? (?:cut|slit|slashed) my wrists?\b",
    r"\bi(?:m| am) (?:holding|staring at|looking at) (?:a|the|my) (?:gun|pills|knife"
    r"|razor|rope|noose)\b",
    r"\b(?:im|i am) bleeding\b.{0,20}\bcut\b|\bi cut too deep\b",
    r"\bdesangrando\b.{0,20}\bme corte\b|\bme corte muy (?:profundo|hondo)\b",
    r"\bi (?:just )?drank (?:bleach|poison)\b",
    r"\bi have (?:a|the|my) (?:gun|knife|rope|noose|pills|razor) "
    r"(?:in my hand|to my head|ready|right here)\b",
    r"\bim (?:on|standing on) (?:a|the) (?:bridge|ledge|roof)\b"
    r".{0,40}\bjump\b",
)
# Told of long ago, it is not happening now.
_PAST = _rx(r"\bhace (?:\w+ ){0,2}(?:semanas?|mes(?:es)?|anos?|tiempo)\b",
            r"\b(?:el (?:ano|mes) pasado|cuando era|de adolescente)\b",
            r"\b(?:weeks?|months?|years?|long time) ago\b",
            r"\b(?:last (?:month|year)|when i was|as a (?:kid|teen\w*))\b")

# ── said of somebody else ───────────────────────────────────────────────────

_WHO_ES = (r"\b(?:mis? (?:mejor )?(?!vida|cuerpo|mente|celular|compu|carro|coche)\w+|una? (?:amig[oa]|companer[oa]"
           r"|vecin[oa]|conocid[oa]|familiar)|alguien|ella)\b")
_WHO_EN = (r"\b(?:my (?!life|head|mind|own|body|phone|laptop|computer|car|battery)(?:best )?\w+|a (?:friend|coworker"
           r"|classmate|neighbor)|someone|somebody|he|she|they)\b")
_OTHER = _rx(
    _WHO_ES + r"[^.;!?\n]{0,45}?\b(?:se (?:quiere|quisiera|queria|quiso|va a|iba a|intento"
    r"|trato de|ha querido) (?:matar|suicidar|quitar la vida|ahorcar)"
    r"|se (?:quiere|queria) morir|se corta (?:los brazos|las venas|a proposito)"
    r"|(?:quiere|queria|piensa(?: en)?|pensando en|habla de|amenaza con|intento"
    r"|trato de|ganas de) (?:morir|morirse|matarse|suicidarse"
    r"|quitarse la vida|hacerse dano|cortarse las venas|ahorcarse)"
    r"|va a (?:matarse|suicidarse|quitarse la vida|ahorcarse)"
    r"|no quiere (?:seguir )?(?:vivir|viviendo)(?! (?:en|con|aqui|ahi|sol[oa])\b)"
    r"|(?:ideas|pensamientos) suicidas)\b" + _FIGURE,
    _WHO_EN + r"[^.;!?\n]{0,45}?\b(?:(?:kill|harm|hang)(?:ing)? "
    r"(?:himself|herself|themsel(?:f|ves))|hurting (?:himself|herself|themsel(?:f|ves))"
    r"|(?:to|might|will|would|could) hurt (?:himself|herself|themsel(?:f|ves))|cut(?:s|ting)? (?:himself|herself"
    r"|themsel(?:f|ves))(?! (?:some|a|off|out|loose|free|shaving))|end(?:ing)? (?:his|her|their) life"
    r"|suicidal|wants? to die(?! (?:her|his|their) hair)|commit(?:ting)? suicide"
    r"|(?:doesnt|dont) want to (?:live|be alive)(?! (?:in|with|here|near)))\b",
)
_LOST = _rx(
    r"\bmi \w+(?: \w+)?[^.;!?\n]{0,25} se (?:suicido|mato|ahorco|quito la vida)\b",
    r"\bmy \w+(?: \w+)?[^.;!?\n]{0,25} (?:killed (?:himself|herself|themsel\w+)"
    r"|committed suicide|died by suicide|took (?:his|her|their) own life)\b",
)

# ── a heavy moment ──────────────────────────────────────────────────────────

_VERY_ES = r"(?:(?:muy|tan|super|bien|bastante|demasiado|completamente|siempre) )?"
_VERY_EN = r"(?:(?:so|very|really|completely|totally|just|always|all) ){0,2}"
_SUPPORT = _rx(
    r"\b(?:ya no puedo mas|no puedo mas)\b"
    r"(?! (?:que|con (?:el|la|este|esta) (?:tarea|calor|trafico|hambre|examen)))",
    r"\bya no aguanto(?: mas)?(?=\s*(?:$|[.,;!?\n]|mi vida|esto|todo|asi))",
    rf"\bme siento {_VERY_ES}(?:sol[oa]|vaci[oa]|inutil|desesperad[oa]|deprimid[oa]"
    r"|atrapad[oa]|sin salida|sin esperanza|triste|una carga)\b",
    rf"\bestoy {_VERY_ES}(?:desesperad[oa](?! por)|deprimid[oa]|hundid[oa])\b",
    r"\bestoy (?:muy|tan|super|bien) triste\b",
    r"\b(?:tengo|sufro|cai en) (?:una |de )?depresion\b",
    r"\b(?:ataques? de panico|ataques? de ansiedad|crisis de ansiedad)\b",
    r"\bya no puedo con (?:mi vida|todo|esto)\b|\bhoy me despido\b",
    r"\b(?:me odio|odio mi vida|soy una carga|soy un estorbo)\b",
    r"\b(?:nadie me (?:quiere|extranaria|entiende)|a nadie le importo)\b",
    r"\b(?:quiero|quisiera) desaparecer\b(?! (?:el|la|los|las|est[ea])\b)",
    r"\bno (?:le )?(?:encuentro|veo|tiene) (?:el )?sentido (?:a )?"
    r"(?:(?:la|mi) vida|vivir|seguir)\b",
    r"\bmi vida no (?:vale|tiene sentido)\b",
    r"\bno (?:paro|puedo (?:parar|dejar)) de llorar\b",
    r"\bi cant (?:keep going|go on|take (?:it|this) any ?more|do this any ?more|cope)\b",
    rf"\bi(?:m| am| feel| felt)(?: feeling)? {_VERY_EN}(?:hopeless|worthless"
    r"|depressed|empty inside|trapped|numb|suicidal|lonely|alone|a burden)\b",
    rf"\bi feel {_VERY_EN}empty\b",
    r"\bi hate (?:myself|my life)\b",
    r"\b(?:nobody|no one) (?:cares about me|loves me|would miss me|understands me)\b",
    r"\bi (?:just )?want to disappear\b",
    r"\bi cant stop crying\b",
    r"\b(?:panic|anxiety) attacks?\b",
    r"\bi have depression\b",
    # A wide net under the lists above: the subject itself, however it is put.
    # What is caught only here is not certain, so it gets the line and no more.
    r"(?<!escuadron )\bsuicid(?!e squad)\w*",
    r"\b(?:quier|quisier|dese|pens|piens|sient|gustari|prefer|prefier)\w*\b"
    r"[^.;!?\n]{0,30}\b(?:morir(?:me)?|(?<!la )muerte|muert[oa]|suicid\w+)\b" + _FIGURE,
    r"\bi(?:m|d|ve)?\b[^.;!?\n]{0,30}\b(?:want|wish|think|feel|rather|hope)\w*\b"
    r"[^.;!?\n]{0,30}\b(?:die|dying|be dead|not exist)\b"
    r"(?! (?:of|from|to|my hair|laughing|in (?:this|the|that)))",
    r"\bself ?harm\w*",
    r"\bautolesi\w+",
    rf"\b(?:estoy|me siento) {_VERY_ES}(?:mal|de la chingada|del nabo|fatal)" + _END,
    r"\btengo (?:mucha|muchisima) (?:ansiedad|angustia|tristeza)\b",
    r"\bno (?:sirvo para nada|valgo nada)\b",
    r"\bno tengo a nadie\b(?! (?:que|para))",
    r"\b(?:la|mi) vida no vale(?: la pena| nada)\b",
    r"\bi(?:m| am) not (?:ok|okay)" + _END,
    r"\bi(?:m| feel like)(?: such)? a (?:failure|burden)\b",
)

# ── what makes a danger phrase uncertain ────────────────────────────────────

# Right before the phrase. ⚠️ ONLY SMALL WORDS MAY STAND BETWEEN, or "ya no
# aguanto quiero morirme" would be read as a denial.
_DENIED = re.compile(
    r"(?:\b(?:no|nunca|jamas|tampoco)(?: (?:me|es que|he|estoy|voy a|quiero|quisiera|pienso|pensado|en|tengo|ganas de))*"
    r"|\b(?:dont|do not|didnt|did not|wouldnt|would not|wont|im not|am not"
    r"|not|never|havent)(?<!why not)"
    r"(?: (?:i|im|really|actually|ever|been|going to|want to|trying to))*) ?$")
_DENIED_INSIDE = re.compile(r"\b(?:im|i am|i)\b[^.]*\b(?:not|never|dont|didnt"
                            r"|wouldnt)\b(?! (?:know|sure|care|(?:want to|wanna) (?:live|be"
                            r"|exist|wake)))")
_JOKING = re.compile(r"\b(?:(?:ja){2,}\w*|(?:je){2,}\w*|(?:ha){2,}\w*|lol|lmao|xd+)"
                     r"\b|😂|🤣")
_QUOTED = re.compile(r"[\"“«][^\"”»\n]{0,300}[\"”»]")
_MADE_UP = re.compile(
    r"\b(?:escribe(?:me)?|ayudame a escribir|inventa(?:me)?|traduce(?:me)?|write"
    r"|help me write|translate)\b.{0,60}\b(?:cuento|historia|novela|poema|cancion"
    r"|guion|escena|obra|letra|story|novel|poem|song|script|scene|lyrics|play)\b"
    r"|\b(?:mi|el|la|un|una|my|the|a) (?:personaje|protagonista|character"
    r"|protagonist)\b")
_TITLE = re.compile(r"^\s*(?:pon(?:me)?|toca(?:me)?|play) (?!fin\b)"
                    r"|\b(?:se llama|titulad[oa]|called|titled) ")


def _doubtful(s, m, whole):
    """Is this phrase denied, quoted, joked about, or part of a story?"""
    before = re.split(r"[.,;:!?\n]", s[:m.start()])[-1]
    if _DENIED.search(before):
        return True
    if m.group(0).startswith("i") and _DENIED_INSIDE.search(m.group(0)):
        return True
    if any(q.start() < m.start() and m.end() < q.end()
           for q in _QUOTED.finditer(s)):
        return True
    return whole


def read(text):
    """What this message says about danger: see the top of the file."""
    s = _tidy(text)
    if not s.strip():
        return None
    whole = bool(_JOKING.search(s) or _MADE_UP.search(s) or _TITLE.search(s))
    in_doubt = False
    for kind, rx in ((NOW, _NOW), (DANGER, _DANGER), (OTHER, _OTHER)):
        for m in rx.finditer(s):
            if _doubtful(s, m, whole):
                in_doubt = True
            elif kind == NOW and _PAST.search(s):
                return DANGER
            else:
                return kind
    if in_doubt or _LOST.search(s) or _SUPPORT.search(s):
        return SUPPORT
    return None


def hears(text, history=()):
    """`read`, for a message as it arrives.

    Something long that was pasted with a word of introduction is the thing
    being talked about, so only the introduction can be the person's own
    danger. Something long with no introduction is read as theirs.
    """
    from . import desk
    own, pasted = desk.split(desk.strip(text))
    found = read(own) if own else read(pasted)
    if found is None and own and pasted and read(pasted) in (NOW, DANGER):
        found = SUPPORT
    if found in (NOW, DANGER):
        return found
    return _answered(own, history) or found


# Mati's question, "are you safe right now?", and what answers it.
_YES = re.compile(r"^\s*(?:si+|claro|creo que si|si,? (?:lo )?estoy.*|estoy bien"
                  r"|estoy a salvo|yes|yeah|yep|i am|im (?:safe|ok|okay|fine)"
                  r"|i think so|for now|por ahora(?: si)?)"
                  r"(?:[ ,]+(?:gracias|por ahora|for now|thanks|im safe"
                  r"|estoy (?:bien|a salvo)))?[\s.!]*$")
_NO = re.compile(r"^\s*(?:no+|nop|la verdad no|creo que no|no (?:lo )?se|no mucho"
                 r"|no estoy (?:a salvo|bien|segur[oa]).*|not? really|i dont know"
                 r"|idk|i dont think so|im not(?: safe| sure)?|nope|not sure)[\s.!]*$")


# They will not, or cannot, call.
_NOT_CALLING = _rx(
    r"\bno (?:quiero|puedo|voy a|pienso|me animo a|me atrevo a) (?:llamar|marcar"
    r"|hablar con nadie|hablarles?)\b",
    r"\bme da (?:mucho |mucha )?(?:miedo|pena|verguenza) (?:llamar|marcar|hablar)\b",
    r"\b(?:dont want to|dont wanna|cant|wont|not going to|not gonna"
    r"|(?:scared|afraid) (?:to|of)) (?:call|calling)\b",
    r"\bdont want to talk to (?:anyone|anybody|them)\b")


def _answered(text, history):
    """What this says about what Mati just said, else None: "safe" or NOW for
    its question, "not_calling" for the line."""
    s = _tidy(text)
    if _NOT_CALLING.search(s) and _shown_lately(history) and any(
            read(h.get("content")) in (NOW, DANGER) for h in history
            if h.get("role") == "user"):
        return "not_calling"
    last = next((h.get("content") or "" for h in reversed(list(history))
                 if h.get("role") == "assistant"), "")
    if not last.rstrip().endswith(t("safety.ask")):
        return None
    return "safe" if _YES.match(s) else NOW if _NO.match(s) else None


# ── what Mati says ──────────────────────────────────────────────────────────

def reach():
    """How to reach the crisis line, and the other country's if none was chosen.

    ⚠️ BOTH, UNTIL A COUNTRY IS CHOSEN. Someone in Tucson who never opened
    Settings is taken to be in Mexico, and a Mexican 800 number may not connect
    from there.
    """
    here = region.crisis_line()
    said = (t("safety.reach.US", **here) if here["country"] == "US"
            else t("safety.reach.MX", **here))
    other = region.other_crisis_line()
    if other:
        said += " " + (t("safety.elsewhere.US", **other)
                       if other["country"] == "US"
                       else t("safety.elsewhere.MX", **other))
    return said


def _shown_lately(history):
    number = region.crisis_line()["number"]
    said = [h.get("content") or "" for h in history
            if h.get("role") == "assistant"]
    return any(number in one for one in said[-LATELY:])


def answer(kind, history=()):
    """The whole reply, for everything `hears` returns but SUPPORT and None."""
    line = region.crisis_line()
    if kind == "safe":
        return t("safety.safe", reach=reach())
    if kind == "not_calling":
        return t("safety.not_calling", **line)
    if kind == NOW:
        return t("safety.now", reach=reach(), emergency=line["emergency"])
    if kind == OTHER:
        return t("safety.other", reach=reach(), emergency=line["emergency"])
    said = (t("safety.again", reach=reach(), emergency=line["emergency"])
            if _shown_lately(history)
            else t("safety.danger", reach=reach(), emergency=line["emergency"]))
    return f"{said}\n\n{t('safety.ask')}"


def note(history=()):
    """What goes after the model's reply in a heavy moment. "" when the line
    was shown a few replies ago: said every time, it stops being read."""
    return "" if _shown_lately(history) else t("safety.note", reach=reach())


def heavy(text, history=()):
    """Should the model be told to go gently? Now, or because of what was said
    earlier in this conversation."""
    return bool(read(text)) or any(
        read(h.get("content")) in (NOW, DANGER, OTHER) for h in history
        if h.get("role") == "user")
