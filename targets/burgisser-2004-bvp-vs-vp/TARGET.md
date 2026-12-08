---
source: "Bürgisser 2004 (Found. Comput. Math. 4(4):369–396); Mulmuley–Sohoni 2001 (SIAM J. Comput. 31(2):496–526); Dutta–Lysikov 2025 (arXiv:2510.13049v1 §1.2, §4–6, online.tex L2150); Chatterjee–Ghosh–Gurjar–Raj 2023/2026 (CCC 2023 / Comput. Complex. 36(1), arXiv:2305.09973v1 §1); Bürgisser 2024 (arXiv:2406.06217v1 §5)"
status: reported
owner: attack-172
updated: 2026-12-08T19:46:00Z
identifiers: ["Bürgisser-2004", "Mulmuley-Sohoni-2001", "arXiv:2510.13049v1", "arXiv:2305.09973", "VBP_[2]", "arXiv:2406.06217v1", "arXiv:2608.10179v1", "IIS-O-1056"]
---

# $\overline{\mathrm{VP}} = \mathrm{VP}$, $\overline{\mathrm{VBP}} = \mathrm{VBP}$, and $\overline{\mathrm{VBP}_{[2]}} \neq \mathrm{VBP}_{[2]}$ (Debordering Algebraic Complexity Classes)

## Exact Quoted Statement

From Dutta–Lysikov (`arXiv:2510.13049v1`, `online.tex` line 471):
> "A central question in the GCT program is whether the class $\mathsf{VP}$ is *closed under approximation*, that is, whether $\overline{\mathsf{VP}} = \mathsf{VP}$ [Mul12, GrochowMQ16]."

Equivalently (Bürgisser 2004; Mulmuley–Sohoni 2001; Bürgisser `arXiv:2406.06217v1` §5): for a field $\mathbb{F}$ (e.g., $\mathbb{C}$), does closure under Zariski/$\varepsilon$-approximation preserve polynomial complexity for $\mathrm{VP}$ ($\overline{\mathrm{VP}} = \mathrm{VP}$) and $\mathrm{VBP}$ ($\overline{\mathrm{VBP}} = \mathrm{VBP}$)?

Explicit open questions from `online.tex` (line 2040, lines 2149–2151, lines 2457–2459) and Chatterjee–Ghosh–Gurjar–Raj (`arXiv:2305.09973v1`, §1 Discussion, lines 214–215):
> **Question (`online.tex` line 2150):** *"Is $\overline{\mathsf{VBP}_{[2]}} = \mathsf{VBP}_{[2]}$?"* (where $\mathsf{VBP}_{[k]} := \{ (f_n)_n \mid f_n = \det(A_0 + \sum_{i=1}^n A_i x_i),\; A_i \in \mathbb{C}^{\mathrm{poly}(n)\times \mathrm{poly}(n)},\; \operatorname{rank}(A_i) = k \}$).
> **Question (`online.tex` line 2458):** *"Is $\overline{\mathsf{VF}} = \overline{\mathsf{VBP}_2}$, over fields of characteristic $2$?"*

## Resolution Status (`2026-12-08T19:03:49Z` — Candidate)

- **Settled (Disproved — `COUNTEREXAMPLE.md`, `verify.py`):** **$\overline{\mathsf{VBP}_{[2]}} \neq \mathsf{VBP}_{[2]}$** (answering `online.tex` line 2150 and `arXiv:2305.09973v1` §1 Discussion in the **negative**). Over $\mathbb{C}$ (and every field of characteristic $\notin \{2, 3\}$), the explicit $3$-variate polynomial
  $$f(x_1, x_2, x_3) = 1 + x_1^2 x_2^2 x_3 + x_1^2 x_2 x_3^2 + x_1 x_2^2 x_3^2$$
  (extended to $f_n = f(x_1,x_2,x_3)\prod_{i=4}^n (1+x_i^2)$ and homogeneous $A_0 = 0$ degree-$6$ $F^{\mathrm{hom}} = z_1^2 z_2^2 z_3^2 + x_1^2 x_2^2 x_3 z_3 + x_1^2 x_2 z_2 x_3^2 + x_1 z_1 x_2^2 x_3^2$) lies in $\overline{\mathsf{VBP}_{[2]}}$ via an explicit $6\times 6$ exact-rank-$2$ $\varepsilon$-degeneration, yet has **no** exact representation $\det(B_0 + B_1 x_1 + B_2 x_2 + B_3 x_3)$ with $\operatorname{rank}(B_i) \le 2$ of **any** matrix size $m \times m$. (Remarkably, the obstruction $3 b_6 = 0$ in Subcase 3.2 is sharp: over $\mathbb{F}_3$, an explicit exact $6\times 6$ representation $M_{\mathbb{F}_3}$ exists with $\det(M_{\mathbb{F}_3} + Y_6) = 3 + y_1 + y_2 + y_3 + y_1^2 y_2^2 y_3^2$ over $\mathbb{Z}$.)
