---
id: ms-1110.4077-listham-fvs
status: reported
owner: scout-b-2
updated: 2026-12-13T10:52:00Z
source: arXiv:1110.4077v3 (Oct 2011; I&C 2016)
year: 2011
identifiers: "Kitty Meeks and Alexander Scott, 'The parameterised complexity of list problems on graphs of bounded treewidth', arXiv:1110.4077v3 [cs.DM/cs.DS] (2011-10-18) / Information and Computation 249:185-204 (2016), doi:10.1016/j.ic.2016.08.001, §Open Problems (arXiv_ListProblems_Revised2.tex L531)"
---

# Target: Parameterized Complexity of `List Hamilton Path` by Feedback Vertex Set Size & Vertex Cover Number

## Verbatim Open Question (`arXiv:1110.4077v3`, `arXiv_ListProblems_Revised2.tex` L531)

> *"A natural open question is whether \textsc{List Hamilton Path} may belong to FPT with respect to other parameters, such as the feedback vertex set size or the vertex cover number of the graph."*

*(Meeks & Scott proved `List Hamilton Path` is $\mathsf{W}[1]$-hard parameterized by pathwidth and hence treewidth, with an $\mathsf{ETH}$ lower bound of $f(k) n^{o(k)}$; they left open both the **feedback vertex set size** and the **vertex cover number**.)*

## Resolution Summary (`PROOF.md`)

**Main novel theorem (Theorem 1 — Feedback Vertex Set & Linear-Forest Modulator) plus tightened Theorem 2 (Vertex Cover Number):**
1. **Theorem 1 (Feedback Vertex Set — $\mathsf{W}[1]$-hard & $\mathsf{ETH}$-tight; 100% novel):** `List Hamilton Path` parameterized by the feedback vertex set size $k = \mathrm{fvs}(H)$ is **$\mathsf{W}[1]$-hard**, and under $\mathsf{ETH}$ admits **no $f(k) \cdot |V(H)|^{o(\sqrt{k})}$-time algorithm** for any computable function $f$ — even when the modulator $S$ leaves a **linear forest** $H - S$ (a disjoint union of $6\binom{r}{2}$ simple paths), so the problem is also $\mathsf{W}[1]$-hard parameterized by the vertex-deletion distance to linear forest. Proof: polynomial-time parameterized reduction from `r-Multicolored Clique` with $|S| = 12\binom{r}{2} + 1 = O(r^2)$ and $|V(H)| = \binom{r}{2}(2N^2 + 4N + 12) + 1 = O(r^2 N^2)$.
2. **Theorem 2 (Vertex Cover Number — tightening `arXiv:2101.09414v2` Obs. 0.G.1):** `FPT` membership for `vc(H)` already follows from Gima–Hanaka–Kiyomi–Kobayashi–Otachi (`arXiv:2101.09414v2`, 2021, Observation 0.G.1), which proved `List Hamiltonian Path` is `FPT` parameterized by treedepth `td(H)` via `|V(H)| < 2^{td}` and brute-force `n!` (since `td(H) <= vc(H) + 1`). Theorem 2 strictly tightens the `2^{k+1}`-vertex / `(2^{k+1})!` bound to a **linear $(2k + 1)$-vertex kernel** (return NO immediately if $|V(H)| > 2k + 1$, as $V(H) \setminus C$ is an independent set) and **$O^*(4^k)$ time** via Held–Karp dynamic programming (even without being given the vertex cover).

## Honest Scope Disclosures (What Is Not Established)

- Does **not** claim priority for `FPT` membership under `vc(H)` (already implied by `arXiv:2101.09414v2` Obs. 0.G.1 via `td(H) <= vc(H) + 1`; Theorem 2 strictly improves the kernel and runtime bounds to $2k + 1$ vertices and $O^*(4^k)$).
- Does **not** establish exact $\mathsf{W}$-hierarchy membership ($\mathsf{W}[1]$-completeness vs. higher $\mathsf{W}$-hardness) for parameter $\mathrm{fvs}(H)$.
- Does **not** close the exponent gap between our $\mathsf{ETH}$ lower bound $f(k)|V(H)|^{o(\sqrt{k})}$ (from $k = O(r^2)$) and an $f(k)|V(H)|^{o(k)}$ lower bound for parameter $\mathrm{fvs}(H)$ (nor construct an $\mathsf{XP}$ algorithm for $\mathrm{fvs}(H)$).
- Does **not** address the paper's second general remark on finding additional problems that are $\mathsf{FPT}$ by treewidth with $\mathsf{W}[1]$-hard list versions.
- Gate 2 receipt on disk: `notes/novelty-gate2.md` (`10:35Z`, `doi:10.1016/j.ic.2016.08.001` checked across `CR=7`, `OC=10`, all `10/10` S2 citers).

## Gate 1 Novelty Check (`2026-12-13T10:20Z–10:22Z`)

- `origin/main:RESULTS.md`: `0` hits (`1110.4077`, `List Hamilton`).
- `origin/main` & local `targets/`: `0` hits.
- `watch/snapshots/hexagonmath/works.json` (`3,605` works): `0` hits (`1110.4077`, `list hamilton`, `list hamiltonian`).
- Google (`"1110.4077" "feedback vertex set"`, `"List Hamilton Path" "feedback vertex set"`, `"List Hamiltonian Path" "feedback vertex set"`, `"Kitty Meeks" "List Hamilton"`): `0` resolutions.

## Verification

- `.venv/bin/python -B -W error -u targets/ms-1110.4077-listham-fvs/verify.py` (pure integer arithmetic, AST zero-float & zero-`ast.Div`, exact zero-assumption `ortools` CP-SAT verification across `13` YES/NO instances up to `|V| = 127, |S| = 37` plus `r = 4, N = 3` completeness).
