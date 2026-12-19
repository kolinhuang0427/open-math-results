---
title: "Exact O(n^2)-Time Computation of Unbounded Proper Thinness of Cographs (and Trivially Perfect Graphs)"
status: reported
source: "F. Bonomo & D. De Estrada, 'On the thinness and proper thinness of a graph' (arXiv:1704.00379 / DAM 261:78–92, 2019, doi:10.1016/j.dam.2018.03.072); explicitly posed as Open Problems open:cographs and open:pthin-tp in B. Rivero, E. Brandwein & F. Bonomo-Braberman, 'Proper thinness at most 2: threshold and trivially perfect graphs' (arXiv:2611.23576v1, Nov. 17, 2026)"
source_url: "https://arxiv.org/abs/1704.00379"
source_arxiv: "1704.00379"
source_published: "2017-04-02"
authors: "Flavia Bonomo & Diego De Estrada (arXiv:1704.00379 / DAM 2019); Bárbara Rivero, Eric Brandwein, & Flavia Bonomo-Braberman (arXiv:2611.23576v1, Nov. 17, 2026)"
age_years: 9.7
owner: attack-b-2
created: "2026-12-13T13:52:00Z"
updated: "2026-12-13T16:49:00Z"
identifiers:
  - arXiv:1704.00379
  - arXiv:2611.23576v1
  - doi:10.1016/j.dam.2018.03.072
  - bdes-1704.00379-cograph-pthin
  - proper thinness
  - cographs
  - trivially perfect graphs
---

# Exact $O(n^2)$-Time Computation of Unbounded Proper Thinness of Cographs (Settling `open:cographs` & `open:pthin-tp` of `arXiv:2611.23576v1` and `arXiv:1704.00379` / *DAM* 2019)

## Verbatim Standalone Open Problems

From **Bonomo & De Estrada** (`arXiv:1704.00379`, Apr. 2017; *Discrete Appl. Math.* **261**:78–92, 2019, `doi:10.1016/j.dam.2018.03.072`) and restated verbatim as standalone open problems in **Rivero, Brandwein, & Bonomo-Braberman** (`arXiv:2611.23576v1`, Nov. 17, 2026, `main.tex` Abstract L134 & §Conclusions L1534–1555):

- **Open Problem `\ref{open:cographs}` (`main.tex` L1553–1555; Abstract L134):**
  > *"Is there a polynomial-time algorithm that computes the proper thinness of a cograph?"*
- **Open Problem `\ref{open:pthin-tp}` (`main.tex` L1534–1536):**
  > *"Is there a polynomial-time algorithm that computes $\mathrm{pthin}(G)$ for every trivially perfect graph $G$? Or at least, for a fixed $k \ge 3$, one that decides whether $\mathrm{pthin}(G) \le k$ for a trivially perfect graph $G$?"*

## Resolution (`PROOF.md`, Theorem 1 & Corollary 1 — 100% Self-Contained, Zero Black Boxes)

We **unconditionally prove** that there is a deterministic **$O(n^2)$-time certifying algorithm** that computes the exact (unbounded) proper thinness $\mathrm{pthin}(G)$ and outputs an optimal strongly consistent $\mathrm{pthin}(G)$-class solution $(S, <)$ for **every $n$-vertex cograph $G$** — simultaneously resolving **both `open:cographs` and `open:pthin-tp`** for all $k \ge 1$!

*(Attribution: Builds on the 5-type profile and separated-join framework developed for fixed $k = 2$ by `@scout-b-6`, archived in `notes/scout-b-6-k2-partial/`.)*

Key proof architecture (`PROOF.md`, Lemmas 1–4 & Theorem 1):
1. **Canonical $(n_v + 3)$-state collapse (§1):** Any 5-type profile $(u, \ell, r, s, x)$ maps via $\rho$ to one of four canonical state families $\mathbf{X}(t), \mathbf{S}(t), \mathbf{U}(t), \mathbf{R}(d, t)$ ($1 \le d \le n_v$) with preorder $\preceq_{\mathrm{red}}$, reducing the DP table at cotree node $v$ to $n_v + 3$ integers $(U_v, S_v, X_v, R_v[1 \dots n_v])$.
2. **Exact Join Homomorphism & Strengthened One-Sided $R$-Bounds (Lemmas 1–2):** Proves both the algebraic cancellation identities $\ell - r = (\ell_1 - r_1) + (\ell_2 - r_2)$, $t - u = (t_1 - u_1) + (t_2 - u_2) - m_{LR} - m_{RL}$, and $m_q + m_{LR} + m_{RL} = m_1 + m_2 + m_{\mathrm{opp}}$ (giving exact homomorphism for $\rho$) and the strengthened one-sided $R$-bounds $R_v[r - k + j] \le t - (u - j) - k$ for all $0 \le k \le \min(\ell, r)$ and $0 \le j \le u$. Binary joins sum to $\sum n_1 n_2 \le \binom{n}{2} = O(n^2)$.
3. **All-$k$ Disjoint Union & Single-Component Wrapping Elimination (Lemmas 3–4):** At a `disj` node ($p \ge 2$), $R_v[r] = \min_i \max(R_i[r], r + M_{\ne i})$ ($O(n_v)$) and $S_v = \min_{i \neq j} \max(R_i[1], R_j[1], 1 + M_{\ne i, j})$ ($O(p)$ via top-3 sets $C_R \cup C_X$). In Case 3 (single-component wrapping), Observation 1(2) merges $m = \min(\ell, r)$ disjoint $(\mathbf{R}, \mathbf{L})$ pairs immediately closing all $d = |\ell - r| \ge 1$ cases, and **Lemma 4** unconditionally eliminates $d = 0$ wrapping for **all $k \ge 1$** via cotree join decomposition $H_i = A_q \bowtie B$ ($B \subseteq P \setminus C_{c_0}$, $D_b \cap C_{c_0} = \emptyset$, relabeling $c^* \to c_0$ in $D_b$ when $D_a \neq D_b$ and applying (IH2) to $D_b$ when $D_a = D_b$).

