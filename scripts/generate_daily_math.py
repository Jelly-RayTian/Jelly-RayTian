#!/usr/bin/env python3
"""Update the native LaTeX Daily Math block in README.md."""

from __future__ import annotations

import datetime
import re
from pathlib import Path

README = Path("README.md")

THEOREMS = [
    (
        "Euler's Product Formula",
        "Number Theory · 1737",
        r"\sum_{n=1}^{\infty} \frac{1}{n^s} = \prod_{p\text{ prime}} \frac{1}{1 - p^{-s}} \quad (\operatorname{Re}(s) > 1)",
        "Links the Riemann zeta function directly to the distribution of prime numbers.",
    ),
    (
        "Fermat's Little Theorem",
        "Modular Arithmetic · 1640",
        r"a^{p-1} \equiv 1 \pmod{p} \quad \text{for prime } p \text{ and } \gcd(a, p) = 1",
        "A cornerstone of modern primality testing, cryptography, and finite fields.",
    ),
    (
        "Euclid's Infinitude of Primes",
        "Number Theory · c. 300 BC",
        r"N = \prod_{i=1}^{k} p_i + 1 \implies \exists\, p \mid N \text{ with } p \notin \{p_1, \dots, p_k\}",
        "One of the oldest and cleanest proofs by contradiction in all of mathematics.",
    ),
    (
        "Divisor-Count Inequality (OEIS A340896)",
        "Divisor Functions · Formalized in Lean 4",
        r"\tau(n^2) < 2\tau(n) \iff n = p^k \text{ for some prime } p \text{ and } k \ge 0",
        "One prime factor keeps (2e+1)/(e+1) < 2; two or more force the ratio above 2.",
    ),
    (
        "Chinese Remainder Theorem",
        "Algebra & Number Theory",
        r"\gcd(m_1, m_2) = 1 \implies \mathbb{Z}/(m_1 m_2)\mathbb{Z} \cong (\mathbb{Z}/m_1\mathbb{Z}) \times (\mathbb{Z}/m_2\mathbb{Z})",
        "Decomposes modular systems into independent prime-power components.",
    ),
    (
        "Bézout's Identity",
        "Elementary Number Theory",
        r"\forall\, a, b \in \mathbb{Z}\text{ (not both } 0\text{)},\ \exists\, x, y \in \mathbb{Z} \text{ such that } ax + by = \gcd(a, b)",
        "The engine behind modular inverses and the Extended Euclidean Algorithm.",
    ),
    (
        "Euler's Polyhedron Formula",
        "Topology & Graph Theory · 1752",
        r"V - E + F = 2",
        "A topological invariant for every connected planar graph or convex polyhedron.",
    ),
    (
        "Cauchy–Schwarz Inequality",
        "Linear Algebra & Analysis",
        r"\left|\langle u, v \rangle\right|^2 \le \langle u, u \rangle \langle v, v \rangle",
        "Underpins correlation bounds, Hilbert spaces, and quantitative portfolio risk.",
    ),
    (
        "Wilson's Theorem",
        "Number Theory · 1770",
        r"(p - 1)! \equiv -1 \pmod{p} \iff p \text{ is prime } (p > 1)",
        "An exact algebraic characterization of prime numbers via factorial residues.",
    ),
    (
        "Fundamental Theorem of Arithmetic",
        "Number Theory",
        r"n = \prod_{i=1}^{k} p_i^{e_i} \quad (\text{unique up to order for every } n > 1)",
        "Turns multiplicative functions like τ(n) and σ(n) into prime-power products.",
    ),
    (
        "Jensen's Inequality",
        "Convex Analysis & Probability",
        r"f\!\left(\mathbb{E}[X]\right) \le \mathbb{E}\!\left[f(X)\right] \quad (\text{for convex } f)",
        "Explains why volatility hurts geometric returns and underpins KL divergence.",
    ),
    (
        "Lagrange's Theorem",
        "Group Theory · 1771",
        r"H \le G \implies |H| \mid |G|",
        "Unifies Fermat's Little Theorem and Euler's totient theorem in one line.",
    ),
    (
        "Stirling's Approximation",
        "Asymptotic Analysis · 1730",
        r"n! \sim \sqrt{2\pi n}\left(\frac{n}{e}\right)^n \quad (n \to \infty)",
        "Connects discrete factorials with continuous exponentials and Gaussian tails.",
    ),
]


def main() -> None:
    today = datetime.date.today()
    title, field, latex, note = THEOREMS[today.toordinal() % len(THEOREMS)]
    block = (
        "<!-- BEGIN DAILY_MATH -->\n"
        f"> **{title}** · *{field}* · `{today.isoformat()}`\n"
        ">\n"
        f"> $${latex}$$\n"
        ">\n"
        f"> _{note}_\n"
        "<!-- END DAILY_MATH -->"
    )
    text = README.read_text(encoding="utf-8")
    updated, n = re.subn(
        r"<!-- BEGIN DAILY_MATH -->[\s\S]*?<!-- END DAILY_MATH -->",
        lambda _: block,
        text,
        count=1,
    )
    if n != 1:
        raise RuntimeError("Could not find DAILY_MATH markers in README.md")
    README.write_text(updated, encoding="utf-8")
    print(f"Updated README.md Daily Math: {title}")


if __name__ == "__main__":
    main()
