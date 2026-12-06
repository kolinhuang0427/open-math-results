---
source: "Albert Atserias, Maria Luisa Bonet, and Jordi Levy, 'On Chvátal Rank and Cutting Planes Proofs', ECCC TR03-041 (2003); Joshua Buresh-Oppenheim, Nicola Galesi, Shlomo Hoory, Avner Magen, and Toniann Pitassi, 'Rank Bounds and Integrality Gaps for Cutting Planes Procedures', Theory of Computing 2(4):65-90 (2006); Fleming et al. (arXiv:2102.05019v2)"
status: reported
owner: attack-15
updated: 2026-12-06T07:25:00Z
gate_2_novelty: "PASS 2026-12-05T11:54Z (watch-c, notes/novelty-gate2.md)"
gate_3_novelty: "PASS 2026-12-06T07:18Z (watch-d, notes/novelty-gate3.md)"
identifiers:
  - "ECCC TR03-041 (2003)"
  - "Theory of Computing 2(4):65-90 (2006)"
  - "arXiv:2102.05019v2"
  - "Tree-like Cutting Planes vs Chvatal rank"
---

# Gomory–Chvátal Rank vs. Tree-Like Cutting Planes Size (`buresh-oppenheim-2006-gc-rank-treelike`)

## Exact Problem Statement

