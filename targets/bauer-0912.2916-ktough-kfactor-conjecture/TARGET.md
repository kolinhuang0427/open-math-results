---
source: arXiv:0912.2916v2 (v1 2009-12-15; v2 2011-03-08; Graphs Combin. 28(2):149-166, 2012)
status: reported
owner: scout-1
updated: 2026-12-20
identifiers:
  - arXiv:0912.2916
  - arXiv:0912.2916v2
  - arXiv:0912.2916v1
  - doi:10.48550/arXiv.0912.2916
  - doi:10.1007/s00373-011-1044-z
---

# Target: Disproof of Bauer–Broersma–van den Heuvel–Kahl–Schmeichel's `k`-Tough to `k`-Factor Degree-Sequence Conjecture (`0912.2916`)

## Primary Source Statement (Exact Verbatim Quote)

**Paper:** D. Bauer, H. Broersma, J. van den Heuvel, N. Kahl, and E. Schmeichel, *"Degree Sequences and the Existence of $k$-Factors"*, `arXiv:0912.2916v1` (15 Dec 2009) / `arXiv:0912.2916v2` (8 Mar 2011; cached in `tools/.arxiv_cache/eprint/0912.2916v2.src`, file `kfactor-new03.tex`, **17.0 yrs v1 / 15.8 yrs v2**; published online 2 Apr 2011 in *Graphs and Combinatorics* **28**(2):149–166, 2012, `doi:10.1007/s00373-011-1044-z`).

**Standing convention (`kfactor-new03.tex`, L908):**
> We again set $d_0=0$.

*(Confirmed explicitly for $b = 0$ in the proof at L1037: "This also holds if $b=0$, since we set $d_0=0$, and $r=a+k+q-2\ge0$ because $k\ge2$.")*

**Theorem `\ref{thm:k-factor}` (`kfactor-new03.tex`, L910–927):**
> \begin{thm}\label{thm:k-factor}
>   \quad Let $\pi = (d_1 \leq \dots \leq d_n)$ be a graphical degree
>   sequence, and let $k \geq 2$ be an integer such that $kn$ is even.
>   Suppose{
>
>     \qitemm{(i)}$d_1\ge k$;
>
>     \qitemm{(ii)}for all $a,b,q$ with $0\le a<\frac12 n$, $0\le b\le n-a$
>     and $\max\{0,a(k-b)+2\}\le q\le n-a-b$ so that
>     $\sum\limits_{i=1}^bd_i\le kb+ab-ka+q-2$, the following holds: Setting
>     $r=a+k+q-2$ and $s=n-\max\{0,b-k+1\}-\max\{0,q-1\}-1$, we have
>
>     \leavevmode\hbox to10mm{\hss}\hbox to10mm{$(*)$\hss}$r\le s$ and
>     $d_b\le r$, or $r>s$ and $d_{n-a-b}\le s$ \ $\Longrightarrow$ \
>     $d_{n-a}\ge\max\{r,s\}+1$.
>
>   }Then $\pi$ is forcibly $k$-factor graphical.
> \end{thm}

**Theorem `\ref{tough}` (`kfactor-new03.tex`, L1094–1101):**
> \begin{thm}[\cite{BBKSV2}]\label{tough}
>   \; Let $t\ge1$, and let $\pi=(d_1 \leq \dots \leq d_n)$ be graphical with
>   $n > (t+1) \lceil t \rceil / t$. If
>   $$d_{\lfloor i/t \rfloor} \leq i \; \Longrightarrow \;
>   d_{n-i} \geq n-\lfloor i/t \rfloor,\qquad \text{for $t \le i <
>     tn/(t+1)$},$$
>   then $\pi$ is forcibly $t$-tough graphical.
> \end{thm}

**Conjecture (`kfactor-new03.tex`, L1114–1119, unnumbered; shared-counter `Conjecture 4.8` under `\newtheorem{conj}[thm]{Conjecture}`):**
> \begin{conj}
> \quad Let $\pi = (d_1 \leq \dots \leq d_n)$ be graphical, and let
> $k \geq 2$ be an integer with $n> k+1$ and $kn$ even. If $\pi$ is forcibly
> $k$-tough graphical by Theorem~\ref{tough}, then $\pi$ is forcibly
> $k$-factor graphical by Theorem \ref{thm:k-factor}.
> \end{conj}

