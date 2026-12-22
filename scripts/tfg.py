#!/usr/bin/env python3
"""Herramienta de apoyo de la skill obra-maritima-tfg (Python 3.9+, sin dependencias).

Órdenes:
  init <carpeta>                          crea <carpeta>/estado_tfg a partir de las plantillas
  marcadores <ruta>                       cuenta los marcadores pendientes
  referencias <ruta> --registro <archivo> cruza citas [R###] con el registro
  calc dispersion|hudson|losada|riesgo ... cálculos de libro con la cadena completa
"""
from __future__ import annotations

import argparse
import math
import re
import shutil
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
PLANTILLAS = SKILL_DIR / "plantillas_estado"
TEXT_SUFFIXES = {".md", ".txt", ".tex", ".rst"}
G = 9.81  # m/s², valor convencional; indíquelo en el documento

MARCADORES = {
    "PENDIENTE": re.compile(r"\[PENDIENTE:[^\]]*\]"),
    "VERIFICACIÓN PENDIENTE": re.compile(r"\[VERIFICACI[ÓO]N PENDIENTE\]"),
    "REFERENCIA PENDIENTE": re.compile(r"\[REFERENCIA PENDIENTE DE VERIFICACI[ÓO]N\]"),
    "NORMATIVA PENDIENTE": re.compile(r"\[NORMATIVA PENDIENTE DE VERIFICACI[ÓO]N\]"),
}
CITA = re.compile(r"\[(R\d{3,})\]")
SI = {"si", "sí", "yes", "true", "x"}


def _fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(2)


def _text_files(path: Path, exclude: set[Path] = frozenset()):
    if path.is_file():
        yield path
        return
    for p in sorted(path.rglob("*")):
        if p.is_file() and p.suffix.lower() in TEXT_SUFFIXES and p.resolve() not in exclude:
            if any(part.startswith(".") for part in p.relative_to(path).parts):
                continue
            yield p


def _inside(child: Path, parent: Path) -> bool:
    try:
        child.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False


# ---------------------------------------------------------------- init
def cmd_init(a) -> int:
    base = Path(a.carpeta)
    if not base.is_dir():
        _fail(f"no existe la carpeta {base}")
    if _inside(base, SKILL_DIR):
        _fail("el estado del TFG no puede guardarse dentro de la carpeta de la skill")
    dest = base / "estado_tfg"
    dest.mkdir(exist_ok=True)
    for src in sorted(PLANTILLAS.glob("*.md")):
        target = dest / src.name
        if target.exists():
            print(f"existe, sin cambios: {target}")
        else:
            shutil.copyfile(src, target)
            print(f"creado: {target}")
    return 0


# ---------------------------------------------------------- marcadores
def cmd_marcadores(a) -> int:
    root = Path(a.ruta)
    if not root.exists():
        _fail(f"no existe {root}")
    totales = {k: 0 for k in MARCADORES}
    for f in _text_files(root):
        lines = f.read_text(encoding="utf-8", errors="replace").splitlines()
        for n, line in enumerate(lines, 1):
            for k, rx in MARCADORES.items():
                for m in rx.finditer(line):
                    totales[k] += 1
                    if not a.resumen:
                        print(f"{f}:{n}: {m.group(0)}")
    print("\nResumen:")
    for k, v in totales.items():
        print(f"  {k}: {v}")
    total = sum(totales.values())
    print(f"  Total: {total}")
    return 1 if (a.estricto and total) else 0


# --------------------------------------------------------- referencias
def leer_registro(path: Path) -> dict[str, bool]:
    """Devuelve {ID: verificada} a partir de una tabla Markdown con columnas ID y Verificada."""
    registro: dict[str, bool] = {}
    header: list[str] | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s.startswith("|"):
            header = None
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if header is None:
            header = [c.lower() for c in cells]
            continue
        if set("".join(cells)) <= set("-: "):
            continue
        if "id" not in header:
            continue
        rid = cells[header.index("id")] if header.index("id") < len(cells) else ""
        if not re.fullmatch(r"R\d{3,}", rid):
            continue
        ver = False
        if "verificada" in header and header.index("verificada") < len(cells):
            ver = cells[header.index("verificada")].lower() in SI
        registro[rid] = ver
    return registro


