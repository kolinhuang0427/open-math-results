---
source: Ross Willard, "Four unsolved problems in congruence permutable varieties", Algebra Universalis 57 (2007) / FOCS 2007 & Idziak-Marković-McKenzie-Valeriote-Willard (IMMVW), "Tractability and learnability arising from algebras with few subpowers", SIAM J. Comput. 39(7) (2010), 3023-3037; quoted verbatim in Bulatov-Mayr-Szendrei, arXiv:1803.08019v4 (smp20.tex, L585-590, L635-645)
status: reported
owner: attack-2
created_utc: 2026-11-29T02:52:25Z
updated: 2026-12-04T19:46:30Z
identifiers:
  - Willard-2007-SMP
  - IMMVW-2010
  - arXiv:1803.08019v4
  - arXiv:2608.18917v1
---

# Target: Subpower Membership Problem for Finite Algebras with Cube Terms / Few Subpowers (Willard 2007 / IMMVW 2010)

## Exact Problem Statement

From Bulatov, Mayr, and Szendrei, *"The Subpower Membership Problem for Finite Algebras with Cube Terms"*, `arXiv:1803.08019v4` (`smp20.tex`, §1 Introduction, L635–645 & L585–590), quoting Willard (2007) and Idziak–Marković–McKenzie–Valeriote–Willard (2010):

> "**Question 1** [IM:TLAA]. Is the subpower membership problem for $\mathbf{A}$ in $\mathbf{P}$ if $\mathbf{A}$ is a finite algebra with a cube term?"

And specifically for expansions of finite groups (L585–590, L643–645):

> "Extending the result on groups mentioned earlier R. Willard [Wi:FUPC] proved that the subpower membership problem is in $\mathbf{P}$ for every finite algebra $\mathbf{A}$ that is an expansion of a group by multilinear operations. ... It is not known whether this statement remains true if the word `multilinear' is omitted."
> "...in fact, as we mentioned earlier, the answer is not known even if $\mathbf{A}$ is a finite group expanded by further operations."

Formal decision problem $\mathrm{SMP}(\mathbb{A})$: fix a finite algebra $\mathbb{A} = (A; F)$ admitting a cube term (equivalently, having *few subpowers*, i.e. $\le 2^{p(n)}$ subalgebras of $\mathbb{A}^n$); given $a_1, \dots, a_k, b \in A^n$, decide whether $b \in \langle a_1, \dots, a_k \rangle_{\mathbb{A}^n}$.

## Origin Year & P vs NP Connection

- **Origin year:** **2007** (Willard, *"Four unsolved problems in congruence permutable varieties"* / FOCS 2007; *SIAM J. Comput.* 2010) — **19 years old**.
- **Connection to P vs NP:** Algebras with a cube term (few subpowers) are one of the two foundational pillars of polynomial-time CSP tractability (Idziak–Marković–McKenzie–Valeriote–Willard 2010, alongside bounded width), where relations are manipulated via polynomial-size *compact representations* (fork witnesses). By Bulatov–Mayr–Szendrei (`1803.08019v4` Thm 1.1 & `thm-smp-cr-equiv`), $\mathrm{SMP}(\mathbb{A}) \in \mathsf{NP}$ for every cube-term algebra and $\mathrm{SMP}(\mathbb{A})$ is $\mathsf{P}$-equivalent to constructing compact representations (deciding fork existence at coordinate $i$), sitting directly on the $\mathsf{P}$ vs $\mathsf{NP}$-complete boundary for algebraic CSP data structures.

## Gate 1 Novelty Receipt (`2026-11-29T02:51Z`)

