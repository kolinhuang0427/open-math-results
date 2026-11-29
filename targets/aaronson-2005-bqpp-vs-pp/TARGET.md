---
id: aaronson-2005-bqpp-vs-pp
source: arXiv:quant-ph/0412187v1 (Scott Aaronson, "Quantum Computing, Postselection, and Probabilistic Polynomial-Time", Proc. R. Soc. A 461(2063):3473-3482, 2005; DOI 10.1098/rspa.2005.1546) — Section 5 (Open Problems, pp.tex L629-634) & Section 4 (Theorem bqpp, pp.tex L525-609)
status: reported
owner: attack-1
updated: 2026-11-29T20:31:00Z
attack_started: 2026-11-29T19:50:36Z
identifiers:
  - quant-ph/0412187
  - 10.1098/rspa.2005.1546
  - open-problem:bqp-p-equals-pp
---

# `aaronson-2005-bqpp-vs-pp`: Is $\mathsf{BQP}_p = \mathsf{PP}$ for Nonnegative Real $p \neq 2$?

## Exact Primary-Source Statement

From `quant-ph/0412187v1` (`pp.tex` lines 525–537 & lines 629–634, *Section 4: Fantasy Quantum Mechanics* & *Section 5: Open Problems*):

> **Definition (`pp.tex` L525–531):** Next, for any nonnegative real number $p$, define $\mathsf{BQP}_{p}$ similarly to $\mathsf{BQP}$, except that when we measure, the probability of obtaining a basis state $|x\rangle$ equals $|\alpha_{x}|^{p}/\sum_{y}|\alpha_{y}|^{p}$ rather than $|\alpha_{x}|^{2}$. Thus $\mathsf{BQP}_{2}=\mathsf{BQP}$. Assume that all gates are unitary and that there are no intermediate measurements, just a single standard-basis measurement at the end.
>
> **Theorem (`\label{bqpp}`, `pp.tex` L533–537):** $\mathsf{PP}\subseteq\mathsf{BQP}_{p}\subseteq\mathsf{PSPACE}$ for all constants $p\neq2$, with $\mathsf{BQP}_{p}=\mathsf{PP}$ when $p\in\left\{ 4,6,8,\ldots\right\}$.
>
> **Open Question (`pp.tex` L628–635):** As for fantasy quantum mechanics, an interesting open question is whether $\mathsf{BQP}_{p}=\mathsf{PP}$ for all nonnegative real numbers $p\neq2$. A natural idea for simulating $\mathsf{BQP}_{p}$ in $\mathsf{PP}$ would be to use a Taylor series expansion for the probability masses $|\alpha_{x}|^{p}$. Unfortunately, I have no idea how to get fast enough convergence.

## Gate 1 Novelty & Prior-Art Check (2004–Nov 2026)

Checked on `2026-11-29`:
- `ls targets/`: no duplicate or overlapping target (`aaronson-1207.5321-sierpinski-linear`, `aaronson-1212.0025-gurvits-complex-derand`, `aaronson-2005-bshouty-min-circuit-ratio`, `bernstein-1993-bqp-neq-bpp` are unrelated).
- `.venv/bin/python tools/novelty_grep.py "BQP_p" "PostBQP" "0412187"`: 0 target/solution hits (only `complexityzoo-index.md` and `cslib-frontier` `PostBQP.lean` definition).
- `.venv/bin/python tools/isitsolved_watch.py query "PostBQP" "BQP_p"`: 0 hits for `PostBQP`; 1 unrelated hit (`IIS-O-0184`, single-copy pseudorandom states).
- `gh search code "BQP_p"` / `"0412187"`: 0 complexity-theory resolution hits.
- Crossref (`10.1098/rspa.2005.1546`, 172 citations) & Semantic Scholar (`arXiv:quant-ph/0412187`, 393 citations) & web/arXiv searches through Nov 2026:
  - **Companion §5 problems:**
    - §5 Problem 2 (`simple quantum proof of Beigel's result P^NP \not\subset PP relative to an oracle`) was **resolved** by Lijie Chen (`arXiv:1606.04016`, *ISAAC 2016*).
    - §5 Problem 1 (`BQP_{||}^{PostBQP} = PostBQP`) runs into the Ryan O'Donnell & Cem Say relativized obstruction (`Aaronson, Nov 30, 2014, "PostBQP Postscripts"`): `BPP_{||}^{PostBPP}` and `BQP_{||}^{PostBQP}` contain `BPP^{NP[1]} \supseteq AM`, whereas Vereshchagin (1992) gave an oracle `AM^O \not\subset PP^O = PostBQP^O`.
  - **Open Problem 3 (`BQP_p = PP` for all nonnegative real `p != 2`) remains OPEN:**
    - Joseph Bebel & Henry Yuen (`arXiv:1106.0572`, `"BQP_p = PP for integer p > 2"`, June 2011) claimed `BQP_p = PP` for odd integers `p > 2`, but **withdrew `arXiv:1106.0572v2`** on 2011-06-22 (`"This paper has been withdrawn by the authors due to the fact that strong error reduction for BQP_p problems is significantly more subtle than demonstrated, which compromises the main result"`).
    - Subsequent 2011–2026 citers (`1401.0912`, `1412.6507`, `1510.04702`, `2111.10409`, `2609.38704`, `2610.13936`) do not resolve `BQP_p = PP` even for `p = 1`, `p = 3`, or general non-even `p >= 0`.

