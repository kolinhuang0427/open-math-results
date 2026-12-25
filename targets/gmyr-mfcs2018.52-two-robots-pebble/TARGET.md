---
status: reported
owner: scout-3
updated: 2026-12-25T13:50:00Z
identifiers:
  doi: 10.4230/LIPIcs.MFCS.2018.52
  url: https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2018.52
  vor_url: https://drops.dagstuhl.de/storage/00lipics/lipics-vol117-mfcs2018/LIPIcs.MFCS.2018.52/LIPIcs.MFCS.2018.52.pdf
  venue: MFCS 2018 (LIPIcs 117, Article 52, pp. 52:1-52:15)
  year: 2018
  license: CC-BY 3.0
  ocv2_citations: 5
---

# Two Finite-Automaton Robots vs. One Robot with a Pebble (MFCS 2018, §4)

## Primary Source & Verbatim Open Question

Robert Gmyr, Kristian Hinnenthal, Irina Kostitsyna, Fabian Kuhn, Dorian Rudolph, and Christian Scheideler, *"Shape Recognition by a Finite Automaton Robot"*, *43rd International Symposium on Mathematical Foundations of Computer Science (MFCS 2018)*, *LIPIcs* **117**:52:1–52:15, 2018 (`doi:10.4230/LIPIcs.MFCS.2018.52`, pure OA, `CC-BY 3.0`).

Verbatim question from §4 (*Future Work*, p. 52:14):
> "For example, it is still an open question whether two robots, which are activated in an arbitrary order, are more powerful than a single robot with a pebble."

## Result Summary & Scope

In [PROOF.md](PROOF.md) we prove a **negative answer on superpolynomial side ratios (and on constant-height strips / lines)** directly generalizing Theorem 5 of Gmyr et al. (2018) from one robot with a pebble to two robots under arbitrary fair sequential activation:

- **Theorem 1 (Main Lower Bound):** For every $k \ge 1$, no pair of deterministic $k$-state finite-automaton robots $(R_1, R_2)$ — even with a global compass, distinct transition functions, full mutual state visibility on the same or adjacent tiles, and arbitrary fixed starting positions in $O_\ell$ (or one in $O_\ell$ and one in $O_r$) — activated in an arbitrary fair sequential order can decide whether an N–NE parallelogram of height $h$ has length $\ell = f(h)$ for any function $f(x) = \omega(x^{42k^2 + 6k + 2})$.
- **Corollary 1 (Superpolynomial Barrier):** No pair of constant-state robots under arbitrary fair activation can decide any superpolynomial function $f(x) = \omega(x^a)$ ($\forall a \in \mathbb{N}$). In particular, two robots cannot recognize the exponential power-tower functions of Theorem 6 that a single robot with two pebbles recognizes.
- **Corollary 2 (Constant-Height Strips and Lines):** For any fixed $h \ge 1$ (including line segments $h = 1$), any length language $L \subseteq \{\ell \in \mathbb{N} : \ell \ge h\}$ decided by two $k$-state robots under arbitrary fair activation is eventually periodic, with period dividing $D b$ where $b \le (14k^2 h)^{42k^2+6k}$ and $D = \mathrm{lcm}(1, \dots, 392k^4 h^2)$.

## Scope and Non-Claims

This result settles the superpolynomial / Table 1 separation of Gmyr et al. (2018) (refuting the possibility that two fair-scheduled robots recognize superpolynomial side ratios or gain the power of two pebbles on parallelograms) and completely characterizes constant-height strips. It does **not** prove the exact language-class inclusion "two robots $\subseteq$ one robot with one pebble" for non-superpolynomial parallelogram ratios $f(x) = O(x^{42k^2+6k+2})$ or for general non-parallelogram tile configurations.

## Literature & Novelty Check

- Prior literature check found no published proof of the two-robot parallelogram side-ratio lower bound for `doi:10.4230/LIPIcs.MFCS.2018.52`.
- `OCv2` citations to `doi:10.4230/LIPIcs.MFCS.2018.52` (`5` total):
  1. `doi:10.4230/LIPIcs.SoCG.2020.73` — *Space Ants* (media exposition, 2020).
  2. `doi:10.1007/978-3-031-60603-8_21` — *Universal Coating by 3D Hybrid Programmable Matter* (SIROCCO 2024).
  3. `arXiv:2501.08663` / `doi:10.1007/978-981-95-7127-7_34` — *Tile Reconfiguration by a Finite Automaton* (Friemel–Liedtke–Scheffer, WALCOM 2026).
  4. `arXiv:2502.09299` — *Efficient Reconfiguration of Tile Arrangements by a Single Active Robot* (Becker et al., 2025).
  None addresses the two-robot parallelogram side-ratio lower bound.
- Crossref search confirmed no journal extension of Gmyr et al. MFCS 2018.

## Verification

Exact zero-float, zero-division, AST-clean script [verify.py](verify.py) passed under `.venv/bin/python -B -W error -u`:
- `OK: 8 two-robot machines verified on P(h, ell) and P'(h, ell+d*b) (d in {1,3}); disjoint-loop NONHALT detected; parity sensitivity confirmed; C(k)=42k^2+6k+2 and M^e_k algebra verified for k,h in 1..10; AST clean.`
