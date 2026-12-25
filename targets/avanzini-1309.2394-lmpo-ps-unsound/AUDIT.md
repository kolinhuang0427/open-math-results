# Blind Independent Audit (Pass 2): `avanzini-1309.2394-lmpo-ps-unsound`

- **Auditor:** `audit-5` (strictly blind Pro auditor; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, the pure-OA *LMCS* 2013 VoR PDF, `arXiv:1309.2394` PDF/source `paper.tex` + `pop.sty`, `arXiv:1201.2553` `experiments.tex`/`motivation.tex`, and the authors' `mzini/TcT` `source/Tct/Method/PopStar.hs`; did not read `notes/` or prior scout/prover board posts).
- **Primary Source Verified:** Martin Avanzini and Georg Moser, *Polynomial Path Orders*, *Logical Methods in Computer Science*, Vol. 9(4:9)2013, pp. 1–42 (`Submitted Oct. 24, 2012`, `Published Oct. 31, 2013`), `DOI: 10.2168/LMCS-9(4:9)2013`, pure-OA VoR PDF `https://lmcs.episciences.org/807/pdf` (`/tmp/avanzini_lmcs2013.pdf`, 42 pages, license **`CC-BY-ND 2.0`** on p. 42), which is **byte-for-byte identical** to `arXiv:1309.2394` PDF (`/tmp/avanzini_arxiv.pdf`, 484K).
- **Verdict:** **`PASS`** (Pass 2 — all 3 Pass-1 blocking defects verified fixed; 0 remaining defects).

---

## 1. Pass-2 Verification of All Pass-1 Fixes

Re-read `TARGET.md` (34 lines) and `COUNTEREXAMPLE.md` (127 lines) in full and checked via `git status` and `grep`:
1. **Blocking Fix 1 (`CC-BY` → `CC-BY-ND 2.0`):** Confirmed fixed in `TARGET.md:12` (`open_access: true (LMCS diamond OA, CC-BY-ND 2.0 on VoR p. 42)`) plus `vor_url: https://lmcs.episciences.org/807/pdf` at `TARGET.md:8`.
2. **Blocking Fix 2 (6 raw `\ref{...}` macros → rendered VoR numbers):** Confirmed all 6 raw `\ref{...}` macros and internal clause refs replaced cleanly with rendered *LMCS* VoR numbers (`Definitions 3.1, 3.3, 3.4(1), 3.5(2)–(3), 7.1`; `Examples 1.2, 7.3`; `§8.1, VoR p. 33`; `§9, VoR p. 38`); `grep` confirms 0 leftover `\ref{`.
3. **Blocking Fix 3 (Example 1.2 rule 27 `P(...)` → `\mathsf{+}(...)`):** Confirmed fixed in `COUNTEREXAMPLE.md:20` (`\mathsf{+}(\mathrm{bin}(x,\mathrm{s}(y)),\mathrm{bin}(x,y))`, matching `pop.sty:326` and VoR p. 4).
4. **Hygiene:** `verify.py` untouched, bare `status: candidate` preserved, `verify.py` re-ran cleanly (exit `0`).

---

## 2. Primary-Source Statement & Mathematical Audit

### Primary-Source Verbatim Match
- **VoR §9 p. 38 (`paper.tex:4127–4128`):** Exact verbatim match: *"LMPO could benefit from parameter substitution, we conjecture that the resulting order is still sound for $\mathsf{FP}$."*
- **Earlier open statement (`arXiv:1201.2553`, `experiments.tex:40`):** Exact verbatim match: *"Whether this extension is also possible for LMPO remains currently unknown."*
- **Definitions checked verbatim:** Safe mapping (Def. 3.1, p. 10), safe equivalence `s~` (Def. 3.2, p. 10), admissible precedence (Def. 3.3, p. 11), auxiliary order `>pop` (`gsq`, Def. 3.4, p. 11), $\mathrm{POP}^*$ (Def. 3.5, p. 11), $\mathrm{POP}^*_{\mathrm{ps}}$ (Def. 7.1, p. 31), and the authors' `mzini/TcT` `source/Tct/Method/PopStar.hs` (lines 218–221, 281–284, 384–395, 534–612, cited in §9 p. 37 footnote 7).

### Line-by-Line Mathematical Verification of `COUNTEREXAMPLE.md`
1. **Structural properties of $\mathcal{R}_{\mathrm{gen}}$:** Confirmed disjoint $\mathcal{D}/\mathcal{C}$, valid safe mapping (Def. 3.1), admissible strict-on-$\mathcal{D}$ precedence (Def. 3.3), constructor TRS, left-linear, non-overlapping (orthogonal, hence confluent), simply typed over 4 disjoint sorts (`Nat, Bool, List, Tree`), completely defined on well-typed ground terms, and terminating (strictly oriented by RPO with left-to-right lexicographic status on `gen`, every basic term reaches a unique constructor normal form).
2. **Orientation in $\mathrm{LMPO}_{\mathrm{ps}}$:** Verified every rule line-by-line under both the paper's multiset extension (Defs. 3.5 + 7.1 dropping the at-most-one restriction) and the exact `TcT` `PopStar.hs` encoding (`allowMR=True`, `allowPS=True`, `forcePROD=True`, both `wsc=False` and `wsc=True`):
   - **(R1)** `main(x;) > gen(x; T, F, nil)`: Def. 3.5(2) with `main > gen`; `main(x;) >_pop x` by Def. 3.4(1) (compatible even with weak safe composition); nullary constructors `T, F, nil < main`.
   - **(R2)** `gen(0; b0, b1, env) > leaf(; env)`: Def. 3.5(2) with `gen > leaf`, `s > env` by Def. 3.5(1).
   - **(R3)** `gen(s(x); b0, b1, env) > node(; t0, t1)`: Def. 3.5(2) with `gen > node` (two recursive safe args permitted since `LMPO` drops at-most-one); for each $t_i$, Def. 7.1(3) with `gen ~ gen`, single normal arg `s(x) > x` (multiset = product = lexicographic), safe args `b0, b1, cons(b_i, env)` all in $\mathcal{T}(\mathcal{F}_{\prec \mathrm{gen}}, \mathcal{V})$ and strictly dominated by $s$ via Def. 3.5(1)–(2).
3. **Normal form, maximally shared DAG size, tree size, derivation length, and $\notin \mathsf{FP}$:**
   - Induction on $k$ verifies $\mathrm{gen}(\mathrm{s}^k(\mathrm{0}), \mathrm{T}, \mathrm{F}, e) \to^+ B(k, e)$ and unique normal form $N_n = B(n, \mathrm{nil})$ of $\mathrm{main}(\mathrm{s}^n(\mathrm{0}))$.
   - For $n \ge 1$, $\mathrm{Sub}(N_n)$ is the disjoint union (by root constructor) of: (1) all list terms $\langle w \rangle$ with $|w| \le n$ ($2^{n+1} - 1$), (2) $\{\mathrm{T}, \mathrm{F}\}$ ($2$), (3) all $2^n$ distinct leaves $\mathrm{leaf}(\langle w \rangle)$ ($2^n$), and (4) all internal `node` subterms $B(n - d, \langle v \rangle)$ for $0 \le d < n, v \in \{\mathrm{T}, \mathrm{F}\}^d$ ($2^n - 1$, pairwise distinct by height $n-d$ and leftmost-leaf prefix $v$). Total $= (2^{n+1} - 1) + 2 + 2^n + (2^n - 1) = 4 \cdot 2^n$ (and $2$ for $n = 0$).
   - Tree size: $2^n(2n + 2) + (2^n - 1) = (2n + 3)2^n - 1$. Innermost derivation length: $1 + (2^{n+1} - 1) = 2^{n+1}$.
   - On unary input $\mathrm{s}^n(\mathrm{0})$ of size $n + 1$, even the maximally shared DAG representation of $N_n$ has size $4 \cdot 2^n = \Omega(2^n)$ (not even polynomially balanced in the sense of VoR §2.1 p. 6), so the computed function is unconditionally outside $\mathsf{FP}$ (and $\mathsf{FNP}$), disproving the conjecture.

---

## 3. Computational Verification

### A. Author's Verifier (`verify.py`)
Re-ran `.venv/bin/python -B -W error -u targets/avanzini-1309.2394-lmpo-ps-unsound/verify.py` in Pass 2 (exit code `0`); verbatim stdout:
```
AST_CLEAN lines=754
STRUCTURAL_CHECKS_PASSED
ORDER POP*: R_gen=False R_gen2=False ex:RSrev=False ex:RS2=False
ORDER POP*_ps: R_gen=False R_gen2=False ex:RSrev=True ex:RS2=False
ORDER LMPO_mul: R_gen=False R_gen2=False ex:RSrev=False ex:RS2=True
ORDER LMPO_prod: R_gen=False R_gen2=False ex:RSrev=False ex:RS2=True
ORDER LMPOps_mul: R_gen=True R_gen2=True ex:RSrev=True ex:RS2=True
ORDER LMPOps_tct: R_gen=True R_gen2=True ex:RSrev=True ex:RS2=True
UNSHARED_REWRITE_PASSED n=0..8
DAG n=0 leaves=1 dag_nodes=2 tree_size=2 steps=2
DAG n=1 leaves=2 dag_nodes=8 tree_size=9 steps=4
DAG n=2 leaves=4 dag_nodes=16 tree_size=27 steps=8
DAG n=3 leaves=8 dag_nodes=32 tree_size=71 steps=16
DAG n=4 leaves=16 dag_nodes=64 tree_size=175 steps=32
DAG n=5 leaves=32 dag_nodes=128 tree_size=415 steps=64
DAG n=6 leaves=64 dag_nodes=256 tree_size=959 steps=128
DAG n=7 leaves=128 dag_nodes=512 tree_size=2175 steps=256
DAG n=8 leaves=256 dag_nodes=1024 tree_size=4863 steps=512
DAG n=9 leaves=512 dag_nodes=2048 tree_size=10751 steps=1024
DAG n=10 leaves=1024 dag_nodes=4096 tree_size=23551 steps=2048
ALL_CHECKS_PASSED
```

### B. Independent Zero-Shared-Code Verifier (`/tmp/audit_avanzini.py`)
Ran `.venv/bin/python -B -W error -u /tmp/audit_avanzini.py` (AST zero `float`/`complex`/`Div`/`FloorDiv`, direct translation of `mzini/TcT` `PopStar.hs` lines 534–612 across all 16 combinations `(allow_mr, allow_ps, pext, wsc) ∈ {False, True}⁴`, confluent innermost/outermost/random rewrites for $n=0..6$, exact DAG/tree/step check up to $n=11$; exit code `0`); verbatim stdout:
```
INDEPENDENT_AVANZINI_AUDIT_DONE ast_ok=True all16_tct_modes_ok=True confluent_n0_6_ok=True dag_n0_11_ok=True elapsed=0.05s
```

---

## 4. Final Verdict

**`PASS`** — The conjecture of Avanzini and Moser (*LMCS* 2013, §9 p. 38) that $\mathrm{LMPO}$ with parameter substitution remains sound for $\mathsf{FP}$ is cleanly and unconditionally disproved by $\mathcal{R}_{\mathrm{gen}}$, all primary-source metadata/numbering matches the byte-identical *LMCS* 9(4:9)2013 VoR & `arXiv:1309.2394` PDF, and both `verify.py` and the independent zero-shared-code verifier pass cleanly. Ready for Gate 3 novelty sweep (`watch-1`).