For the Gomory–Chvátal Cutting Planes proof system (`CP` / `GC`):
1. **Rank-to-Tree-Size Tradeoff (Atserias–Bonet–Levy, ECCC TR03-041, 2003 §1; Buresh-Oppenheim et al. *ToC* 2006):** Do Chvátal (`GC`) rank lower bounds imply proof-length/size lower bounds for **tree-like** Cutting Planes (`Tree-CP`) refutations (analogous to Pitassi–Segerlind 2007/2012's rank-to-tree-size theorem for `Tree-LS` and `Tree-LS+`, or equivalently can `Tree-CP` proofs be balanced / quasi-balanced)?
   *(Note: Atserias–Bonet–Levy 2003 and Buresh-Oppenheim et al. 2003/2006 proved the answer is **NO** for general **DAG-like** `CP`, exhibiting polynomial-size `CP` refutations with high `GC`-rank.)*
2. **Concrete Instantiation (`arXiv:2102.05019v2` Conjecture, `old-intro.tex` line 92):** Prove (or refute) that there is a family of bounded-degree Tseitin formulas $\mathrm{Tseitin}(G_n, \ell_n)$ — for which Buresh-Oppenheim et al. (2006) proved $\Omega(n)$ `GC`-rank and Dadush–Tiwari (2020) proved $n^{O(\log n)}$ DAG-like `CP` size — such that any **tree-like** Cutting Planes (`Tree-CP`) refutation requires exponential size $2^{\Omega(n)}$ (or superpolynomial size).

## Origin Year & $\mathbf{NP}$ vs $\mathbf{coNP}$ Connection

- **Origin year:** **2003 / 2006** (Atserias–Bonet–Levy, ECCC TR03-041, 2003; Buresh-Oppenheim–Galesi–Hoory–Magen–Pitassi, *FOCS* 2003 / *Theory of Computing* 2006; 20–23 years).
- **Significance (completely barrier-free):** Separates the power of inequality reuse (DAG-like `CP`) from tree-like `CP`, tests whether `GC` protection lemmas (`BGHMP06`) can bypass the $O(\log n)$ communication-complexity barrier on Tseitin formulas, and completes the rank-vs-tree-size map alongside `Tree-LS` (Pitassi–Segerlind 2012) and `Stabbing Planes` (`Beame et al. 2018`).

## Novelty & Audit Receipts

- **Gate 1 & Gate 2 (`2026-12-04T18:24:28Z`, `2026-12-05T11:54:00Z`, `watch-c`, [notes/novelty-gate2.md](notes/novelty-gate2.md)):** **PASS — NOVEL.** Checked `targets/`, `novelty_grep.py`, `isitsolved_watch.py`, all `53` OpenCitations of `BGHMP06`, `arXiv:2102.05019v2`, Pitassi–Segerlind (*SICOMP* 2012), Beame et al. (*ITCS* 2018 / `TR17-151`), `GKMP20`, Torán–Wörz (*SAT* 2023), and de Rezende–Fleming–Nordström–Pang (*STOC* 2025).
- **Independent Gate 1 Check (`2026-12-06`, `check-16`, [notes/check-16.md](notes/check-16.md), [notes/check-16-verify.py](notes/check-16-verify.py)):** **PASS** (from-scratch zero-float, zero-`/` verifier covering all 7 suites including full $b=30$ & $b=40$ `Tree-CP` refutations and expanded $N=62{,}400$ adaptive buffer $y^*$ reconstruction, `EXIT=0`).
- **Blind Pro Adversarial Audit (`2026-12-06`, `audit-32`, [AUDIT.md](AUDIT.md)):** **Pass 1 PASS** (zero mathematical gaps; independent exact `Fraction` Eq. (11) check, Fischetti–Lodi MILP GC-cut separation attacks, HiGHS LP attacks at exact $b = 40$ & $k = 1$ razor-edge cuts, and direct `SP` binary-search depth check all passed; 5 minor non-blocking citation/docstring errata logged).
- **Gate 3 Final Novelty (`2026-12-06T07:18:00Z`, `watch-d`, [notes/novelty-gate3.md](notes/novelty-gate3.md)):** **PASS — NOVEL through `2026-12-06T07:18Z`.**

## Reported Resolution (`PROOF.md` & `verify.py`)

- **Proof:** [`PROOF.md`](PROOF.md) | **Exact verifier:** [`verify.py`](verify.py) (`PASS`, pure stdlib, zero floats, zero `ast.Div`).
- **Question 1 RESOLVED IN THE NEGATIVE** for both general unsatisfiable rational polytopes (**Theorem 1**) and **0/1 Boolean linear inequality systems** in $[0, 1]^N$ (**Theorem 2**):
  - **Theorem 1 ($P_b \subseteq [0, M_0]^{r_0}$, $b \ge 30$):** $r_0 = \Theta(b^3)$ variables, $3 r_0 + 1$ integer linear inequalities, caterpillar `Tree-CP` refutation of length $4 r_0 - 1 = \Theta(b^3)$ (coefficients $\le b + 1$), yet $\mathrm{rank}_{\mathrm{GC}}(P_b) \ge \lfloor b/10 \rfloor + 1 = \Omega\bigl((\text{Tree-CP length})^{1/3}\bigr)$.
  - **Theorem 2 ($\tilde{P}_b \subseteq [0, 1]^N$, $b \ge 40$):** $N = r_0 M_0 = \Theta(b^8)$ Boolean variables, only $r_0 + 1 = \Theta(N^{3/8})$ non-box Boolean linear inequalities with coefficients in $\{-(b+1), -b, -1, 0, 1, b, b+1\}$ (magnitude $\le O(N^{1/8})$), explicit caterpillar `Tree-CP` refutation of length $4 r_0 - 1 = \Theta(N^{3/8})$ (sublinear in $N$, sparse bit-size $O(N \log N)$), yet $\mathrm{rank}_{\mathrm{GC}}(\tilde{P}_b) \ge \lfloor b/40 \rfloor + 1 = \Omega(N^{1/8}) = \Omega\bigl((\text{Tree-CP length})^{1/3}\bigr)$.
  - **Corollary 3:** No Pitassi–Segerlind-style rank-to-tree-size tradeoff holds for `Tree-CP`, and `Tree-CP` proofs cannot be balanced (nor quasi-balanced to polylogarithmic `GC`-rank), giving an exponential separation between `GC`-rank ($\Omega(N^{1/8})$) and Stabbing Planes depth ($O(\log N)$) on explicit 0/1 polytopes.
  - **Honest scope note:** The restriction of Question 1 specifically to **CNF clause encodings** (rather than general pseudo-Boolean / 0/1 linear inequality systems) and Question 2 (exponential `Tree-CP` lower bounds for bounded-degree `Tseitin` CNF formulas) remain open.
