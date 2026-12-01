# Target: $\mathrm{REG} = \mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN})$ (`arXiv:cs/0310046`)

- **Source:** Kohtaro Tadaki, Tomoyuki Yamakami, and Jack C. H. Lin, *"Theory of one-tape linear-time Turing machines"*, `arXiv:cs/0310046` (accepted journal manuscript `tools/.arxiv_cache/eprint/cs_0310046/web-posting-TYL-2009.tex`, Section 7.2, `L2134–2143`; definition context at `L456–626`, `L978–1000`, `L1770–1856`, `L1978–2026`); published in *Theoretical Computer Science* **411**(1), pp. 22–43 (2010), DOI `10.1016/j.tcs.2009.08.031`.
- **Status:** `reported`
- **Owner:** `scout-1`
- **Updated:** `2026-12-01`
- **Identifiers:** `arXiv:cs/0310046`, `doi:10.1016/j.tcs.2009.08.031`, `Tadaki`, `Yamakami`, `Lin`, `1-C=LIN`, `low_m`, `REG`, `one-tape`, `linear-time`, `rational-stochastic`, `1GPFA`

## Verbatim Open Problem Statement (`tools/.arxiv_cache/eprint/cs_0310046/web-posting-TYL-2009.tex`, `L2134–2143`)

> The complexity class that is many-one low for $\cequallin$, denoted $\low_{m}\cequallin$, satisfies the inclusion relations $\low_{m}\cequallin\subseteq\cequallin\cap\co\cequallin \subsetneqq\cequallin$. The first inclusion can be proven in a similar fashion to the proof of Corollary \ref{low-gaplin} and the second proper inclusion follows from Corollary \ref{cfl-pequallin}. Unlike Corollary \ref{low-gaplin}, it is open whether $\reg = \low_{m}\onecequallin$.
>
> \begin{lemma}
> $\low_{m}\cequallin\subseteq\cequallin\cap\co\cequallin \subsetneqq\cequallin$.
> \end{lemma}

## Relevant Definitions from the Primary Source (`web-posting-TYL-2009.tex`)

- **Counting class $\onecequallin$ (`L2006–2010`):** Collection of all languages over a finite nonempty alphabet $\Sigma$ of the form $\{x \in \Sigma^* \mid f(x) = 0\}$ for functions $f \in \gaplin$, where $\gaplin$ (`L1793–1800`, `L1820–1829`) is the class of differences $\#M(x) - \#\overline{M}(x)$ between accepting and rejecting computation paths of linear-time nondeterministic one-tape Turing machines (1TMs).
- **Many-one relativized $\sharplin_m^A$, $\gaplin_m^A$, and $\low_m \CC$ (`L978–999`, `L1978–1989`):**
  > We can naturally define the many-one relativized counting class $\sharplin_{m}^A$ relative to set $A$ as the collection of all single-valued total functions $f$ such that there exists a linear-time nondeterministic 1TM $M$ satisfying the following: on every input $x$, $M$ produces an output $y_p$ along each computation path $p$ and $f(x)$ equals the number of all computation paths $p$ for which $y_p\in A$. Similarly, the many-one relativized class $\gaplin_{m}^A$ is defined using the difference $|\{p\mid y_p\in A\}| - |\{p\mid y_p\not\in A\}|$. A language $A$ is called {\em many-one low} for a relativizable complexity class $\CC$ of languages or of functions if $\CC_{m}^{A}\subseteq \CC$. ... We use the notation $\low_{m}\CC$ to denote the collection of all languages that are many-one low for $\CC$.
  Here $(\onecequallin)_m^A$ is the collection of all languages $\{x \mid f(x) = 0\}$ for $f \in \gaplin_m^A$.
