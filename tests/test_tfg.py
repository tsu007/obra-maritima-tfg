import io
import math
import re
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import tfg  # noqa: E402


def run(*args):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = tfg.main(list(args))
    return code, buf.getvalue()


class CalcTests(unittest.TestCase):
    def test_dispersion_deep_and_shallow_limits(self):
        T = 10.0
        L0 = tfg.G * T**2 / (2 * math.pi)
        k = tfg.numero_de_onda(T, 1000.0)
        self.assertAlmostEqual(2 * math.pi / k, L0, places=6)
        k = tfg.numero_de_onda(T, 0.5)
        self.assertAlmostEqual(2 * math.pi / k, T * math.sqrt(tfg.G * 0.5), delta=0.02 * T * math.sqrt(tfg.G * 0.5))

    def test_dispersion_satisfies_equation(self):
        for T, h in [(4, 3), (8, 12), (12, 20), (15, 5)]:
            k = tfg.numero_de_onda(T, h)
            w = 2 * math.pi / T
            self.assertAlmostEqual(tfg.G * k * math.tanh(k * h), w * w, places=10)

    def test_hudson_hand_calc(self):
        # 2650·3³ / (4·(2650/1025−1)³·2)
        M, delta = tfg.masa_hudson(3.0, 4.0, 2650, 1025, 2.0)
        expected = 2650 * 27 / (4 * (2650 / 1025 - 1) ** 3 * 2)
        self.assertAlmostEqual(M, expected, places=6)
        self.assertAlmostEqual(delta, 2650 / 1025 - 1)

    def test_losada_class_exercise(self):
        # Ejercicio de clase: Hs = 4 m, Hmax = 6,4 m, Tz = 16 s, cubos 2,35 t/m³ -> R = 1,061, Ir = 5,27, W = 17 t
        M, sr, R, Ir, L0 = tfg.masa_losada(6.4, 16, 1.5, 0.06, 2350, 1025)
        self.assertAlmostEqual(R, 1.061, places=3)
        self.assertAlmostEqual(L0, 400, delta=0.5)
        self.assertAlmostEqual(Ir, 5.27, places=2)
        self.assertAlmostEqual(M / 1000, 17.1, places=1)

    def test_losada_without_psi_gives_no_mass(self):
        args = ["calc", "losada", "--H", "6.4", "--T", "16", "--cot", "1.5", "--rho-r", "2350", "--rho-w", "1025"]
        code, out = run(*args)
        self.assertEqual(code, 0)
        self.assertIn("falta ψ", out)
        self.assertNotIn("M = 0", out)
        code, out = run(*args, "--psi", "0.06")
        self.assertIn("17.11 t", out)
        self.assertIn("e = 2·l = 3.88 m", out)
        self.assertIn("VERIFICACIÓN PENDIENTE", out)

    def test_riesgo_round_trip(self):
        P = tfg.prob_excedencia(475, 50)
        self.assertAlmostEqual(P, 1 - (1 - 1 / 475) ** 50)
        self.assertAlmostEqual(tfg.periodo_retorno(P, 50), 475, places=6)

    def test_calc_output_is_marked_pending(self):
        code, out = run("calc", "hudson", "--H", "3", "--KD", "4", "--rho-r", "2650", "--rho-w", "1025", "--cot", "2")
        self.assertEqual(code, 0)
        self.assertIn("VERIFICACIÓN PENDIENTE", out)
        self.assertIn("Sustitución", out)

    def test_calc_rejects_bad_input(self):
        for args in (["calc", "dispersion", "--T", "0", "--h", "5"],
                     ["calc", "hudson", "--H", "3", "--KD", "4", "--rho-r", "1000", "--rho-w", "1025", "--cot", "2"],
                     ["calc", "losada", "--H", "3", "--T", "8", "--cot", "2", "--psi", "0", "--rho-r", "2650", "--rho-w", "1025"],
                     ["calc", "riesgo", "--L", "50"],
                     ["calc", "riesgo", "--L", "50", "--P", "1.5"]):
            with self.assertRaises(SystemExit) as cm, redirect_stdout(io.StringIO()):
                tfg.main(args)
            self.assertEqual(cm.exception.code, 2, args)


class StateTests(unittest.TestCase):
    def test_init_creates_and_never_overwrites(self):
        with tempfile.TemporaryDirectory() as d:
            run("init", d)
            prog = Path(d, "estado_tfg", "progreso.md")
            self.assertTrue(prog.is_file())
            self.assertTrue(Path(d, "estado_tfg", "referencias.md").is_file())
            self.assertTrue(Path(d, "estado_tfg", "mejoras_skill.md").is_file())
            prog.write_text("mio", encoding="utf-8")
            run("init", d)
            self.assertEqual(prog.read_text(encoding="utf-8"), "mio")

    def test_init_refuses_skill_folder(self):
        with self.assertRaises(SystemExit), redirect_stdout(io.StringIO()):
            tfg.main(["init", str(ROOT)])
        self.assertFalse((ROOT / "estado_tfg").exists())


class TextToolTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        (self.d / "cap1.md").write_text(
            "Según [R001] y [R002], la cota es [PENDIENTE: cota] m.\n"
            "Resultado [VERIFICACION PENDIENTE].\n[R009] no existe.\n", encoding="utf-8")
        (self.d / "registro.md").write_text(
            "| ID | Autor | Verificada |\n|---|---|---|\n"
            "| R001 | A | Sí |\n| R002 | B | No |\n| R003 | C | Sí |\n", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_marcadores(self):
        code, out = run("marcadores", str(self.d))
        self.assertEqual(code, 0)
        self.assertIn("PENDIENTE: 1", out)
        self.assertIn("VERIFICACIÓN PENDIENTE: 1", out)
        code, _ = run("marcadores", str(self.d), "--estricto", "--resumen")
        self.assertEqual(code, 1)

    def test_leer_registro(self):
        self.assertEqual(tfg.leer_registro(self.d / "registro.md"), {"R001": True, "R002": False, "R003": True})

    def test_referencias(self):
        code, out = run("referencias", str(self.d), "--registro", str(self.d / "registro.md"))
        self.assertEqual(code, 1)  # R009 cited but not registered
        self.assertRegex(out, r"no registradas \(corregir\): 1\n  R009")
        self.assertRegex(out, r"no verificadas: 1\n  R002")
        self.assertRegex(out, r"no citadas.*: 1\n  R003")


class SkillContentTests(unittest.TestCase):
    def test_frontmatter(self):
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        m = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
        self.assertIsNotNone(m)
        self.assertEqual(m.group(1), "obra-maritima-tfg")
        self.assertLessEqual(len(m.group(2)), 1024)

    def test_referenced_files_exist(self):
        text = "\n".join(p.read_text(encoding="utf-8") for p in ROOT.rglob("*.md"))
        for ref in set(re.findall(r"`((?:references|workflows|templates|plantillas_estado|scripts)/[^`\s]+)`", text)):
            self.assertTrue((ROOT / ref).exists(), ref)

    def test_no_known_errors_remain(self):
        text = "\n".join(p.read_text(encoding="utf-8") for p in ROOT.rglob("*.md") if "CHANGELOG" not in p.name)
        for bad in ("oscilating", "Pantalarán", "autoenderezable", "Toda cálculo", "project/", "ROM 4.0", "ROM 2.0, climatología"):
            self.assertNotIn(bad, text, bad)

    def test_script_runs_standalone(self):
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "tfg.py"), "calc", "riesgo", "--L", "50", "--T", "100"],
                           capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("P = 0.39", r.stdout)


if __name__ == "__main__":
    unittest.main()