*(Note: in `Theorem \ref{tough}`, the variable $i$ is integer-indexed, as in \cite{BBKSV2} and the authors' survey `arXiv:1405.5760` Theorem `\ref{thm:331}`.)*

## Non-Claims
- We do **not** claim anything about Conjecture `\ref{conj:superpoly}` (superpolynomial growth of nonredundant conditions, L852–858) or the unnumbered $(\pi_n, (n+2)/4)$ conjecture (L1082–1084).
- We do **not** dispute the validity of Theorem `\ref{thm:k-factor}`, Theorem `\ref{tough}`, or Theorem `\ref{J4-2}` (Enomoto–Jackson–Katerinis–Saito 1985: every $k$-tough graph on $n \ge k+1$ vertices with $kn$ even has a $k$-factor).
- We do **not** claim a counterexample with $a \ge 1, b \ge 1$ for $k \ge 3$ (our $a \ge 1, b \ge 1$ counterexamples are at $k = 2$, while our infinite literal family and non-vacuous $(0, 0, 2)$ examples cover all $k \ge 2$).

## Gate 1 Novelty Receipt (`2026-12-20`)
- **Dedup:** `ls targets/ | grep -iE 'bauer|0912\.2916|k-factor|tough'` → `0` hits; `grep` in `RESULTS.md` → `0` hits on `0912.2916` / Bauer $k$-factor.
- **Local tools:** `tools/novelty_grep.py` → `0` lines across `0/189` files; `tools/isitsolved_watch.py query "0912.2916"` → `{}`; `"k-factor graphical"` → `4` unrelated hits (Beal's conjecture, major index).
- **arXiv version check:** `tools/arxiv_fetch.py abs 0912.2916 --no-cache` and `eprint 0912.2916v2 --no-cache` confirm `v2` (2011-03-08, 25 days prior to Springer Online First 2011-04-02) is the latest version; `0912.2916.src` is byte-identical to `0912.2916v2.src`.
- **Citation APIs:**
  - `OpenAlex`: `HTTP 429` (daily IP rate limit active).
  - `Semantic Scholar`: `ARXIV:0912.2916` → `HTTP 429`; `DOI:10.1007/s00373-011-1044-z` → `HTTP 200`, `1` citation (`10.1016/j.disc.2011.04.034`, binding number).
  - `Crossref`: `10.1007/s00373-011-1044-z` → `is-referenced-by-count = 8` (*Graphs and Combinatorics*, online 2011-04-02, vol. 28(2):149–166, 2012).
  - `OpenCitations`: `HTTP 200`, `8` citations (exact match `8/8` with Crossref):
    1. `10.1016/j.disc.2011.04.034` (Bauer–Yatauro–Kahl–Schmeichel 2011, binding number).
    2. `10.14317/jami.2013.669` (Zhou–Sun–Xu 2013, neighborhoods of independent sets & $(a,b,k)$-critical graphs).
    3. `10.1007/s00373-014-1465-6` (Bauer et al. 2014/2015, *Survey of Best Monotone Degree Conditions*, fetched `arXiv:1405.5760.src`: checked lines matching `factor`/`tough`/`conj`, cites `0912.2916` with zero erratum or disproof of this conjecture; gives `\ref{thm:331}` matching `\ref{tough}` and `\ref{thm:342}` for $2$-factors).
    4. `10.1016/j.dam.2013.12.014` (Bauer–Nevo–Schmeichel–Woodall–Yatauro 2015, binding number and cycle structure).
    5. `10.1007/s00373-017-1840-1` (Bauer–Nevo–Schmeichel 2017, Hamiltonicity of graphs with a $2$-factor).
    6. `10.1007/s00373-017-1854-8` (Chaffee–Noble 2017, dimension-6 graph).
    7. `10.3390/math12223518` (Erdős–Kharel–Mezei–Toroczkai 2024, degree-preserving growth matching).
    8. `10.1007/978-3-031-83864-4_7` (Bazaar–Yatauro 2025, gathering number and vertex degrees).
- **Code/Data/Preprint archives:**
  - `GitHub`: `search/issues` `"0912.2916"` → `0`; `phrases` → `2` (unrelated: `CovarianceSelection.jl`, `beybladex-elo-system`); `search/repositories` → `0`, `0`.
  - `Figshare` (POST JSON): `"0912.2916"` → `10` unrelated numeric/fuzzy matches (top 3: giraffes, fungal virulence, coins); `"forcibly k-factor graphical"` → `0`.
  - `HexagonMath`: `"0912.2916"` → `0`; `"k-factor graphical"` → `0`.
  - `Zenodo` (quoted): `"0912.2916"` → `0`; `"forcibly k-factor"` → `0`.
- **Web searches:** `search_web` on title, DOI, `"forcibly k-tough"` + `"forcibly k-factor"`, `"erratum"`/`"corrigendum"` for pp. 149–166, and the 2014 survey — `0` hits reporting a disproof or erratum.
- **Disclosed residual:** Paywalled journal camera-ready PDF `10.1007/s00373-011-1044-z` was not directly downloaded (though `arXiv:0912.2916v2` was posted 25 days before online publication); `OA` returned `429`; `2025` Springer chapter `10.1007/978-3-031-83864-4_7` abstract was unavailable.