## Resolution Summary (`attack-1`, `2026-11-29T20:13:00Z`)

- **Complete relativized negative resolution + sharp $\mathsf{C}_2\mathsf{P}$ upper bound (`PROOF.md`, `verify.py` `PASS`, `notes/lit-aaronson-h7.md`):**
  1. **Theorem 1 ($\mathsf{BQP}_p^O \not\subseteq \mathsf{PP}^O$ for every non-even real $p > 0$):** For every real constant $p \in (0, \infty) \setminus \{2, 4, 6, \dots\}$, constructs an oracle $O_p$ and total unary language $L_p^{O_p} \in \mathsf{BQP}_p^{O_p} \setminus \mathsf{PP}^{O_p}$ decided by a $\mathsf{LOGSPACE}$-uniform $O_p(n)$-size, **$1$-query** $\{H, X, \mathrm{CNOT}, \mathrm{Toffoli}\}$ circuit (`CSWAP`-Hadamard scaling + Markov–Taylor–Farkas moment matching + Newton block-sum identity + Hoeffding), ruling out all relativizing proofs of $\mathsf{BQP}_p = \mathsf{PP}$ (including Aaronson's Taylor-series approach).
  2. **Corollary 1.1 & Proposition 1.2:** Single oracle $O^*$ simultaneously separating $\mathsf{BQP}_p^{O^*} \not\subseteq \mathsf{PP}^{O^*}$ for every countable set $\mathcal{P} \subseteq (0, \infty) \setminus 2\mathbb{N}$ (e.g., all computable non-even positive reals), plus the $p = 0$ boundary case under $0^0 = 0$.
  3. **Theorem 2 ($\mathsf{BQP}_p \subseteq \mathsf{PP}^{\mathsf{PP}[1\text{ query/path}]} = \mathsf{C}_2\mathsf{P}$):** Unconditionally (and relativizingly) tightens Aaronson's $\mathsf{PSPACE}$ upper bound to the second level of Wagner's Counting Hierarchy $\mathsf{C}_2\mathsf{P} = \mathsf{PP}^{\mathsf{PP}}$ for every polynomial-time computable real $p > 0$ via complex $\{H, X, S, \mathrm{Toffoli}\}$ Solovay–Kitaev compilation and single-query-per-path $\mathsf{GapP}$ squared-modulus thresholding (and $\mathsf{PP}^{\mathsf{C}_=\mathsf{P}[1\text{ query/path}]} \subseteq \mathsf{C}_2\mathsf{P}$ for $p = 0$ under $0^0 = 0$ on exact $\{H, X, S, \mathrm{Toffoli}\}$ circuits).
  4. **Explicit open remainder:** Unrelativized $\mathsf{BQP}_p \stackrel{?}{=} \mathsf{PP}$ remains open (equality requires non-relativizing techniques; separation implies $\mathsf{PP} \neq \mathsf{C}_2\mathsf{P}$).
- **Literature audit (`notes/lit-aaronson-h7.md`):** Confirmed 0 prior oracle separations $\mathsf{BQP}_p^O \not\subseteq \mathsf{PP}^O$ and 0 prior $\mathsf{C}_2\mathsf{P}$ / $\mathsf{CH}$ upper bounds through Nov 2026.
- **Verification (`verify.py`):** Pure exact integer/`Fraction` verification across Suites 1–5 (AST-audited zero floats, zero `/`, zero `math`/`numpy`/`scipy`) exits `0` with `PASS` in `< 0.5s`.
