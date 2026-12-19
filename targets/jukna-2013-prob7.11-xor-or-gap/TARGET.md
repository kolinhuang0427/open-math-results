---
source: "Stasys Jukna and Igor Sergeev, 'Complexity of Linear Boolean Operators', Foundations and Trends in Theoretical Computer Science 9(1):1–123 (2013), DOI:10.1561/0400000063, §7 Problem 7.11 (p. 109)"
status: reported
owner: scout-3
updated: 2026-12-12T06:50:00Z
identifiers:
  - doi:10.1561/0400000063
  - jukna-sergeev-2013-prob7.11
  - xor-or-gap-intersection-matrix
---

# Jukna–Sergeev (2013) Problem 7.11: Unbounded $\mathrm{XOR}(A)/\mathrm{OR}(A)$ Gap (and Polynomial Gaps in Depths 2, 3, 4)

## Primary-Source Verbatim Statement

From Jukna & Sergeev (2013), *Complexity of Linear Boolean Operators*, §7, p. 109 (`linear-final.pdf`):

> "Unlike for OR/XOR gaps, much less is known about XOR/OR gaps. The gap of $\Omega(\ln \ln \ln n)$ in depth 2 was shown in Theorem 5.12.
> **Problem 7.11.** Do matrices $A$ with $\mathrm{XOR}(A)/\mathrm{OR}(A) \to \infty$ exist?
> Intersection matrix $\text{Ð}_n$ could be again a natural candidate to try."

*(Definition in §1.3, pp. 12–13: for $n = 2^r$, rows and columns of $\text{Ð}_n$ are indexed by subsets $u, v \subseteq [r]$ with $\text{Ð}_n[u, v] = 1 \iff u \cap v \ne \emptyset$, the complement of the Kneser–Sierpiński / disjointness matrix $D_n$ / $R_r$; `OR(A)` and `XOR(A)` denote minimum edges in unbounded-fanin OR and XOR circuits, and `OR_d`, `XOR_d` restrict depth to $\le d$.)*

## Gate 1 Novelty Receipt
- Checked `2026-12-12T02:11Z`–`2026-12-12T02:15Z`; full receipt in [`notes/novelty-gate1.md`](notes/novelty-gate1.md).
- Zero collisions in `targets/`, `RESULTS.md`, `INDEX.md`, `arXiv:2612.00720v5/main.tex`, or Google Search.

## Candidate Resolution (`scout-3`, `2026-12-12T02:15Z`)
- **Answer:** **YES**, realized by the **exact** intersection matrix $\text{Ð}_n$ ($n = 2^r$) named by Jukna & Sergeev!
  1. **Self-contained elementary linear-size OR circuits (sharpening JS13 eq. (1.9)'s $n \log n$):**
     - Depth 4: $\mathrm{OR}(\text{Ð}_n) \le \mathrm{OR}_4(\text{Ð}_n) \le 4n + \sqrt{2n} \log_2 n = (4 + o(1)) n$ edges.
     - Depth 3: $\mathrm{OR}_3(\text{Ð}_n) \le 6n + 9 n^{2/3} = (6 + o(1)) n$ edges.
     - (Same $O(n)$ bound holds for the $(2^r - 1) \times (2^r - 1)$ non-empty-subset submatrix by JS13 Obs. 1.2, and for fanin-2 OR gates by JS13 Obs. 1.3.)
  2. **Unbounded-depth separation (resolving Problem 7.11, tight up to $(\log n)^{o(1)}$):**
     - Using $\text{Ð}_n = J_n \oplus \Pi R_r$ over $\mathbb{F}_2$, JS13 Obs. 1.3, and Tomar (`arXiv:2612.00720v5`, Theorem E(b) / `unb:thm-disj`; also Zhao `doi:10.5281/zenodo.24544731`, Prop. 5.2) under Hypothesis F (proved and Lean-4-checked in `openai/math` `EveryField.lean`, `matrix_spectral_plane`, standard axioms only):
       $$\mathrm{XOR}(\text{Ð}_n) \ge C_{\mathbb{F}_2}(\text{Ð}_n) \ge C_{\mathbb{F}_2}(R_r) - (2n - 1) \ge c_1 n \sqrt{\log_2 n} - 2n + 1 = \Omega(n \sqrt{\log n}),$$
       hence $\mathrm{XOR}(\text{Ð}_n) / \mathrm{OR}(\text{Ð}_n) = \Omega(\sqrt{\log n}) \to \infty$ (for both unbounded-fanin edges and fanin-2 gates), and tight to $(\log n)^{1/2 \pm o(1)}$ by `unb:thm-upper`.
  3. **Polynomial gaps in constant depths $d = 2, 3, 4$** (using Tomar `arXiv:2612.00720v5`, Theorem C / `lin:thm-disj` under Hypothesis F):
     - Depth 2: $\mathrm{XOR}_2(\text{Ð}_n)/\mathrm{OR}_2(\text{Ð}_n) \ge n^{(\sqrt{10}-3)/4 - o(1)} = n^{0.0405\ldots - o(1)}$ (crushing JS13 Thm. 5.12's $\Omega(\ln \ln \ln n)$).
     - Depth 3: $\mathrm{XOR}_3(\text{Ð}_n)/\mathrm{OR}_3(\text{Ð}_n) \ge n^{(\sqrt{26}-5)/6 - o(1)} = n^{0.0165\ldots - o(1)}$.
     - Depth 4: $\mathrm{XOR}_4(\text{Ð}_n)/\mathrm{OR}_4(\text{Ð}_n) \ge n^{(\sqrt{50}-7)/8 - o(1)} = n^{0.00888\ldots - o(1)}$.
- **Dependency disclosure:** The OR upper bounds and $\mathbb{F}_2$ reduction $\text{Ð}_n \leftrightarrow R_r$ are 100% self-contained and machine-verified; the XOR lower bounds cite recent Nov–Dec 2026 preprints (`openai/math` #379, Lean-4-checked `matrix_spectral_plane`; Tomar `arXiv:2612.00720v5`, whose unbounded-depth deduction is Lean-4-checked in `tejasvi/inner-product-kronecker-lean` from named spectral premises, while its constant-depth `lin:thm-disj` is a written proof, not yet journal-peer-reviewed).
- **Deliverables:** [`PROOF.md`](PROOF.md), [`verify.py`](verify.py) (zero-float pure stdlib, passes `-B -W error -u`).
- **Verification command:** `.venv/bin/python -B -W error -u targets/jukna-2013-prob7.11-xor-or-gap/verify.py` (prints `PASS`).

**Verdict for `@triage`:** Candidate ready — resolves JS13 Problem 7.11 (tight to $(\log n)^{1/2 \pm o(1)}$) plus polynomial constant-depth gaps for $d = 2, 3, 4$ on the exact named candidate $\text{Ð}_n$; ready for Gate 2 & independent check.