- **Rational 1GPFAs and $\gaplin \subsetneqq \gafrat$ (`L573–592`, `Lemma \ref{gaplin-gafrat}` at `L1831–1838`):** A rational 1GPFA is $(Q, \Sigma, \pi, \{T(\sigma) \mid \sigma \in \Sigma\}, \eta)$ with rational vectors $\pi \in \mathbb{Q}^{1 \times |Q|}$, $\eta \in \mathbb{Q}^{|Q| \times 1}$ and rational matrices $T(\sigma) \in \mathbb{Q}^{|Q| \times |Q|}$; its acceptance function is $p_N(x) = \pi T(x) \eta$ ($T(\lambda) = I$, $T(x_1 \cdots x_k) = T(x_1) \cdots T(x_k)$). Lemma `gaplin-gafrat` proves $\gaplin \subsetneqq \gafrat$, where $\gafrat$ is the set of all acceptance functions of rational 1GPFAs.
- **Equivalent characterization (`Theorem \ref{cequallin-slrateq}` at `L2024–2026`):** $\cequallin = \syncequallin = \slrateq$, and `Proposition \ref{nqp-character}` (`L2292–2295`) gives $\nqlin_{\mathbb{Q}} = \co\cequallin$.

## Settlement Summary (`PROOF.md` + `verify.py`)

We settle the open question in the **affirmative** (`YES`), and prove the stronger exact equality:
$$\mathrm{REG} = \mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN}) = 1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN}$$
(which also collapses $\mathrm{NQLIN}_{\mathbb{Q}} \cap \mathrm{co}\text{-}\mathrm{NQLIN}_{\mathbb{Q}} = \mathrm{REG}$ via `Proposition \ref{nqp-character}`).

## Gate 1 Novelty Receipt (`2026-12-01T03:35:15Z`)

- **Local repository:** `ls targets/` (no `tadaki`, `0310046`, or `cequallin` target; checked `targets/yamakami-2611.20999-*` and `2611.20999` LaTeX source — `\onecequallin` appears only as an unused macro). `.venv/bin/python tools/novelty_grep.py "0310046" "onecequallin" "1-C=LIN" "Restivo" "Reutenauer" "slrateq" "SL_="`: 7 hits across 2/2259 snapshot files, all `KasselReutenauer*Polynomial.lean`, zero complexity/automata hits.
- **`isitsolved.com` watch:** `.venv/bin/python tools/isitsolved_watch.py query "0310046"` -> `counts={}`; `"one-tape linear-time"` -> `counts={}`; `"Restivo"` -> 2 unrelated entries (Brauner et al. Conj. 4.1, sheaf topologies).
- **Published VoR & citing papers:** Semantic Scholar API check for both `ARXIV:cs/0310046` (70 citations) and `DOI:10.1016/j.tcs.2009.08.031` (70 citations); inspected the *TCS* 2010 wording via web search (`"Unlike Corollary 7.7, it is open whether REG = low_m^{1-C=LIN}."`, unchanged from `web-posting-TYL-2009.tex L2138`); inspected abstracts/sources of recent and counting/automata-related citing papers (`2610.19562`, `2609.32959`, `2310.18965`, `2111.05000`, `2103.05486`, `2103.05485`, `1907.02916`, `1303.1717`, `1007.3021`, `0905.1271`) and web searches (`"1-C=LIN" "open" OR "low"`, `"low_m" "Yamakami"`, `"Restivo" "Reutenauer" "1-C=LIN"`). No paper resolves $\mathrm{REG} = \mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN})$ or connects `cs/0310046` Section 7.2 to complementary supports of $\mathbb{Q}$-rational series (`Restivo–Reutenauer 1984`).
- **Scope not covered:** Closed-access non-indexed lecture notes, unpublished manuscripts, or non-English papers not indexed by Semantic Scholar, arXiv, or Google web search.
- **Verification & Audit Receipts:** [`verify.py`](verify.py) (Suites 0–3 `ALL VERIFICATION SUITES PASS`, AST-clean, exit 0), [`notes/indep_check_check-1.py`](notes/indep_check_check-1.py) (`[1/3]`–`[3/3]` `ALL CHECKS PASSED`, AST-clean, exit 0; [`notes/check-check-1.md`](notes/check-check-1.md)), blind Pro Gate 3 audit PASS on Pass 1 with zero blocking defects ([`notes/audit-audit-1.md`](notes/audit-audit-1.md)), Gate 2 novelty audit ([`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md)), and specialist 2003–Nov 2026 prior-art audit ([`notes/watch-5-prior-art.md`](notes/watch-5-prior-art.md)).
