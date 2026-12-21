---
source: arXiv:1102.0378v1 [cs.CC] (Yakaryılmaz PhD thesis, 2011-02-02), Section 3.1.1, Open Problems at lines 3156–3162
status: reported
owner: scout-1
updated: 2026-12-21T02:45:57Z
identifiers:
  - arXiv:1102.0378v1
  - arXiv:1007.3624v2
  - doi:10.1016/j.ic.2011.01.008
  - target:L_div
  - target:L_YS
  - target:one-way-PrQSPACE(1)
  - target:PrQSPACE(1)
---

# `yakaryilmaz-1102.0378-ldiv-oneway`

## Primary Source & Exact Verbatim Statements

- **Source:** Abuzer Yakaryılmaz, *Classical and quantum computation with small space bounds (PhD thesis)*, `arXiv:1102.0378v1` [cs.CC; quant-ph], submitted 2011-02-02 (15.9 yr old).
  - arXiv `Comments:` metadata: `"Bogazici University (Istanbul) PhD thesis, 183 pages"`.
  - File: `Yakaryilmaz_-_PhD_Thesis_-_2011.tex`, Chapter 3 (`\label{uerr}`, *Sublogarithmic-Space Unbounded-Error Computation*), Section 3.1.1 (`\label{uerr:probabilistic-versus-quantum}`, *Probabilistic versus Quantum Computation with Sublogarithmic Space*).

- **Language definition (lines 3122–3126):**
```latex
\begin{theorem}
 The nonstochastic language\footnote{See page 88 on \cite{SS78}.}
	\begin{equation} L_{div}=\{ a^{n}ba^{kn} \mid k,n \in \mathbb{Z}^{+} \} 
	\end{equation} can be recognized by a 2QFA with unbounded error.
\end{theorem}
```

- **Open Problem 1 (lines 3156–3158):**
```latex
\begin{openproblem}
	Is $ L_{div} $ in one-way-PrQSPACE(1)?
\end{openproblem}
```

- **Open Problem 2 (lines 3160–3162):**
```latex
\begin{openproblem}
	Is one-way-PrQSPACE(1) $ \subsetneq $ PrQSPACE(1)?  
\end{openproblem}
```

- **Companion rigorous theorem in journal paper (`arXiv:1007.3624v2` [cs.CC; quant-ph], *Information and Computation* 209(6):873–892, June 2011, `doi:10.1016/j.ic.2011.01.008`, lines 1472–1476):**
```latex
\begin{theorem}
 The  language
	\[ L_{YS}=\{ a^{n-1}ba^{kn} \mid n>1,k > 0 \} \] is nonstochastic,
	and can be recognized by a 2KWQFA with unbounded error.
\end{theorem}
```
  (Note: the sketch proof of `L_{div} \in \mathrm{PrQSPACE}(1)` in `1102.0378` lines 3127–3154 has an off-by-one between the round-trip length `2(n+1)` on `¢ a^n b` and `2n`; the journal paper `1007.3624v2` corrects this rigorously using `L_{YS} = \{a^{n-1} b a^{kn} \mid n > 1, k > 0\}`. Our proof settles **both** open problems rigorously without relying on the off-by-one sketch: we prove that for every fixed integer `c >= 0`, `L^{(c)} = \{a^{n-c} b a^{kn} \mid n, k \in \mathbb{Z}^+,\; n > c\} \notin \mathrm{one\text{-}way\text{-}PrQSPACE}(1)`, so `c = 0` gives **NO** for Open Problem 1 (`L_{div}`), and `c = 1` combined with `L_{YS} \in \mathrm{PrQSPACE}(1)` from `1007.3624v2` gives **YES** for Open Problem 2!)

## Relevant Model Definitions (`1102.0378v1`)

- Section 1.5 (`\label{sbc:language-recognition}`, lines 670–725): A language $L \subseteq \Sigma^*$ is recognized by $\mathcal{M}$ with **strict cutpoint** $\lambda \in \mathbb{R}$ if $L = \{w \in \Sigma^* \mid f_{\mathcal{M}}(w) > \lambda\}$, with **nonstrict cutpoint** $\lambda \in \mathbb{R}$ if $L = \{w \in \Sigma^* \mid f_{\mathcal{M}}(w) \ge \lambda\}$, and with **unbounded error** if with either strict or nonstrict cutpoint.
- Section 1.6 (`\label{sbc:space-classes}`, lines 1440–1493): Default amplitudes for quantum space classes are $\mathbb{C}$ (line 1471). $\mathrm{PrQSPACE}(s)$ denotes languages recognized by strongly $O(s)$-space-bounded QTMs with unbounded error; the prefix `one-way-` restricts the input tape head movement to $\{\downarrow, \rightarrow\}$ (stationary or right; no left moves).
- Chapter 2 (`\label{qtm:general-framework}`, `\label{qtm:QTMs}`, lines 1622–1733, Appendix A line 7544): General QTMs $M = (Q, \Sigma, \Gamma, \Omega, \delta, q_1, \Delta)$ with $\Delta = \{n, a, r\}$, $\Omega = \Omega_n \sqcup \Omega_a \sqcup \Omega_r$, finite register initialized and selectively measured at each step, and well-formedness $\sum_{\omega \in \Omega} E_\omega^\dagger E_\omega = I$. This strictly generalizes `Wa98`-QTMs, `Wa03`-QTMs, `CQTM`s, `uni-QTM`s, and `1KWQFA`s (lines 1789–2255).

