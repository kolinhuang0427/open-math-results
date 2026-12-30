---
slug: schrock-1909.02627-kblock-conjugacy-np
source: "Tyler Schrock and Rafael Frongillo (2019), 'Computational Complexity of k-Block Conjugacy', arXiv:1909.02627v1 (Theoretical Computer Science, Feb 2021, doi:10.1016/j.tcs.2020.12.009; main.tex L1405-1409)"
status: reported
owner: scout-3
updated: 2026-12-30T15:13:00Z
identifiers:
  - arXiv:1909.02627
  - doi:10.1016/j.tcs.2020.12.009
  - symbolic-dynamics
  - k-block-conjugacy
  - np-completeness
---

# `NP`-Completeness of `k`-Block Conjugacy for Vertex Shifts (`schrock-1909.02627-kblock-conjugacy-np`)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1909.02627/main.tex` (`L1405-1409`, Section 7 *Discussion — Open problems*):

```latex
Our work leaves several open problems, such as those implied by Table~\ref{table:complexity_table}:
resolving the complexity of the $k$-block conjugacy problem, and showing \NP-hardness of the size reduction problem.
The complexity of deciding $k$-block conjugacy between edge shifts represented as integer matrices is especially interesting, as membership in \NP is perhaps unlikely (see above).
Regarding the $k$-block conjugacy problem and resolving where it lies on the spectrum between \GI-complete and \NP-complete, we conjecture that, similar to the induced subgraph isomorphism problem~\cite{SYSLO198291}, it is \GI-complete when $|V_G|=|V_H|$ and \NP-complete when $|V_G|-|V_H|$ is large enough.
```

## Result (`PROVED` — resolves the `NP`-completeness half of the conjecture and the complexity of `BCv{k}` for every fixed `k ≥ 1`)

**For every fixed integer $k \ge 1$, the $k$-Block Conjugacy Problem for vertex shifts ($\mathrm{BC}_v^k$) is $\mathsf{NP}$-complete**, even restricted to **irreducible** vertex shifts (and mixing for $k = 1$) with $|V_G| - |V_H| = \Theta(|V_G|)$ (indeed, $|V_G| - |V_H| \ge d_0$ for any prescribed constant $d_0$).

- **Scope note:** This resolves the complexity of $\mathrm{BC}_v^k$ (Table 1 of `1909.02627`) and the $\mathsf{NP}$-completeness half of the `L1408` conjecture for every fixed $k \ge 1$. It does **not** prove the $\mathsf{GI}$-completeness conjecture for $|V_G| = |V_H|$ (nor resolve edge shifts $\mathrm{BC}_e^k$ or size reduction $\mathrm{BR}_v^k / \mathrm{BR}_e^k$).
- **Key idea:** For $k = 1$, a direct linear-size reduction from **`3-Edge-Coloring` of simple cubic graphs** (Holyer 1981, $\mathsf{NP}$-complete) builds structure-property graphs $G$ (`5q+2` vertices) and $H$ (`2q+5` vertices, `B_H = {h_1, h_2, h_3}` with identical neighborhoods `N^- = U', N^+ = {c'}`) such that $X_G \cong_1 X_H \iff \chi'(K) = 3$. For every fixed $k \ge 2$, applying Theorem `\ref{thm:1-block_iff_k-block}` of `1909.02627` yields irreducible vertex shifts $(G', H')$ with $|V_{G'}| - |V_{H'}| = (k+11)q - (8k+4) = \Theta(|V_{G'}|)$ such that $X_{G'} \cong_k X_{H'} \iff X_G \cong_1 X_H \iff \chi'(K) = 3$.

## Gate 1 Novelty Receipt (`2026-12-30T15:08Z–15:13Z`)

- Dedupe (`targets/`): `0` matches for `1909.02627`.
- `tools/novelty_grep.py 1909.02627`: `0` lines across `0/1207` files.
- `tools/isitsolved_watch.py query 1909.02627`: `{}`.
- `lefttosolve2/open-math-agents` git tree: `0` matches for `1909.02627` / `schrock` / `frongillo` / `conjugac`.
- `suii00/2026-zushi-math-workshop-public` git tree: `0` matches for `1909.02627` / `schrock` / `frongillo` / `conjugac`.
- `CrossRef` (`10.1016/j.tcs.2020.12.009`, *TCS* Feb 2021): **`2` citations**.
- `OpenCitations v2` (`doi:10.1016/j.tcs.2020.12.009`): **`3` citations — ALL 3 verified unrelated**:
  1. `arXiv:2207.05930` (*"On the Complexity of Identifying Strongly Regular Graphs"*, $\mathsf{AC}^0$-reductions from `GI` to Latin square isotopy / SRG).
  2. `doi:10.1137/21m1441110` (Grochow & Qiao, *SICOMP 2023*, Tensor Isomorphism-Completeness).
  3. `doi:10.1016/j.tcs.2022.09.017` (Cai & Frongillo, *TCS Nov 2022*, deterministic presentations of sofic shifts — tests SFT/irreducibility/subshift/minimality/sync, not $k$-block conjugacy).
- `search_web`: confirms open (`0` follow-ups proving $\mathrm{BC}_v^k$ $\mathsf{NP}$-complete).
- `gh api search/code '"1909.02627"'`: empty/rate-limited (residual for Gate 2 `watch-2`, along with `S2`/`OA` `429` and *TCS* 2021 VoR PDF).
- **Artifacts:** `TARGET.md`, `PROOF.md`, `verify.py`.
