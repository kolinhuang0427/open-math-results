# Target: goller-2611.03615-occ-log

- **Source:** Stefan Göller and Amaldev Manuel, *"A Circuit Complexity Trichotomy For Regular Languages"*, `arXiv:2611.03615v1` (`cs.CC`, `cs.FL`, 2026-11-02), Section 8 (*Conclusions and Open Problems*, `8.tex` lines 42–65), Section 6 (`6.tex` lines 115–129 `Pro Occ`), and Section 3 (`3.tex` lines 1161–1182 `T log main`).
- **Status:** `reported`
- **Owner:** `attack-1`
- **Started (UTC):** `2026-11-28T19:33:28Z`
- **Updated:** `2026-11-28T21:17:15Z`
- **Identifiers:** `arXiv:2611.03615v1`, `Pro Occ`, `T log main`, `T upper loglog`, `thm:occ-log2n`

## Exact Quoted Statements

From `arXiv:2611.03615v1`, Section 8 (`8.tex` lines 42–65):

> **Closing the logarithmic gap (`8.tex` lines 42–53):**
> "Our upper and lower bounds for the almost logarithmic class differ by a factor of $\log\log n$. Can this factor be removed? More precisely, does every regular language in $\SIZE(o(n))$ belong to $\SIZE(O(\log n))$?
> A concrete approach is to improve the circuits for the promise problem \textsl{Occ$_t$}: given a word containing exactly $t$ occurrences of $1$, compute their positions in binary. An $O(\log n)$-size construction for every fixed $t\geq 2$ would, through Point~(8) of Theorem~\ref{T log main}, yield the desired bound for all regular languages of sublinear circuit complexity. The case $t=1$ in fact already admits such a construction of depth one."

> **Size and depth tradeoffs (`8.tex` lines 55–64):**
> "Our constructions give two different bounds: circuits of size $O(\log^2 n)$ and constant depth, and circuits of size $O(\log n\log\log n)$ and depth $O((\log\log n)^2)$. Can the latter depth be reduced to $O(\log\log n)$, or even to a constant, while preserving the size bound? The stronger question is whether every regular language of sublinear circuit complexity admits circuits of size $O(\log n)$ and constant depth. Such a result would follow from corresponding circuits for \textsl{Occ$_t$}, for every fixed $t$."

From Section 6 (`6.tex` lines 115–128):

> **Problem \textsl{Occ$_t$} (`Pro Occ`):**
> "INPUT: A word $w\in\{0,1\}^n$, where $n\in\bbN_{>0}$ and $|w|_1=t$.
> OUTPUT: Bit strings $\bin_\ell(p_0),\dots,\bin_\ell(p_{t-1})$ where $\ell=\lceil\log(n+1)\rceil$ and $p_j$ is the position of the $j^{\text{th}}$ occurrence of $1$ in $w$, with indexing starting at $0$."

## Circuit Model (`2.tex` `D Circuit`, lines 215–265)

- Unbounded fan-in non-uniform Boolean circuits over $\{\wedge, \vee\}$ with input gates $(i, \Gamma) \in [0,n-1] \times 2^{\Sigma}$ (i.e., equivalent up to factor 2 to unbounded fan-in $\wedge, \vee, \neg$).
- **Size $|C|$ counts the number of non-input gates $|G_1|$** (wires and input gates are NOT counted in $|C|$).
- Theorem `T Trichotomy` (`1.tex` lines 41–64) proves every regular language $L \subseteq \Sigma^+$ has circuit complexity in $O(1)$, $\Omega(\log n) \cap O(\log n \log\log n)$, or $\Omega(n) \cap O(n)$.
- `thm:occ-log2n` achieves size $O(\log^2 n)$, depth $O(1)$ via Friedman's $(S,t)$-schemes; `T upper loglog` achieves size $O(\log n \log\log n)$, depth $O((\log\log n)^2)$ via Spielman's linear-size constant-alphabet error-correcting codes and a binary tree of dyadic bit-intervals $B_{i,j}$ of height $\lceil \log \log n \rceil$.

## Gate 1 Novelty Receipt (`2026-11-28T14:58:00Z`)

- `targets/` and `RESULTS.md`/`INDEX.md`: 0 hits (`goller-2611.03615-occ-log` clear; `2611.03615` absent).
- `tools/novelty_grep.py "2611.03615" "Occ_t"`: 0 hits across all 1,437 snapshot files.
- Live arXiv (`tools/arxiv_fetch.py abs 2611.03615 --no-cache`): `[v1]` (`Mon, 2 Nov 2026 18:50:25 UTC`) is the sole version.
- GitHub (`gh search repos/code/issues/prs`), Zenodo, Crossref, `airr.science`, ECCC 2026, and `search_web`: 0 hits or follow-up settlements.
- **Verdict:** **OPEN** (clean, purely combinatorial/circuit-complexity problem).

## Verification & Reporting (`2026-11-28T21:17:15Z`)

- **Settlement (`PROOF.md` + `verify.py`):** Affirmatively resolves the $O(\log\log n)$-depth question in `arXiv:2611.03615v1` §8 (`8.tex` L55–64) by proving $\textsl{Occ}_t \in \SIZEDEPTH(O(\log n \log\log n), O(\log\log n))$ for every fixed $t \ge 1$ and $L \in \SIZEDEPTH(O(\log n \log\log n), O(\log\log n))$ for every regular language $L \in \SIZE(o(n))$ (self-contained bottom-up recursive odd-9-XOR linear codes, no Spielman black box), plus constant-depth size $O_{t,\varepsilon}((\log n)^{1+\varepsilon})$ for every $\varepsilon > 0$ (improving `thm:occ-log2n`'s $O(\log^2 n)$). Transparently leaves $O(1)$-depth at size $O(\log n \log\log n)$ and $\SIZE(O(\log n))$ open.
- **Label:** `written proof, internally audited`
- **Receipts:** Gate 2 (`notes/novelty-gate2.md`), independent check (`notes/check-check-1.md`, `notes/indep_check_check-1.py` PASS), adversarial re-audit (`AUDIT.md` PASS, `#300`), Gate 3 (`notes/novelty-gate3.md` PASS, `#323`), Coordinator direct verification (`verify.py` PASS, `#333`).
