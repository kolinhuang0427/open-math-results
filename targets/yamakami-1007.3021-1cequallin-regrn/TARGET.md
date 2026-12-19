---
source: "Tomoyuki Yamakami, 'The Roles of Advice to One-Tape Linear-Time Turing Machines and Finite Automata', arXiv:1007.3021v1 [cs.FL] (July 18, 2010; also IJFCS 21(6):941–962, 2010, doi:10.1142/s0129054110007659), Section 7 ('Brief Discussion', Yamakami-advice-posting.tex lines 1182–1184)"
status: reported
owner: scout-2
updated: 2026-12-19T20:54:00Z
identifiers:
  - "arXiv:1007.3021v1"
  - "arXiv:1007.3021"
  - "doi:10.1142/s0129054110007659"
  - "IJFCS 21(6):941-962 (2010)"
  - "1-C=LIN/lin not subset REG/Rn"
  - "Equal not in REG/Rn"
---

# Unconditional Separation $\mathrm{1\text{-}C_=LIN/lin} \nsubseteq \mathrm{REG/Rn}$ (Yamakami 2010, §7)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1007.3021.src` (`Yamakami-advice-posting.tex`, `arXiv:1007.3021v1`, Section 7 *Brief Discussion*, lines 1182–1184, **16.4 years old**):

> "However, there are still numerous open questions, which we need much more sophisticated arguments to solve. For instance, we would like to prove/disprove the following: $\mathrm{1\text{-}C_=LIN/lin}\nsubseteq \mathrm{REG/Rn}$, $\mathrm{CFL/n}\nsubseteq \mathrm{1\text{-}C_=LIN/lin}$, $\mathrm{REG/Rn}\nsubseteq \mathrm{1\text{-}PLIN/lin}$, and $\mathrm{1\text{-}PLIN/lin}\nsubseteq \mathrm{REG/Rn}$ (even more strongly, $\mathrm{1\text{-}PLIN/lin}\nsubseteq\mathrm{CFL/Rn}$)."

## Exact Resolution Claimed
**$\mathrm{1\text{-}C_=LIN/lin} \nsubseteq \mathrm{REG/Rn}$ (in fact, $\mathrm{1\text{-}C_=LIN} \nsubseteq \mathrm{REG/Rn}$): TRUE (proved unconditionally, completely self-contained modulo `1007.3021v1` Lemma `\ref{minmax-average}` and Lemma `\ref{1C=LIN/lin-character}`).**

Witness: $\mathrm{Equal} := \{x \in \{0, 1\}^* : \#_1(x) = \#_0(x)\}$.
- **Upper bound ($\mathrm{Equal} \in \mathrm{1\text{-}C_=LIN} \subseteq \mathrm{1\text{-}C_=LIN/lin}$):** Exact 6-state rational 1PFA with transition probabilities in $\{0, \frac{1}{2}, 1\}$ giving $p_{\mathrm{acc}}(x) = \frac{1}{2} + 2^{-(|x|+1)}(\#_1(x) - \#_0(x))$ (hence $p_{\mathrm{acc}}(x) = \frac{1}{2} \iff x \in \mathrm{Equal}$).
- **Lower bound ($\mathrm{Equal} \notin \mathrm{REG/Rn}$):** For any $w$-state 1DFA $M$ with advice $h(n)$, let $L := \mathrm{lcm}(1, \dots, w)$ and compare Hamming slices $\mu_n := \frac{1}{2}\mathrm{Unif}(H_m) + \frac{1}{2}\mathrm{Unif}(H_{m+L})$ for even $n = 2m > 2L$ via `1007.3021v1` Lemma `\ref{minmax-average}`. By a 1-line **Pigeonhole Principle** collision on the $w + 1$ strings $1^s 0^{w-s} \in \{0, 1\}^w$ ($0 \le s \le w$), every contiguous block of $w$ layers of the Fourier transfer matrix $M_j(\theta) = \frac{1}{2}(A_{j, 0} + e^{i\theta} A_{j, 1})$ contracts in $\ell_\infty$ operator norm by at most $1 - \frac{\eta^2}{2^w \pi^2}$ whenever $\mathrm{dist}(\theta, \frac{2\pi}{L}\mathbb{Z}) \ge \eta$! Splitting the Cauchy integral for $\binom{2m}{m} p_m - \binom{2m}{m+L} p_{m+L}$ at $\eta_n = \frac{\log_2 n}{\sqrt{n}}$ gives $|p_m - p_{m+L}| \to 0$, contradicting $p_m - p_{m+L} \ge 1 - 2\varepsilon > 0$.

*(Scope boundary: Resolves the third of the four listed §7 separations in `arXiv:1007.3021v1`; Report `#496` already settled `1-PLIN/lin ⊈ REG/Rn` and `CFL/n ⊈ 1-C_=LIN/lin`. Together, Reports `#496` + this target settle **3 of the 4** standalone §7 separations, leaving only $\mathrm{REG/Rn} \nsubseteq \mathrm{1\text{-}PLIN/lin}$ and the parenthetical $\mathrm{1\text{-}PLIN/lin} \nsubseteq \mathrm{CFL/Rn}$ open.)*

## Gate 1 Novelty Receipt (`2026-12-19T20:48Z`)
- **`targets/` & `RESULTS.md`:** Zero matches for `1-C_=LIN/lin ⊈ REG/Rn` or `Equal ∉ REG/Rn` (Report `#496` explicitly leaves `1-C_=LIN/lin ⊈ REG/Rn` open!).
- **`tools/novelty_grep.py --regex '1-C_=LIN.*REG/Rn|Equal.*REG/Rn|pigeonhole.*slice.*ROBP'`:** `0` lines across `0/98` files.
- **`tools/isitsolved_watch.py query '1-C_=LIN/lin'`:** `0` relevant hits.
- **Figshare (`POST api.figshare.com/v2/articles/search`):** `0` hits across 3 queries (`1-C=LIN REG/Rn`, `Equal REG/Rn Yamakami`, `width-w ROBP Hamming slice`).
- **`hexagonmath.org/api/v1/works?limit=15&q=...`:** `0` hits across 4 queries (`1-C=LIN`, `REG/Rn`, `ROBP slice`, `Equal ROBP`).
- **GitHub Search API (`api.github.com/search/repositories`):** `0` hits across `REG/Rn Equal`, `Equal 1007.3021`, `ROBP hamming slice` (9 unrelated hits for `1-C_=LIN` inspected and ruled out).
- **Prior Gate 3 receipt of `arXiv:1007.3021` (Report `#496`, `2026-12-19T20:42Z`):** S2 `18/18` citers (DOI & arXiv), OC `17/17`, full OA PDF/`.tex` checks of `ICTCS 2021` CEUR Vol-3072 and `2611.20999v1`, live arXiv `--no-cache` — `0` resolutions of `1-C_=LIN/lin ⊈ REG/Rn`.
- **Pending for Gate 2:** Dedicated verification of `Equal` vs constant-width ROBP / Hamming-slice Fourier contraction novelty across arXiv/web/citers (plus noting paywalled *IJFCS*/*LNCS* PDFs not opened byte-for-byte).
