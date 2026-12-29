"""
Projects, asked for in Spanish.

    python3 -m unittest tests.test_spanish_projects

Runs no model: the questions the planner would ask are left out.
"""

import os
import tempfile
import unittest
from unittest import mock

os.environ["MATI_HOME"] = tempfile.mkdtemp(prefix="mati-projects-")

from Mati import asks, bridge, projects  # noqa: E402
from Mati import config as C  # noqa: E402


class Talk(unittest.TestCase):
    def setUp(self):
        C.save_settings(language="es", project_pending={})
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        for p in (mock.patch.object(projects, "_questions_fn", lambda r: []),
                  mock.patch.object(bridge, "NOTES_DB_PATH",
                                    os.path.join(folder.name, "notes.db"))):
            p.start()
            self.addCleanup(p.stop)
        for d in (projects._POINTER, projects._AWAITING):
            d.clear()
        projects._OFFERED.clear()
        asks.clear()
        self.history = []

    def say(self, text):
        """One message: the answer to a question that waits, or a turn."""
        if (asks.pending() or {}).get("kind") == projects.ASK_KIND:
            got = projects.confirm(text)
            if got:
                asks.clear()
                return got
        said, _only, p = projects.act(text, history=self.history)
        return (said or projects.notice(p, text)
                or projects.offer_if_halted(text, self.history) or "")


class Projects(Talk):
    def test_a_project_from_start_to_end(self):
        for text, want in (
            ("¿Qué proyectos tengo?", "Todavía no hay ningún proyecto abierto"),
            ("crea un proyecto para mi mudanza a Oaxaca",
             "Guardado como proyecto: tu mudanza a Oaxaca."),
            ("la meta es vivir en Oaxaca en marzo",
             "La meta de tu mudanza a Oaxaca: vivir en Oaxaca en marzo."),
            ("agrega un paso: comprar los boletos de avión",
             "Lo que sigue en tu mudanza a Oaxaca: comprar los boletos de avión."),
            ("Ya compré los boletos", "¿Marco “comprar los boletos de avión”"),
            ("sí", "Hecho: “comprar los boletos de avión”"),
            ("me quedo con el departamento del centro", "como tu elección"),
            ("sí", "Decidido para tu mudanza a Oaxaca"),
            ("¿Cómo vamos con la mudanza?", "Tu mudanza a Oaxaca, desde el"),
            ("divide el proyecto en viaje, presupuesto y papeles",
             "dentro de tu mudanza a Oaxaca: viaje, presupuesto, papeles."),
            ("guarda las clases de piano dentro del proyecto de la mudanza",
             "como proyecto propio: clases de piano."),
            ("cancela el proyecto de la mudanza", "¿Marco tu mudanza a Oaxaca "
             "como cancelado?"),
            ("sí", "Tu mudanza a Oaxaca: lo marqué como cancelado."),
        ):
            with self.subTest(said=text):
                self.assertIn(want, self.say(text))

    def test_the_ways_of_opening_one(self):
        for text, want in {
            "haz de mi jardín un proyecto": ("project", "mi jardín"),
            "convierte la boda en un proyecto": ("project", "la boda"),
            "conviértelo en proyecto": ("project", ""),
            "guarda esto como meta": ("goal", ""),
            "necesito un plan para bajar de peso": ("plan", "bajar de peso"),
            "crea una meta llamada Correr un maratón": ("goal", "Correr un maratón"),
            "agrega pintar la casa a mi lista de tareas":
                ("task", "pintar la casa"),
            "nuevo proyecto: aprender náhuatl": ("project", "aprender náhuatl"),
        }.items():
            with self.subTest(said=text):
                self.assertEqual(projects.open_request(text)[:2], want)

    def test_what_opens_nothing_and_changes_nothing(self):
        projects._point("default", projects.open_project("mi mudanza a Oaxaca"))
        for text in ("quiero comprar un plan de celular", "quiero un plan de datos",
                     "mi hijo tiene una tarea de matemáticas",
                     "convierte 20 dólares en pesos", "guarda la leche en el refri",
                     "pon la ropa dentro de la lavadora", "parte la sandía en rebanadas",
                     "¿qué planes tienes para hoy?", "crea una lista de compras",
                     "cuando compre los boletos te aviso", "el pan es parte de la dieta"):
            with self.subTest(said=text):
                self.assertEqual(self.say(text), "")

    def test_a_task_left_halfway_is_offered_once(self):
        self.history = [
            {"role": "user", "content": "ayúdame a planear la boda de mi hermana"},
            {"role": "assistant", "content":
             "Claro:\n1. Reserva el salón.\n2. Contrata la comida."}]
        self.assertIn("la boda de tu hermana", self.say("déjame pensarlo"))
        self.assertIn("Guardado: Boda de Ana.", self.say("sí, llámalo Boda de Ana"))
        self.assertEqual(self.say("luego seguimos"), "")

    def test_what_is_settled_is_not_advised_again(self):
        pid = projects.open_project("mi mudanza a Oaxaca")
        projects.log(pid, projects.STEP, text="comprar los boletos de avión",
                     state=projects.DONE)
        drop = projects.reply_guard(projects.state(pid))
        self.assertTrue(drop("Te recomiendo comprar los boletos de avión."))
        self.assertTrue(drop("Guardé tu mudanza como proyecto."))
        self.assertFalse(drop("¿Quieres que lo guarde como proyecto?"))
        self.assertFalse(drop("Los boletos de avión ya están comprados."))
        self.assertFalse(drop("Deberías hablar con el casero."))

    def test_settled_needs_it_to_have_happened(self):
        for text in ("Ya compré los boletos.", "Sí, ya los compré.",
                     "Los papeles ya están listos.", "Compré los boletos."):
            self.assertTrue(projects._settled_in(text), text)
        for text in ("Cuando ya tenga los boletos te digo.", "Quiero que compre los "
                     "boletos.", "Todavía no compré los boletos.", "No terminé."):
            self.assertFalse(projects._settled_in(text), text)

    def test_english_still_works(self):
        self.assertIn("proyecto: your move.", self.say("make my move a project"))


if __name__ == "__main__":
    unittest.main()
