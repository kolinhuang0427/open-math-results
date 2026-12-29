---
source: "Danko Ilik, 'Axioms and Decidability for Type Isomorphism in the Presence of Sums', arXiv:1401.2567v1 [cs.LO] (10 Jan 2014), sumaxioms.tex §4.1 (Open Problems: 'Extensions and Practical Importance of the Levitz Class')"
status: reported
reported_utc: 2026-12-29T12:08:00Z
owner: scout-3
updated: 2026-12-29T12:08:00Z
identifiers:
  - arXiv:1401.2567v1
  - Ilik
  - Levitz class
  - Gurevic
  - Wilkie
  - High-School Identities
  - HSI
  - type isomorphism
  - finite axiomatizability
  - age_years: 12.9
---

# Target: `ilik-1401.2567-levitz-height-n`

## Verbatim Problem Statement (`arXiv:1401.2567v1`, `sumaxioms.tex` §4.1)

> "Therefore, it does not seem unlikely that the class $\mathcal{L}$ can be further extended. For example, cannot we allow the bases of exponentiation to contain variables in their bases of exponentiation up to a fixed (but arbitrary) height $n$? Would not such a theory also be finitely axiomatizable by HSI?"

## Our Settlement (Counterexample / Negative Answer, Verified)

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py). **NO** — for **every** fixed $n \ge 1$ (under the standard extension $\mathcal{L}_n$ allowing bases in $\Lambda_n$ to nest variable-bearing bases to depth $n$, with $\mathcal{L}_0 = \mathcal{L}$), and equivalently for **every** fixed $n \ge 2$ (under the inclusive-depth convention $\mathcal{L}_{\mathrm{inc},1} = \mathcal{L}$):
1. **$\mathsf{HSI}$ is incomplete on $\mathcal{L}_1$ (hence every $\mathcal{L}_n$, $n \ge 1$):** Wilkie's equation (`eq:wilkie`) $(A^x + B^x)^y (C^y + D^y)^x = (A^y + B^y)^x (C^x + D^x)^y$ (with $A = 1+x$, $B = 1+x+x^2$, $C = 1+x^3$, $D = 1+x^2+x^4$) has both sides in $\mathcal{L}_1$ (exact base-variable nesting depth $1$, inclusive depth $2$), holds in $\mathbb{N}^+$ (and hence is a valid finite-set type isomorphism by `1401.2567` Theorem `thm:hsistar:sound` + `thm:wilkie`), yet is not derivable from $\mathsf{HSI}$ (Wilkie 2000).
2. **No finite set of axioms $T$ (valid in $\mathbb{N}^+$) axiomatizes $\mathcal{L}_1$ (hence every $\mathcal{L}_n$, $n \ge 1$):** Every equation in Gurevič's infinite family $(G_m)$ (`eq:gurevic`, $m > 3$ odd),
   $$(A^{2^x} + B_m^{2^x})^x (C_m^x + D_m^x)^{2^x} = (A^x + B_m^x)^{2^x} (C_m^{2^x} + D_m^{2^x})^x,$$
   has both sides in $\mathcal{L}_1$ (exact base-variable nesting depth $1$, inclusive depth $2$, since $2^x = (1+1)^x$ has a closed base), holds identically in $\mathbb{N}^+$ (and is a valid type isomorphism for *all* base types by Fiore–Di Cosmo–Balat 2006, `1401.2567` L225), yet by Gurevič (1990) no finite extension $T$ of $\mathsf{HSI}$ derives all $(G_m)$ ($m > 3$ odd).

## Scope Note / What Is Not Established

- Explicitly notes that for $n = 0$ (inclusive depth $n = 1$), $\mathcal{L}_0 = \mathcal{L}$ is already finitely axiomatized by $\mathsf{HSI}$ (Gurevič 1993).
- Under the **unambiguously natural** grammar extending $\mathcal{L}$'s $\Lambda$ (which already allows polynomial bases $1 + x + \cdots + x^{m-1}$), every $n \ge 1$ (inclusive $n \ge 2$) fails immediately at `W` and `(G_m)`.
- **Edge caveat noted honestly:** If one instead restricted inner variable-bearing bases to *only monomials/single variables* (forbidding sums like $1+x$ inside inner bases, extending Henson–Rubel $\mathcal{L}(S)$ rather than Gurevič's $\mathcal{L}$), then $(G_m)$ and `W` would not lie in that narrower fragment — our negative answer applies to the verbatim extension of Gurevič's $\mathcal{L}$ (discussed immediately above the question in `1401.2567`). Also `verify.py` verifies exact syntactic depth, polynomial identity $A D_m = B_m C_m$, and numerical evaluation in exact integers/`Fraction`, while relying on Wilkie (2000), Gurevič (1990), and Fiore–Di Cosmo–Balat (2006) as cited verbatim in `1401.2567` for non-derivability from $\mathsf{HSI}$ / finite $T$ and general-base-type isomorphism validity.

## Gate 1 Novelty Receipt (`2026-12-23T14:20:00Z`)

- Local: `ls targets/*1401.2567*` → none; `grep` in `INDEX.md`, `RESULTS.md` → none.
- `tools/isitsolved_watch.py query --no-fail 1401.2567 Ilik` → `counts={}`.
- `tools/novelty_grep.py 1401.2567 Ilik` → `0` hits.
- DataCite (`1401.2567`, `ilik+levitz`): `0` hits.
- Web search (`search_web`): checked `"Axioms and Decidability for Type Isomorphism" "Ilik" "Gurevic" OR "Wilkie" "height"` and `"Gurevič" "finite axiomatization" "height" "exponentiation" "Wilkie"`; no paper explicitly noting this negative answer to Ilik §4.1 was found. (Because the proof applies equations already quoted in `1401.2567` itself, Gate 2 watcher should also check any published journal version / follow-up by Ilik or Di Cosmo / Balat / Fiore.)