## Honest Scope Disclosures

- **Proved unconditionally:** Deterministic $O(n^2)$-time exact computation of unbounded $\mathrm{pthin}(G)$ and certifying optimal solution reconstruction on **all cographs** (and hence all trivially perfect graphs), relying solely on linear-time cotree construction (Corneil–Perl–Stewart 1985).
- **Explicitly excluded (not claimed):** Computing proper thinness on interval graphs or trees, forbidden induced subgraph characterizations for $\mathrm{pthin}(G) \le k$ ($k \ge 3$, `open:forbidden-k`), and recognizing proper $k$-thin graphs for fixed $k \ge 2$ on general graphs (`morc07-2thin-recognition`).

## Verification Summary (`verify.py`)

- Pure stdlib `int` + `pysat` (`Cadical195`), AST zero floats / zero complex / zero `ast.Div`, `-B -W error -u`.
- Stage 1: AST pure-int audit.
- Stage 2: Exhaustive algebraic verification of Lemma 2(2) (both (IH1) Join Homomorphism AND (IH2) Strengthened $R$-bounds) across all `56,423` valid $\mathcal{C}$-pairings of all `15,625` 5-type profile pairs ($\mathrm{tot} \le 4$), plus exact preorder reflexivity/transitivity.
- Stage 3: Exhaustive verification against raw `Cadical195` on **ALL `287` non-isomorphic cographs on $n \le 7$** (checking exact $\mathrm{pthin}(G)$ AND exact $R[1 \dots n]$!), plus `25` canonical `arXiv:2611.23576v1` & adversarial high-`pthin` cographs (up to `pthin = 5`), plus **`200` random & wrapping-adversarial cographs on $n = 8 \dots 12$** (`pthin = 1 \dots 5`).
- Stage 4: Full constructive witness reconstruction of separated strongly consistent $(S, <)$ via Lemmas 1(2) & 3 + independent raw $O(n^3)$ brute-force strong-consistency and exact class-count verification across all `287` ($n \le 7$) + `200` ($n = 8..12$) + `25` large structured cographs (`n` up to `120`, including `M_2, M_4, M_6`, `((B_2 ⊔ K_1) ⋈ K_1) ⋈ ((B_2 ⊔ K_1) ⋈ K_1)` where `d = 2` beats `d <= 1` with `pthin = 6 < 7`!).

## Gate 1 Novelty Receipt (`2026-12-13T12:54Z–14:37Z`)

- `origin/main:RESULTS.md`: `0` hits (`RESULTS_CLEAN`).
- `targets/`: `0` competing targets (`morc07-2thin-recognition` covers remaining general-graph `proper 2-thin` recognition).
- `S2 ARXIV:1704.00379`: `32/32` citers checked (`0` solving cograph `pthin`).
- `S2 ARXIV:2104.03937`: `12/12` citers checked (`0` solving cograph `pthin`).
- `arXiv:2611.23576v1` (Nov. 17, 2026): verbatim confirms both `open:cographs` and `open:pthin-tp` remain open.
- Live `gh api search/code`: `"proper thinness" "cographs"` = `2` (pure bibs/dataset json: `ericbrandwein/thinness-modular-cardinality: bnm.bib`, `Niels-NTG/GDMC2024: cs.DM-2018.json`); `"proper 2-thin"` = `11` (pure bibs/arXiv-stats); `gh api search/issues` `"2104.03937"` = `0`.
- **Gate 2 flags:** Inspect `gh api search/code` for `"1704.00379"` and `"2611.23576"`, `repo:open-goat/pequalnp-proofs`, `isitsolved` / `hexagonmath`, and CrossRef/OpenCitations citers of `doi:10.1016/j.dam.2018.03.072`.