def cmd_referencias(a) -> int:
    root = Path(a.ruta)
    reg_path = Path(a.registro)
    if not root.exists():
        _fail(f"no existe {root}")
    if not reg_path.is_file():
        _fail(f"no existe el registro {reg_path}")
    registro = leer_registro(reg_path)
    citas: dict[str, list[str]] = {}
    for f in _text_files(root, exclude={reg_path.resolve()}):
        for n, line in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for m in CITA.finditer(line):
                citas.setdefault(m.group(1), []).append(f"{f}:{n}")
    sin_registro = sorted(set(citas) - set(registro))
    sin_citar = sorted(set(registro) - set(citas))
    no_verificadas = sorted(r for r in citas if registro.get(r) is False)
    print(f"Registro: {len(registro)} referencias. Citadas en el texto: {len(citas)}.")
    for titulo, ids, con_lugar in (
        ("Citadas pero no registradas (corregir)", sin_registro, True),
        ("Citadas y no verificadas", no_verificadas, True),
        ("Registradas pero no citadas (¿eliminar de la bibliografía?)", sin_citar, False),
    ):
        print(f"\n{titulo}: {len(ids)}")
        for r in ids:
            print(f"  {r}" + (f"  ({', '.join(citas[r][:3])})" if con_lugar else ""))
    return 1 if (sin_registro or (a.estricto and (no_verificadas or sin_citar))) else 0


# ---------------------------------------------------------------- calc
def _pos(name: str, v: float) -> None:
    if not (v > 0 and math.isfinite(v)):
        _fail(f"{name} debe ser un número positivo")


def numero_de_onda(T: float, h: float) -> float:
    """Resuelve ω² = g·k·tanh(k·h) por Newton."""
    w = 2 * math.pi / T
    k = max(w * w / G, w / math.sqrt(G * h))  # aguas profundas / someras
    for _ in range(100):
        f = G * k * math.tanh(k * h) - w * w
        df = G * math.tanh(k * h) + G * k * h / math.cosh(k * h) ** 2
        step = f / df
        k -= step
        if abs(step) < 1e-14 * k:
            break
    return k


def masa_hudson(H, KD, rho_r, rho_w, cot):
    delta = rho_r / rho_w - 1
    return rho_r * H**3 / (KD * delta**3 * cot), delta


def masa_losada(H, T, cot, psi, rho_r, rho_w):
    """Devuelve (M, Sr, R, Ir, L0) con M = ρ_w·R·ψ·H³ y R = Sr/(Sr − 1)³."""
    sr = rho_r / rho_w
    R = sr / (sr - 1) ** 3
    L0 = G * T**2 / (2 * math.pi)
    Ir = (1 / cot) / math.sqrt(H / L0)
    return rho_w * R * psi * H**3, sr, R, Ir, L0


def prob_excedencia(T, L):
    return 1 - (1 - 1 / T) ** L


def periodo_retorno(P, L):
    return 1 / (1 - (1 - P) ** (1 / L))


def _cierre(fuente: str) -> None:
    print(f"\nFuente de la ecuación: {fuente}")
    print("Estado: VERIFICACIÓN PENDIENTE (datos de entrada y aplicabilidad no validados por la herramienta)")


