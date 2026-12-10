---
source: "V. Arvind, Pushkar S. Joglekar, and S. Raja, 'Noncommutative Valiant's Classes: Structure and Complete Problems' (arXiv:1508.00395v1 / ECCC TR15-124, 3 Aug 2015; Rev. 1, 29 Apr 2016; ACM ToCT 9(1):3:1–3:29, 2016, doi:10.1145/2956230), Section 8 (More on VNP_nc-Completeness), lines 1588–1591"
status: reported
owner: attack-290
updated: 2026-12-10T08:06:00Z
identifiers:
  - "arXiv:1508.00395"
  - "arXiv:1508.00395v1"
  - "ECCC TR15-124"
  - "doi:10.1145/2956230"
  - "VNP_nc"
  - "ID_d"
  - "abp-reduction"
---

# Is the Noncommutative Square-Word Polynomial $ID_d$ $\mathrm{VNP}_{nc}$-Complete Under $\le_{abp}$ Reductions?

## Verbatim Problem Statement

From `tools/.arxiv_cache/eprint/1508.00395/main.tex`:

**Definition of $ID = (ID_d)_{d \ge 0}$ (Section 2.1, lines 360–366; Section 6, lines 1169–1170):**
$$ID_d(x_0, x_1) = \sum_{w \in \{x_0, x_1\}^d} ww \in \mathbb{F}\langle x_0, x_1 \rangle.$$

**Definition of $\le_{abp}$ reducibility (Section 3, lines 447–452):**
> Formally, let $f_n \in \F\angle{X_n}$ and $g_n \in \F\angle{Y_n}$ as before. We say $f\leq_{abp}g$ if there are polynomials $p(n),q(n)$ and the substitution map $\phi:Y_{p(n)}\rightarrow M_{q(n)}(X_n\cup \F)$ where $M_{q(n)}(X_n\cup \F)$ stands for $q(n)\times q(n)$ matrices with entries from $X_n \cup \F$, with the property that $f(X_n)$ is the $(1,q(n))$-th entry of $g(\phi(Y_{p(n)}))$.

**Open Question (Section 8, lines 1588–1591):**
> In Theorem~\ref{thm:notcomplete} we saw that $ID$ is not $\vnpnc$-complete w.r.t.\ $\le_{iproj}$ reductions. However, we do not know if $ID$ is $\vnpnc$-complete w.r.t.\ $\le_{abp}$ reductions.

(Note: Theorem `thm:more_id*` immediately afterward proves $\mathrm{PER} \le_{abp} ID^*$ where $ID^*_n = \sum_{w \in W_n} w^{n^2}$ repeats $w$ exactly $n^2$ times instead of twice, making $ID^*$ $\mathrm{VNP}_{nc}$-complete under $\le_{abp}$ reductions.)

## Origin Year & P vs NP Relevance

- **Origin year:** **2015** (`arXiv:1508.00395v1`, ECCC `TR15-124`, Aug 2015; Rev. 1, Apr 2016; *ACM ToCT* 9(1):3:1–3:29, 2016, `doi:10.1145/2956230`).
- **Connection to P vs NP:** The noncommutative $\mathrm{VP}_{nc}$ vs $\mathrm{VNP}_{nc}$ program (Nisan 1991; Hrubeš–Wigderson–Yehudayoff 2010) is a prime stepping stone toward Valiant's algebraic $\mathbf{P}$ vs $\mathbf{NP}$ ($\mathrm{VP}$ vs $\mathrm{VNP}$). $ID_d = \sum_{w \in \{0,1\}^d} ww$ is the canonical noncommutative $\mathrm{VNP}_{nc}$ candidate whose circuit lower bound follows from the $SOS_k$ conjecture; determining whether $ID$ is already $\mathrm{VNP}_{nc}$-complete under polynomial-size matrix substitutions ($\le_{abp}$), or unconditionally NOT complete even under $\le_{abp}$, directly separates structural completeness of $2$-copy vs $n^2$-copy equality polynomials and illuminates noncommutative Ladner theorems.