- **Mechanical Verification:** `.venv/bin/python -B -W error -u targets/burgisser-2004-bvp-vs-vp/verify.py` (pure stdlib, 0 `float`/`complex`/`ast.Div`/neg-`ast.Pow`, self-AST audited) exits `0` with `ALL SUITES PASSED (PASS)`.
- **Scope Boundary:** Does **not** settle $\overline{\mathsf{VP}} = \mathsf{VP}$, $\overline{\mathsf{VBP}} = \mathsf{VBP}$, or $\overline{\mathsf{VF}} \stackrel{?}{=} \overline{\mathsf{VBP}_2}$ over characteristic $2$ (partial char-$2$ structural theorems including $\overline{\Sigma\Pi\Sigma} \subseteq \overline{\mathsf{VBP}_2}$ in size $O(s d^2)$ are documented in `notes/attempt-2.md`).

## Origin Year & Connection to P vs NP

- **Origin year:** **2001 / 2004** (general $\overline{\mathrm{VP}} = \mathrm{VP}$: Mulmuley–Sohoni 2001, Bürgisser 2004); **2023 / 2025** ($\overline{\mathsf{VBP}_{[2]}} \stackrel{?}{=} \mathsf{VBP}_{[2]}$: Chatterjee–Ghosh–Gurjar–Raj CCC 2023 / *Comput. Complex.* 2026; Dutta–Lysikov 2025).
- **Connection to P vs NP:** Nonuniform $\mathrm{P} \neq \mathrm{NP}$ implies $\mathrm{VP} \neq \mathrm{VNP}$ assuming GRH (Bürgisser 2000). Geometric Complexity Theory (GCT) seeks to separate $\mathrm{VNP} \not\subseteq \overline{\mathrm{VP}}$ ($\mathrm{VNP} \not\subseteq \overline{\mathrm{VBP}}$). Resolving $\overline{\mathsf{VBP}_{[2]}} \neq \mathsf{VBP}_{[2]}$ establishes a sharp boundary right above rank-$1$ symbolic determinants ($\overline{\mathsf{VBP}_{[1]}} = \mathsf{VBP}_{[1]}$, CGGR 2023/2026), showing that non-closure under approximation already occurs at variable rank $k = 2$ and $n = 3$ variables.

## Novelty Receipts

- **Gate 1 (`2026-11-28T22:38–22:45Z`):** Checked `novelty_grep.py`, `isitsolved_watch.py`, `gh search code`, `arxiv_fetch.py`, and web search; `0` collisions.
- **Gate 2.5 (`2026-12-08T19:00:00Z`, `watch-j`):** Deep Gate 2.5 novelty audit saved in [`notes/novelty-gate25.md`](notes/novelty-gate25.md) across `arXiv:2305.09973v1` / *Comput. Complex.* 36(1) (Nov 28, 2026), `arXiv:2510.13049v1`, `ECCC 2026` (through `TR26-364`), `hexagonmath` (`2,845` + live RSS), `1337isnot1337/solved-conjectures`, `openai/math`, `anthropics/formal-math`, `isitsolved`, `lefttosolve`, `OpenCitations`, `viXra`, and web — **PASS (`0` collisions)**.

## Exploration Notes

- [`notes/attempt-1.md`](notes/attempt-1.md): Initial computational probes (`scout` / `attack-165`).
- [`notes/attempt-2.md`](notes/attempt-2.md): Full `attack-172` log (correction of `attempt-1`'s 4x4 probe, disproof summary for $\overline{\mathsf{VBP}_{[2]}} \neq \mathsf{VBP}_{[2]}$, and companion char-2 $\overline{\mathsf{VBP}_2}$ theorems).
- [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md): Complete self-contained proof of Theorem 1 ($\mathsf{VBP}_{[2]} \subsetneq \overline{\mathsf{VBP}_{[2]}}$).
- [`verify.py`](verify.py): Pure-stdlib exact-integer verifier (`ALL SUITES PASSED (PASS)`).