## Gate 1 Novelty Check Receipt (`2026-12-21T02:20:00Z`)

- **Local `targets/` collision check:** `ls targets/` checked for `1102.0378`, `1007.3624`, `ldiv`, `prq`, `yakar` — 0 collisions with `L_{div}`, `L_{YS}`, or `one-way-PrQSPACE(1)`.
- **`tools/novelty_grep.py`:** 0 lines across 268 files for `"1102.0378"`, `"PrQSPACE"`, `"L_{div}"`, `"one-way-PrQSPACE"`, `"L_{YS}"`, `"L_YS"`, `"1606.08764"`, `"Yak12A"`.
- **`tools/isitsolved_watch.py query --no-fail`:** 0 hits for `"1102.0378"`, `"1007.3624"`, `"Yakaryilmaz"`, `"PrQSPACE"`, `"one-way-PrQSPACE"`; 3 unrelated Galois-theory hits for `"L_div"`.
- **arXiv `Comments:` metadata:**
  - `1102.0378v1`: `"Bogazici University (Istanbul) PhD thesis, 183 pages"` (clean).
  - `1007.3624v2`: `"A preliminary version of this paper appeared in the Proceedings of the Fourth International Computer Science Symposium in Russia, pages 356--367, 2009"`, Journal ref: *Information and Computation* 209(6):873–892, June 2011 (clean).
- **Citation & literature checks:**
  - Semantic Scholar citations of `1102.0378`: 6 citers total (`1507.01988`, `1404.2761`, `1102.3093`, `1102.0666`, `1007.3624`, `1011.1201`); none settle L3156 or L3160.
  - CrossRef `10.1016/j.ic.2011.01.008`: `is-referenced-by-count=59`; OpenCitations v2: 71 citing records; OpenAlex `W2164423904`: `cited_by_count=96` (S2/CR/OA detail calls hit `429`).
  - Cached `.tex` inspection of `1507.01988` (Ambainis–Yakaryılmaz 2015, *Handbook of Automata Theory* survey) and `1606.08764` (Yamakami, DLT 2015 / arXiv 2016, *Complexity Bounds of Constant-Space Quantum Computation*): neither resolves `L_{div} \in \mathrm{one\text{-}way\text{-}PrQSPACE}(1)` or `one-way-PrQSPACE(1) \subsetneq PrQSPACE(1)`. Note `1606.08764` lines 630–646 separates **real-time** `1qfa` (no stay moves, equals $\mathrm{SL}_\mathbb{R}$) from 2-way `2qfa` (using `L_{NH}`), NOT `1.5-way` / `one-way-PrQSPACE(1)` (which allows stay moves and contains `L_{NH}`!).
  - Cross-community synonym `search_web` queries covering `"one-way-PrQSPACE"`, `"PrQSPACE(1)"`, `"L_div"`, `"L_YS"`, `"a^n b a^{kn}"`, `"1.5-way quantum finite automata"`, `"1.5QFA"`, `"1.5KWQFA"`, `"Superiority of one-way and realtime quantum machines"`: no resolution found; both open problems remain open in the literature.

## Summary of Settlement

- **Open Problem 1 (`1102.0378` L3156–3158):** **NO** — $L_{div} \notin \mathrm{one\text{-}way\text{-}PrQSPACE}(1)$ (over all $\mathbb{C}$ amplitudes, for any strict or nonstrict cutpoint $\lambda \in \mathbb{R}$, covering general one-way QTMs as well as `Wa98`, `Wa03`, `CQTM`, `uni-QTM`, and `1KWQFA` variants).
- **Open Problem 2 (`1102.0378` L3160–3162):** **YES** — $\mathrm{one\text{-}way\text{-}PrQSPACE}(1) \subsetneq \mathrm{PrQSPACE}(1)$ (since $L_{YS} \in \mathrm{PrQSPACE}(1)$ by the explicit unitary 2KWQFA of `1007.3624v2`, and our theorem gives $L_{YS} \notin \mathrm{one\text{-}way\text{-}PrQSPACE}(1)$).
- See [PROOF.md](PROOF.md) and exact-arithmetic verifier [verify.py](verify.py).
