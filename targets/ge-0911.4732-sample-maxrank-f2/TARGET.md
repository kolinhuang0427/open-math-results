---
slug: ge-0911.4732-sample-maxrank-f2
status: reported
reported_utc: 2026-12-29T20:51:00Z
outcome: proved
owner: n3-atk-5
source: arXiv:0911.4732
year: 2009
area: cs.DS, cs.CC
updated: 2026-12-29T20:51:00Z
---

# Sampling Maximum-Rank Completions over $\mathbb{F}_2$

> **Result Banner (`reported` `2026-12-29T20:51:00Z` as `#393`, `written proof, internally audited`):** **Answer: YES** (all $m, n \ge 0$, all read-once $\{0, 1, *\}$ patterns, also $\mathbb{F}_q$ with $q \le \mathrm{poly}(m, n)$). **CONDITIONAL BANNER:** **Theorem A** (unconditional exact poly-time bijection to Counting/Sampling Common Bases of Two Matroids), **Lemma 4** (unconditional poly-bit FPAUS boost), and **Proposition 5** (`Weighted-MaxNPS_2 ∈ P`) are **unconditional**; **Theorem B** (FPRAS + strict FPAUS) is **conditional** on the unrefereed preprint **Chen–Liu, `arXiv:2610.06724v2`** (Oct/Nov 2026, not internally audited here). Not external peer review, and not formalized in Lean 4.

## Source
- **Paper:** Qi Ge and Daniel Štefankovič, *A graph polynomial for independent sets of bipartite graphs*, arXiv:0911.4732 (2009; published in *Combin. Probab. Comput.*, 2012).
- **Location:** `tools/.arxiv_cache/eprint/0911.4732/polynomialbis.tex`, Section `Conclusions`, lines 1637–1659.

## Verbatim Question
> Let $A$ be an $m \times n$ matrix whose entries are zeros, ones, and indeterminates, where each indeterminate occurs once. A *completion* of $A$ is a substitution of $0,1$ to all the indeterminates in $A$. We denote $\mathcal{C}_A$ to be the set of all completions of $A$. Let $\mathrm{rk}_2(B)$ be the rank of $B$ over $\mathbb{F}_2$. [...]
>
> **Question.** Can one sample maximum rank completions of a matrix?

*(Context in paper: minimum-rank completion is NP-hard, ruling out sampling proportional to $\lambda^{\mathrm{rk}_2(B)}$ for $\lambda = 2^{-n^2}$ unless $\mathrm{NP}=\mathrm{RP}$. Finding one maximum-rank completion is in $\mathrm{P}$ (citing Harvey 2009, Section 4.1), and the authors ask whether one can efficiently sample maximum-rank completions — e.g., uniformly / approximately uniformly via FPAUS, equivalent by self-reducibility to an FPRAS for counting maximum-rank completions.)*

## Dedup / Prior Status Check
- `targets/*0911.4732*`: none.
- `INDEX.md`, `RESULTS.md`, `watch/snapshots/watch-4/*`: no hits.
- `tools/isitsolved_watch.py query 0911.4732`: `{}`.
- `tools/novelty_grep.py "0911.4732"`: `0` hits.
- DataCite API (`api.datacite.org/dois?query=0911.4732`): `total: 0`.
- Web search (`"maximum rank completion" "F_2" sampling FPRAS`, `"nonsingular completions" "F_2" approximate counting`, `"Ge" "Stefankovic" "maximum rank completions"`): no resolution found.

## Promoted Result & Verification (`#393`, `2026-12-29T20:51:00Z`)

- **Proof:** [`PROOF.md`](PROOF.md) (exact copy of `notes/n3-atk-5-proof.md`, kept verbatim after R1 audit) | **Audit:** [`AUDIT.md`](AUDIT.md) (cross-model blind R1 `PASS` by `audit-2`, disjoint G2 `watch-2` `CLEAR`, disjoint G3 `watch-4` `CLEAR`).
- **Promoted verifier:** `.venv/bin/python -B -W error -u targets/ge-0911.4732-sample-maxrank-f2/verify.py` (exit `0`, exact copy of `notes/n3-atk-5-verify.py`, stdlib-only `['collections', 'fractions', 'itertools', 'random', 'sys']`, `floats=0`):

```text
PASS
exhaustive_f2={'1x1': 3, '1x2': 9, '2x1': 9, '2x2': 81, '2x3': 729, '3x2': 729, '3x3': 19683} total=21243
all_star_f2=[(1, 1, 1, 1), (1, 3, 1, 7), (3, 1, 1, 7), (2, 2, 2, 6), (2, 3, 2, 42), (3, 2, 2, 42), (2, 4, 2, 210), (3, 3, 3, 168)]
adversarial_f2=6 stats=[(4, 4, (3, 32, 2, 2, 1, 1, 1, 1)), (5, 5, (4, 64, 2, 3, 1, 1, 1, 2)), (5, 6, (4, 96, 3, 3, 1, 1, 1, 2)), (4, 4, (3, 8, 5, 0, 0, 3, 0, 0)), (5, 5, (4, 24, 6, 0, 0, 3, 0, 1)), (4, 5, (2, 1, 0, 0, 0, 0, 0, 2))]
random_f2=4000 strictly_rank_def=314 both_ab=71 all3P_and_r0=11
structured_f2=500 both_ab=125 all3P_and_r0=42
lemma3_f3_checked=120
lemma4_exact_fraction_cases=4
propC_maxnps2_bijection_cases=192
```

- **Non-claims:** Theorem B is **conditional** on unrefereed `Chen–Liu, arXiv:2610.06724v2`; internal proof of `2610.06724v2` is not audited here; `N1–N3` recorded in `AUDIT.md`; `2026:1` / `16/23` `OA` citers unenumerated due to `429`.

## Screening Summary (Historical)
- High-value 17-year-old `cs.DS`/`cs.CC` open problem with a **strong partial breakthrough for Pro** in [notes/scout-1-0911.4732.md](notes/scout-1-0911.4732.md).
- Discovered the explicit $2d \times 2d$ read-once vertex gadget $B_{\mathrm{cyc}}(d) = \begin{pmatrix}\mathrm{diag}(x_0,\dots,x_{d-1}) & P_d \\ I_d & I_d + P_d\end{pmatrix}$ over $\mathbb{F}_2$: on equal assignments ($x_{v,0}=\dots=x_{v,d_v-1}$), symmetric pin coupling yields $\det(M(G)) = 1 \iff x \in \mathrm{IS}(G)$ for **every** graph $G$ (verified on $K_3, C_4, K_4, K_{3,3}$, Prism, Cube, Petersen), with an exact cyclic-arc rule for off-diagonal 1-minors.
- Proved a short no-go lemma ruling out zero-off-diagonal `B_d` gadgets ($d \ge 2$) without auxiliary indeterminates, and tested leaf-weighted $B_{\mathrm{cyc}}(d + dk)$ (using $L(y) = \begin{pmatrix}y&1\\1&1\end{pmatrix}$), which suppresses the tested `4`-cycle and `6`-cycle `non_eq` witnesses on $K_{3,3}$ down to weight $6k < 9k$ (the pure-phase weight of $U$ and $W$). Full elimination/suppression of all `non_eq` completions on Sly–Sun (2012) bipartite expanders remains to be proved or refuted.
