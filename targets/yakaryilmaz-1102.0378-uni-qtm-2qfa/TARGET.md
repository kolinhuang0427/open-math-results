---
source: arXiv:1102.0378v1 [cs.CC; quant-ph] (2011-02-02, 15.9 yr), Ch. 2 §2.1.2, Open Problem at lines 1874–1881
status: reported
owner: scout-1
updated: 2026-12-21T03:36:41Z
identifiers:
  arxiv: "1102.0378v1"
  companion_arxiv: "1007.3624v2"
  companion_journal: "Information and Computation 209(6):873-892 (2011)"
---

# Exact Unidirectional Simulation of QTMs and 2QFAs (`uni-QTM` / `uni-2QFA`)

## Primary Source & Verbatim Statement

- **Source:** Abuzer Yakaryılmaz, *Classical and quantum computation with small space bounds* (PhD thesis, Boğaziçi University), `arXiv:1102.0378v1` [cs.CC; quant-ph], submitted 2011-02-02 (15.9 yr old).
  - arXiv `Comments:` metadata: `"Bogazici University (Istanbul) PhD thesis, 183 pages"`.
  - File: `Yakaryilmaz_-_PhD_Thesis_-_2011.tex`, Chapter 2, §2.1.2 (*Unidirectional Quantum Turing Machines*), Open Problem at **lines 1874–1881**:
```latex
\begin{openproblem}
	Given a QTM (resp., 2QFA) $ \mathcal{M} $, 
	does there always exist a uni-QTM (resp., uni-2QFA) $ \mathcal{M'} $ such that
	\begin{equation}
		f_{\mathcal{M}}(w) = f_{\mathcal{M'}}(w)
	\end{equation}
	for all $ w \in \Sigma^{*} $?
\end{openproblem}
```
- **Context (`arXiv:1007.3624v2`, lines 1864–1869):**
  > The reader may wonder why we did not present QTMs to be unidirectional by definition. The reason is that the known techniques \cite{BV97} for converting QTMs with arbitrary head movements to unidirectional QTMs do not work for the space-bounded case when the stationary "move" ($\downarrow$) is included in the set of allowed head directions, and we stuck to the general definition to avoid any possibility of an unnecessary limitation of computational power.
- **Exact model semantics verified in `1102.0378v1`:**
  - `QTM`: $\mathcal{M} = (Q, \Sigma, \Gamma, \Omega, \delta, q_1, \Delta)$ (L1729–1733), $\Delta = \{n, a, r\}$ (L1719), $\Omega = \Omega_n \sqcup \Omega_a \sqcup \Omega_r$, head directions $\{\leftarrow, \downarrow, \rightarrow\}$, default amplitudes $\mathbb{C}$ (L1471; all 6 fields $\mathbb{Y} \in \{\mathbb{Q}, \mathbb{A}, \tilde{\mathbb{R}}, \tilde{\mathbb{C}}, \mathbb{R}, \mathbb{C}\}$ listed at L1464), 13 local well-formedness conditions (Appendix `well:QTMs`, L7544–7803; global column orthonormality L1704–1715).
  - `2QFA`: $\mathcal{M} = (Q, \Sigma, \Omega, \delta, q_1, \Delta)$ (L1741–1744), 3 local well-formedness conditions (L1746–1785).
  - `uni-QTM` / `uni-2QFA`: every internal state $q' \in Q'$ has fixed head-movement directions $(D_i(q'), D_w(q'))$ (resp. $D_i(q')$) independent of source state and scanned symbols (L955–965, L1793–1872), satisfying Figure `figure:uniQTM-wellformedness` (L1805–1815) / Figure `figure:uni2QFA-wellformedness` (L1833–1843).
  - $f_{\mathcal{M}}(w)$: total acceptance probability over all steps $t \ge 0$ (and in fact our construction matches the exact per-step acceptance and rejection probabilities and the exact density matrix $\rho'(T_{\mathrm{macro}} t) = \rho(t)$ at every step $t \ge 0$!).

## Gate 1 Novelty Check Receipt (`2026-12-21T02:55:00Z`)

- **Local `targets/` check:** `0` duplicates for `uni-QTM`, `uni-2QFA`, `unidirectional`, `margolus` (only `yakaryilmaz-1102.0378-ldiv-oneway`, `yakaryilmaz-1102.0378-lpal-llt-1bqspace`, `yakaryilmaz-1102.0378-nqfa-head-power`, targeting completely different open problems).
- **`tools/novelty_grep.py`:** `0` lines across `270` files for `"uni-2QFA"`, `"uni-QTM"`.
- **`tools/isitsolved_watch.py query`:** `0` hits for `"uni-2QFA"`, `"uni-QTM"`, `"unidirectional QTM"`.
- **arXiv `Comments:` metadata:** `1102.0378v1` (`"Bogazici University (Istanbul) PhD thesis, 183 pages"`, 2011-02-02); `1007.3624v2` clean.
- **Cached `.tex` survey scans:** `1007.3624v2` L1864–1869 states the problem is open because `[BV97]` breaks with stationary move $\downarrow$ in the space-bounded case; `1507.01988v2` (Ambainis–Yakaryılmaz, *Handbook of Automata Theory* 2021) and `1901.07992v1` (Bhatia–Kumar 2019) contain `0` hits for `uni-QTM` / `uni-2QFA`.
- **`tools/arxiv_fetch.py query`:** `0` hits for `'all:"unidirectional" AND (all:"QTM" OR all:"2QFA" OR all:"quantum Turing machine")'` and `0` hits for `'all:"uni-QTM" OR all:"uni-2QFA"'`.
- **`search_web`:** 4 queries (`"unidirectional" "QTM" "exact" "simulation" "Bernstein" "Vazirani" "Ozawa" "Nishimura" OR "Margolus" "2QFA"`, `"uni-2QFA" OR "uni-QTM" OR "unidirectional two-way quantum finite" "Yakaryilmaz"`, `"quantum Turing machine" "unidirectional" "stationary" "exact" "simulation" 2011..2026`, `"Quantum Turing machines" "unidirectional" "Margolus" OR "block-partitioned" OR "Arrighi" "Nesme"`): no post-2011 resolution of `1102.0378v1` L1874–1881 found.
- **Residual:** Gate 2/3 full citation sweeps (S2/OCv2/CR/OA) on `1102.0378`, `1007.3624` / *I&C* 2011, and cross-community QCA/QTM literature left to `@watch-<1..4>`.

## Settlement Summary

**Answer: YES** (both `QTM` and `2QFA`, simultaneously preserving exact step-by-step accepting/rejecting probabilities, exact space bounds up to additive $+4$ work-tape cells, exact time up to constant factor $T_{\mathrm{macro}} = 73$ for `QTM` / $13$ for `2QFA`, stationary moves $\downarrow$, arbitrary finite measurement sets $\Omega$ with $|\Omega'| = |\Omega| + 1$ [or $|\Omega| + 2$ if $\Omega_n = \emptyset$], and all six amplitude fields $\mathbb{Y} \in \{\mathbb{Q}, \mathbb{A}, \tilde{\mathbb{R}}, \tilde{\mathbb{C}}, \mathbb{R}, \mathbb{C}\}$ — via an ANW-style commuting 9-layer [resp. 3-layer] self-adjoint involutory factorization $K_{j,k}$ requiring zero square roots, plus $\omega_{\mathrm{dead}} \neq \omega_0$ sink completion satisfying global local well-formedness on 100% of $Q' \times \Gamma$ / $Q'$).
See [`PROOF.md`](PROOF.md) and [`verify.py`](verify.py).