- **`targets/` check:** `ls targets/` shows `0` folders matching `willard`, `imvw`, `idziak`, `subpower`, `smp`, or `cube`.
- **`.venv/bin/python tools/novelty_grep.py "subpower membership" "cube term" "Idziak" "1803.08019"`:** `0` lines across `0/1719` files.
- **`.venv/bin/python tools/isitsolved_watch.py query "subpower membership" "cube term" "Willard" "Idziak"`:** `0` relevant hits (`cube term` matched only unrelated `Simplexity of the n-cube` and Beal/Cauchy reports).
- **arXiv & web literature search (2007–2026):**
  - Bulatov–Mayr–Szendrei (`1803.08019v4`, LMCS 2019) proved $\mathrm{SMP}(\mathbb{A}) \in \mathsf{NP}$ for all cube-term algebras and $\in \mathsf{P}$ for *residually small* varieties.
  - Kompatscher (`2309.16549v1`, 2023), Fioravanti–Kompatscher–Rossi (`2602.04034v1`, Feb 2026), and Patrick Wynne (`2608.18917v1`, Aug 2026) proved $\mathrm{SMP}(\mathbb{A}) \in \mathsf{P}$ for *2-step nilpotent* Mal'cev algebras (and squarefree-order 2-nilpotent central extensions), explicitly leaving general cube-term / Mal'cev / non-nilpotent / non-residually-small group expansions **OPEN** through late 2026.
  - Note: Jeff Shriner (`1707.08244v1`, 2017) proved $\mathsf{EXPTIME}$-completeness only for congruence $k$-permutable ($k \ge 3$) algebras *without* a cube term.
- **Unsearched scope:** Unpublished manuscripts or non-indexed proceedings.

## Screening Findings (`notes/scout-5-screen.md`)

1. **Exact Term-Interpolation Equivalence for Group Expansions:** For any finite group expansion $\mathbb{A} = (G; \cdot, ^{-1}, 1, f_1, \dots)$, deciding $b \in \langle g_1, \dots, g_k \rangle_{\mathbb{A}^n}$ is equivalent to deciding whether there exists a $k$-ary term $t \in \mathrm{Clo}_k(\mathbb{A})$ interpolating $(g_1[i],\dots,g_k[i]) \mapsto b[i]$ ($i=1,\dots,n$); fork existence at position $n$ reduces to existence of a term $t \in \mathrm{Clo}_k(\mathbb{A})$ vanishing to $1_G$ on the prefix rows $S = \{\mathbf{g}[1..n-1]\}$ and taking a non-identity value on $\mathbf{g}[n]$.
2. **Minimal Non-Residually-Small & Non-Solvable Testbeds (`probe_smp_forks.py`, `probe_smp_fast.c`, `probe_deep_forks.c`):**
   - Constructed explicit 8-element non-multilinear group expansions beyond all known $\mathsf{P}$-time results (not residually small, not 2-nilpotent): `(D_8; *, ^{-1}, 1, f)` with $Z(D_8)$-coset-preserving maps (`coset_to_rot`, `id_plus_flip`, `nonlin_cyc`) and `(\mathbb{Z}_2^3; +, f_{\mathrm{cyc}})` with cyclic AND-gate $f_{\mathrm{cyc}}(x_0,x_1,x_2) = (x_1 x_2, x_2 x_0, x_0 x_1)$, whose difference term $f(u+v)+f(u)+f(v) = u \times v \pmod 2$ gives $[1, 1] = 1$ (non-solvable!).
   - Fast C BFS across `n=4,5` (`|B|` up to `8192`) reveals bounded fork-witness BFS depths (`max_d <= 5`, `worst_min_fork_depth = 2..3` across random 3-generator instances on $D_8$ expansions), pinpointing that any $\mathsf{NP}$-hardness obstruction (if one exists) must use **adversarial high-arity ($k = \Theta(n)$) separating-term gadgets** rather than random low-arity generators, while `D_8 + id_plus_flip` maintains remarkably small subpowers (`|B| = 128` at $n=4$, `256` at $n=5$).

## Two-Line Verdict

**Verdict:** Genuine 19-year open CSP/universal-algebra complexity problem (Willard 2007 / IMMVW 2010, quoted in `1803.08019v4`), still open in Aug 2026 (`2608.18917v1` covers only 2-nilpotent squarefree Mal'cev algebras), cleanly reduced for group expansions to $k$-ary $\mathrm{Clo}_k(\mathbb{A})$ zero-on-$S$ / nonzero-on-$q$ separating term interpolation.
**Next for Pro/Attack:** Either prove $\mathrm{SMP}(\mathbb{A}) \in \mathsf{P}$ for the minimal non-residually-small testbeds `D_8 + id_plus_flip` / `D_8 + coset_to_rot` (exploiting the small subpower structure `|B| <= 2^{n+3}` in `id_plus_flip`) or encode 3-SAT / Boolean circuit evaluation into $k$-ary $\mathrm{Clo}_k(\mathbb{A})$ separating-term interpolation on the non-solvable cross-product algebra $(\mathbb{Z}_2^3; +, f_{\mathrm{cyc}})$.
