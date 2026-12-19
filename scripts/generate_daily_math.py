#!/usr/bin/env python3
"""Generate daily math theorem SVG cards (light & dark) for Ray Tian's GitHub profile."""

from __future__ import annotations

import datetime
import html
from pathlib import Path

OUT_DIR = Path("assets")

THEOREMS = [
    (
        "Euler's Product Formula",
        "Number Theory · 1737",
        "∑_{n=1}^∞ 1/n^s  =  ∏_{p prime} 1 / (1 − p^(−s))   (Re(s) > 1)",
        "Links the Riemann zeta function directly to the distribution of prime numbers.",
    ),
    (
        "Fermat's Little Theorem",
        "Modular Arithmetic · 1640",
        "a^(p−1)  ≡  1  (mod p)   for any prime p and gcd(a, p) = 1",
        "A cornerstone of modern primality testing, cryptography, and finite fields.",
    ),
    (
        "Euclid's Infinitude of Primes",
        "Number Theory · c. 300 BC",
        "Given primes p₁, …, pₖ, the integer N = p₁·p₂···pₖ + 1 has a prime factor not in the list.",
        "One of the oldest and cleanest proofs by contradiction in all of mathematics.",
    ),
    (
        "Divisor-Count Inequality (OEIS A340896)",
        "Divisor Functions · Formalized in Lean 4",
        "τ(n²)  <  2·τ(n)   ⟺   n is a prime power (including n = 1)",
        "One prime factor keeps (2e+1)/(e+1) < 2; two or more force the ratio above 2.",
    ),
    (
        "Chinese Remainder Theorem",
        "Algebra & Number Theory",
        "If gcd(m₁, m₂) = 1, then  ℤ / (m₁m₂)ℤ  ≅  (ℤ / m₁ℤ) × (ℤ / m₂ℤ)",
        "Decomposes modular systems into independent prime-power components.",
    ),
    (
        "Bézout's Identity",
        "Elementary Number Theory",
        "For any integers a, b (not both 0), ∃ x, y ∈ ℤ  such that  ax + by = gcd(a, b).",
        "The engine behind modular inverses and the Extended Euclidean Algorithm.",
    ),
    (
        "Euler's Polyhedron Formula",
        "Topology & Graph Theory · 1752",
        "V − E + F  =  2   for every connected planar graph or convex polyhedron.",
        "A topological invariant that birthed algebraic topology and Euler characteristic.",
    ),
    (
        "Cauchy–Schwarz Inequality",
        "Linear Algebra & Analysis",
        "|⟨u, v⟩|²  ≤  ⟨u, u⟩ · ⟨v, v⟩   with equality iff u and v are linearly dependent.",
        "Underpins correlation bounds, Hilbert spaces, and quantitative portfolio risk.",
    ),
    (
        "Wilson's Theorem",
        "Number Theory · 1770",
        "(p − 1)!  ≡  −1  (mod p)   ⟺   p is prime   (for p > 1)",
        "An exact algebraic characterization of prime numbers via factorial residues.",
    ),
    (
        "Pigeonhole Principle",
        "Combinatorics · Dirichlet, 1834",
        "If n + 1 objects are placed into n boxes, at least one box contains ≥ 2 objects.",
        "Deceptively simple—yet proves rational approximations and Ramsey bounds.",
    ),
    (
        "Fundamental Theorem of Arithmetic",
        "Number Theory",
        "Every integer n > 1 factors uniquely as  n = p₁^(e₁) · p₂^(e₂) ··· pₖ^(eₖ).",
        "Turns multiplicative functions like τ(n) and σ(n) into prime-power products.",
    ),
    (
        "Jensen's Inequality",
        "Convex Analysis & Probability",
        "f(E[X])  ≤  E[f(X)]   for every convex function f and integrable random variable X.",
        "Explains why volatility hurts geometric returns and underpins KL divergence.",
    ),
    (
        "Lagrange's Theorem",
        "Group Theory · 1771",
        "For any finite group G and subgroup H ≤ G,  |H| divides |G|.",
        "Unifies Fermat's Little Theorem and Euler's totient theorem in one line.",
    ),
    (
        "Stirling's Approximation",
        "Asymptotic Analysis · 1730",
        "n!  ~  √(2πn) · (n / e)^n   as n → ∞",
        "Connects discrete factorials with continuous exponentials and Gaussian tails.",
    ),
]

THEMES = {
    "light": {
        "file": "daily-math-light.svg",
        "bg": "#f8fafc",
        "border": "#e2e8f0",
        "eyebrow": "#1d4ed8",
        "meta": "#64748b",
        "title": "#0f172a",
        "eq_bg": "#eff6ff",
        "eq_border": "#bfdbfe",
        "eq": "#1e3a8a",
        "note": "#475569",
    },
    "dark": {
        "file": "daily-math-dark.svg",
        "bg": "#161b22",
        "border": "#30363d",
        "eyebrow": "#7cc4ff",
        "meta": "#94a3b8",
        "title": "#f8fafc",
        "eq_bg": "#0f172a",
        "eq_border": "#1e3a5f",
        "eq": "#bae6fd",
        "note": "#cbd5e1",
    },
}


def render_card(today: datetime.date, theorem: tuple[str, str, str, str], t: dict[str, str]) -> str:
    title, field, eq, note = [html.escape(s) for s in theorem]
    date_str = today.strftime("%Y-%m-%d")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 156" width="840" height="156" role="img" aria-label="Daily Math: {title}">
  <defs>
    <style>
      .eyebrow {{ font: 600 10.5px/1 ui-monospace, SFMono-Regular, Menlo, monospace; fill: {t['eyebrow']}; letter-spacing: 0.08em; }}
      .meta {{ font: 500 11.5px/1 ui-monospace, SFMono-Regular, Menlo, monospace; fill: {t['meta']}; }}
      .title {{ font: 700 20px/1.2 Georgia, "Iowan Old Style", serif; fill: {t['title']}; }}
      .eq {{ font: 600 14px/1 ui-monospace, SFMono-Regular, Menlo, monospace; fill: {t['eq']}; }}
      .note {{ font: 500 13px/1.3 -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; fill: {t['note']}; }}
    </style>
  </defs>
  <rect x="1" y="1" width="838" height="154" rx="12" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2"/>
  <text x="24" y="28" class="eyebrow">DAILY MATH · {field.upper()}</text>
  <text x="816" y="28" text-anchor="end" class="meta">{date_str}</text>
  <text x="24" y="58" class="title">{title}</text>
  <rect x="24" y="72" width="792" height="38" rx="8" fill="{t['eq_bg']}" stroke="{t['eq_border']}" stroke-width="1"/>
  <text x="40" y="96" class="eq">{eq}</text>
  <text x="24" y="134" class="note">{note}</text>
</svg>
"""


def main() -> None:
    today = datetime.date.today()
    idx = today.toordinal() % len(THEOREMS)
    theorem = THEOREMS[idx]
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for name, theme in THEMES.items():
        path = OUT_DIR / theme["file"]
        path.write_text(render_card(today, theorem, theme), encoding="utf-8")
        print(f"Wrote {path}: {theorem[0]}")


if __name__ == "__main__":
    main()
