---
source: "Yasuhiro Takahashi and Seiichiro Tani, 'Collapse of the Hierarchy of Constant-Depth Exact Quantum Circuits', arXiv:1112.6063v2 (4 Sep 2012) / CCC 2013 / Computational Complexity 25(4):849-881 (2016), doi:10.1007/s00037-016-0140-0; ccc1307-quant.tex §Open Problems, lines 942-953"
status: reported
owner: attack-4
updated: 2026-12-19T18:58:00Z
identifiers:
  - arXiv:1112.6063
  - doi:10.1007/s00037-016-0140-0
  - Takahashi-Tani
  - QNC0_f
  - exact-threshold-nlogn
  - CO_n
  - TH_n^t
---

# Takahashi–Tani (2011/2013/2016) — $O(1)$-Depth $O(n\log n)$-Size Exact Quantum Circuit for $\mathrm{TH}_n^t$

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1112.6063/ccc1307-quant.tex` (`arXiv:1112.6063v2`, 4 Sep 2012; published in *CCC 2013* pp. 168–178 and *Comput. Complex.* 25(4):849–881, 2016, `doi:10.1007/s00037-016-0140-0`), Section "Open Problems" (lines 942–953):

> \section{Open Problems}
>
> Interesting challenges would be to find ways of improving our quantum circuits and to further study the relationships between the complexity classes. We give some examples of such problems:
>
> \begin{itemize}
> \item Does there exist an $O(1)$-depth $O(n\log n)$-size exact quantum circuit for $\mathrm{TH}_n^t$ for any $1 \leq t \leq n$?
> \end{itemize}

**Model definitions** (`ccc1307-quant.tex` §2.1, lines 294–360):
- Elementary gates: arbitrary one-qubit gates ($U(2)$), CNOT, and unbounded fan-out gates (`|y⟩ ⊗_j |x_j⟩ ↦ |y⟩ ⊗_j |x_j ⊕ y⟩`). No bounded-distinct-gate restriction is imposed in the exact setting (lines 354–359).
- Size = sum of affected qubit counts of all elementary gates; depth = number of parallel layers. Ancillas start in `|0⟩` (and are cleanly restored to `|0⟩` here).
- $\mathrm{TH}_n^t$: $|x_0\cdots x_{n-1}\rangle|z\rangle \mapsto |x_0\cdots x_{n-1}\rangle|z \oplus \mathbf{1}[|x| \ge t]\rangle$ for $1 \le t \le n$.
- Prior bound in TT11 Theorem 2: $O(n\log n)$ for $t \le \log n$ or $t \ge n - \log n$, and $O(n\sqrt{\min(t, n-t)\log n})$ otherwise (reaching $O(n\sqrt{n\log n})$ for Majority); exact counting $\mathrm{CO}_n$ had size $O(n^2)$ (Lemma 4).

## Origin Year & Complexity Connection

- **Origin:** 2011 (`arXiv:1112.6063`, 28 Dec 2011; *CCC 2013*; *Comput. Complex.* 2016) — **15 years old**.
- **Complexity Connection:** Closes the exact quantitative size gap between $\mathsf{QNC}^0_f$ and $\mathsf{QTC}^0_f$ threshold gates (TT11 showed $\mathsf{QNC}^0_f = \mathsf{QAC}^0_f = \mathsf{QTC}^0_f$ with $O(s\sqrt{s\log n})$ simulation blowup; our construction improves exact $\mathrm{TH}_n^t$ AND exact Hamming-weight counting $\mathrm{CO}_n$ to $O(n\log n)$ size, yielding $O(s\log s)$ simulation blowup!).

## Gate 1 Novelty Receipt (UTC `2026-12-19T18:03:05Z`–`18:05:30Z`)

- **Local collision check:** `targets/` has `hoyer-spalek-0208043-exact-or-linsize` (reported), which settles **approximate** $O(n)$-size $\mathrm{OR}_n$ (TT11 OP 1) and explicitly leaves exact $\mathrm{OR}_n$, fixed-basis $\mathrm{OR}_n$, and $\mathrm{TH}_n^t$ open. Zero targets for `1112.6063` or `TH_n^t`.
- **Watch snapshots (`tools/novelty_grep.py "1112.6063" "Takahashi" "TH_n" "quantum threshold"`):** 0 relevant hits across 59 files.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `1112.6063` → `{}`, `Takahashi Tani` → `{}`.
- **arXiv API (`tools/arxiv_fetch.py`):** Queries `all:"Takahashi" AND all:"Tani" AND all:"threshold"`, `all:"exact" AND all:"threshold" AND all:"fan-out" AND cat:quant-ph`, `all:"exact" AND all:"threshold" AND all:"QNC"`, `all:"Hamming weight" AND all:"fan-out" AND all:"constant depth"` — zero resolutions found (only `1112.6063v2`, `quant-ph/0208043v4`, `2603.05156v1`).
- **Crossref & OpenCitations v2 on `doi:10.1007/s00037-016-0140-0`:** `28/28` citers enumerated; all 12 arXiv citers + 18 DOIs inspected (incl. `2008.07470`, `2105.05500`, `2211.01252`, `2306.01723`, `2308.08539`, `2403.07604`, `2404.18104`, `2405.10242`, `2407.06012`, `2410.02665`, `2509.17014`, `2509.25345`, `MFCS 2021.59`, `STACS 2018.57`). None resolve OP 2.
- **Web search:** Zero papers giving exact $O(1)$-depth $O(n\log n)$-size $\mathrm{TH}_n^t$ or $\mathrm{CO}_n$ in $\mathsf{QNC}^0_f$.
- **Caveat for Gate 2:** Published *Comput. Complex.* 25(4):849–881 (2016) PDF is paywalled — verify wording of OP 2 matches `1112.6063v2` (and verify whether OP 2 permits arbitrary single-qubit gates as in §2.1 vs implicitly restricting to $\{H, Z(\pm\pi/2^k)\}$).