def cmd_calc(a) -> int:
    print(f"g = {G} m/s²")
    if a.tipo == "dispersion":
        _pos("T", a.T); _pos("h", a.h)
        k = numero_de_onda(a.T, a.h)
        L = 2 * math.pi / k
        L0 = G * a.T**2 / (2 * math.pi)
        rel = a.h / L
        zona = "profundas (h/L > 0,5)" if rel > 0.5 else "someras (h/L < 0,05)" if rel < 0.05 else "intermedias"
        print("Datos: T = %.3f s; h = %.3f m" % (a.T, a.h))
        print("Ecuación: ω² = g·k·tanh(k·h), ω = 2π/T, L = 2π/k (teoría lineal)")
        print("Resultado: L = %.2f m; k = %.5f rad/m; L0 = g·T²/2π = %.2f m" % (L, k, L0))
        print("Comprobación: h/L = %.3f → aguas %s; L/L0 = %.3f" % (rel, zona, L / L0))
        _cierre("relación de dispersión de la teoría lineal de ondas")
    elif a.tipo == "hudson":
        for n in ("H", "KD", "rho_r", "rho_w", "cot"):
            _pos(n, getattr(a, n))
        if a.rho_r <= a.rho_w:
            _fail("rho_r debe ser mayor que rho_w")
        M, delta = masa_hudson(a.H, a.KD, a.rho_r, a.rho_w, a.cot)
        Dn = (M / a.rho_r) ** (1 / 3)
        print("Datos: H = %.3f m; K_D = %.2f; ρ_r = %.0f kg/m³; ρ_w = %.0f kg/m³; cot α = %.2f"
              % (a.H, a.KD, a.rho_r, a.rho_w, a.cot))
        print("Ecuación: M = ρ_r·H³ / (K_D·Δ³·cot α), Δ = ρ_r/ρ_w − 1")
        print("Sustitución: Δ = %.4f; M = %.0f·%.3f³ / (%.2f·%.4f³·%.2f)"
              % (delta, a.rho_r, a.H, a.KD, delta, a.cot))
        print("Resultado: M = %.0f kg (%.2f t); D_n = (M/ρ_r)^(1/3) = %.3f m" % (M, M / 1000, Dn))
        print("Recuerde: justifique K_D y la altura de ola usada (H_s, H_1/10...) con la fuente citada.")
        _cierre("fórmula de Hudson (cite la edición del Shore Protection Manual u otra fuente que use)")
    elif a.tipo == "losada":
        for n in ("H", "T", "cot", "rho_r", "rho_w"):
            _pos(n, getattr(a, n))
        if a.rho_r <= a.rho_w:
            _fail("rho_r debe ser mayor que rho_w")
        if a.psi is not None:
            _pos("psi", a.psi)
        M, sr, R, Ir, L0 = masa_losada(a.H, a.T, a.cot, a.psi or 0.0, a.rho_r, a.rho_w)
        print("Datos: H = %.3f m; T = %.2f s; cot α = %.2f; ρ_r = %.0f kg/m³; ρ_w = %.0f kg/m³"
              % (a.H, a.T, a.cot, a.rho_r, a.rho_w))
        print("Ecuación: M = ρ_w·R·ψ·H³, R = S_r/(S_r − 1)³, S_r = ρ_r/ρ_w; Ir = tan α/√(H/L0), L0 = g·T²/2π")
        print("Intermedios: S_r = %.4f; R = %.4f; L0 = %.1f m; Ir = %.2f" % (sr, R, L0, Ir))
        if a.psi is None:
            print("Resultado: falta ψ. Léalo en el ábaco con Ir = %.2f, el tipo de pieza, cot α y el criterio de avería, "
                  "y repita con --psi." % Ir)
        else:
            l = (M / a.rho_r) ** (1 / 3)
            print("Sustitución: M = %.0f·%.4f·%.4f·%.3f³" % (a.rho_w, R, a.psi, a.H))
            print("Resultado: M = %.0f kg (%.2f t); l = (M/ρ_r)^(1/3) = %.3f m; espesor de dos capas e = 2·l = %.2f m"
                  % (M, M / 1000, l, 2 * l))
        print("Recuerde: justifique ψ (ábaco, pieza, talud y criterio de avería) y la altura de ola y el periodo usados.")
        _cierre("función de estabilidad de Losada y Giménez-Curto (cite Losada, 1990, o los apuntes usados)")
    elif a.tipo == "riesgo":
        _pos("L", a.L)
        if (a.T is None) == (a.P is None):
            _fail("indique uno (y solo uno) de --T o --P")
        if a.T is not None:
            if a.T <= 1:
                _fail("T debe ser mayor que 1 año")
            P = prob_excedencia(a.T, a.L)
            print("Datos: T = %.1f años; L = %.1f años" % (a.T, a.L))
            print("Ecuación: P = 1 − (1 − 1/T)^L")
            print("Resultado: P = %.4f (%.1f %%)" % (P, 100 * P))
        else:
            if not 0 < a.P < 1:
                _fail("P debe estar entre 0 y 1")
            T = periodo_retorno(a.P, a.L)
            print("Datos: P = %.4f; L = %.1f años" % (a.P, a.L))
            print("Ecuación: T = 1 / (1 − (1 − P)^(1/L))")
            print("Resultado: T = %.1f años" % T)
        _cierre("relación binomial entre periodo de retorno, vida útil y probabilidad (ROM 0.0-01)")
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("init", help="crear estado_tfg/ en la carpeta del TFG")
    s.add_argument("carpeta")
    s.set_defaults(func=cmd_init)

    s = sub.add_parser("marcadores", help="contar marcadores pendientes")
    s.add_argument("ruta")
    s.add_argument("--resumen", action="store_true", help="solo los totales")
    s.add_argument("--estricto", action="store_true", help="código 1 si queda alguno")
    s.set_defaults(func=cmd_marcadores)

    s = sub.add_parser("referencias", help="cruzar citas [R###] con el registro")
    s.add_argument("ruta")
    s.add_argument("--registro", required=True)
    s.add_argument("--estricto", action="store_true", help="código 1 también por no verificadas o no citadas")
    s.set_defaults(func=cmd_referencias)

    s = sub.add_parser("calc", help="cálculos de libro con la cadena completa")
    cs = s.add_subparsers(dest="tipo", required=True)
    d = cs.add_parser("dispersion"); d.add_argument("--T", type=float, required=True, help="periodo (s)"); d.add_argument("--h", type=float, required=True, help="profundidad (m)")
    h = cs.add_parser("hudson")
    h.add_argument("--H", type=float, required=True, help="altura de ola de cálculo (m)")
    h.add_argument("--KD", type=float, required=True, help="coeficiente de estabilidad (de la fuente)")
    h.add_argument("--rho-r", dest="rho_r", type=float, required=True, help="densidad del material (kg/m³)")
    h.add_argument("--rho-w", dest="rho_w", type=float, required=True, help="densidad del agua (kg/m³)")
    h.add_argument("--cot", type=float, required=True, help="cotangente del talud")
    lo = cs.add_parser("losada")
    lo.add_argument("--H", type=float, required=True, help="altura de ola de cálculo (m)")
    lo.add_argument("--T", type=float, required=True, help="periodo de cálculo (s)")
    lo.add_argument("--cot", type=float, required=True, help="cotangente del talud")
    lo.add_argument("--psi", type=float, help="función de estabilidad ψ leída del ábaco; sin ella solo calcula Ir")
    lo.add_argument("--rho-r", dest="rho_r", type=float, required=True, help="densidad del material (kg/m³)")
    lo.add_argument("--rho-w", dest="rho_w", type=float, required=True, help="densidad del agua (kg/m³)")
    r = cs.add_parser("riesgo")
    r.add_argument("--L", type=float, required=True, help="vida útil (años)")
    r.add_argument("--T", type=float, help="periodo de retorno (años)")
    r.add_argument("--P", type=float, help="probabilidad de excedencia en la vida útil (0-1)")
    s.set_defaults(func=cmd_calc)

    a = p.parse_args(argv)
    return a.func(a)


if __name__ == "__main__":
    sys.exit(main())