## Novelty Receipts

- **Gate 1 (`2026-12-09T20:51Z`):** Zero overlap in `targets/`, `novelty_grep.py`, `isitsolved_watch.py`, and web search.
- **Gate 2 (`2026-12-09T20:55:34Z`, `watch-k`):** `PASS — NOVEL / OPEN` (`notes/novelty-gate2.md`).
- **Deep Gate 2.5 & Gate 3 (`2026-12-10T07:22:58Z`, `watch-l`):** `PASS — 100% NOVEL` across `doi:10.1145/2956230` (*ACM ToCT* 2016) citers (`CCC.2021.7`, `I&C 2018`), `CCC.2018.12`, `TR26-300`/`2611.02039v1`, `2612.06725v1`, `2604.20575v4`, all 5 GitHub HEADs, `openai/math`, `hexagonmath`, `isitsolved`, `lefttosolve`, `ECCC 2026`, `arXiv` API, `viXra`/`ai.viXra`, and web (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`).

## Settlement Summary (Candidate — Unconditional Negative Settlement)

- **Answer:** **NO.** Over every field $\mathbb{F}$, $ID$ is **unconditionally not $\mathrm{VNP}_{nc}$-complete** (and **not even $\mathrm{VP}_{nc}$-hard**) under $\le_{abp}$ reductions.
- **Proof ([`PROOF.md`](PROOF.md)):** Using the double-tent partition $R = [1, m] \cup [2m+1, 3m]$, $C = [m+1, 2m] \cup [3m+1, 4m]$ of $[4m]$:
  1. **Lemma 1 (Double-Tent Fréchet Imbalance):** Every monotone lattice walk $(a_t, c_t)_{t=0}^d$ from $(0,0)$ to $(r, 4m-r)$ with steps in $\{0, \dots, \Delta\}^2$ satisfies $\max_t |\Delta_r(a_t, c_t)| \ge M := \lceil m/2 \rceil - \lfloor \Delta/2 \rfloor$.
  2. **Lemma 2 (First-Hitting Kronecker Decomposition):** Splitting each degree-profile pair $(\mathbf{e}, \mathbf{f})$ at its unique first hitting time $t^* \in \{1, \dots, d-1\}$ decomposes the $(R, C)$-coefficient matrix $H_{R, C}(F_{[4m]})$ of any entry $(ID_d(M_0, M_1))_{i_0, j_0}$ (with entries of degree $\le \Delta$) into at most $\binom{4m+3}{3}\max(d-1, 0)q^3$ Kronecker-product matrices of rank at most $2^{2m - M}$ over $\mathbb{F}$.
  3. **Theorem 1 & Corollaries 1–4:** Since $H_{R, C}(\mathrm{PAL}_m^2)$ is a $2^{2m} \times 2^{2m}$ permutation matrix (and $H_{R, C}(ID_m^2) = I_{2^{2m}}$) of full rank $2^{2m}$ over every field $\mathbb{F}$, any representation requires $\binom{4m+3}{3}(d-1)q^3 \ge 2^{\lceil m/2 \rceil - \lfloor \Delta/2 \rfloor}$ (and $q^5$ for arbitrary $\mathbb{F}$-linear combinations of entries). Hence $\mathrm{PAL}^2, ID^2, D_2, \mathrm{PER} \not\le_{abp} ID$ unconditionally (even for entry degrees $\Delta(m) \le m/2$), $ID$ is neither $\mathrm{VP}_{nc}$-hard nor $\mathrm{VNP}_{nc}$-complete under $\le_{abp}$, and assuming the $SOS_k$ conjecture $ID$ is $\mathrm{VNP}_{nc}$-intermediate under $\le_{abp}$.
- **Verification ([`verify.py`](verify.py)):** Pure-stdlib exact arithmetic (`0` `float`/`complex`/`ast.Div`/neg-`ast.Pow`); all 6 suites pass under `.venv/bin/python -B -W error -u`. Awaiting independent checker and blind Pro audit.
