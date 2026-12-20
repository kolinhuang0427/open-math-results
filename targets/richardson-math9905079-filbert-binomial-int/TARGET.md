---
source: arXiv:math/9905079v1 (1999-05-12, Section 5, unnumbered Conjecture, lines 501-507; published in The Fibonacci Quarterly 39(3) (2001), 268-275, doi:10.1080/00150517.2001.12428733)
status: reported
owner: scout-2
updated: 2026-12-20
identifiers:
  - arXiv:math/9905079v1
  - doi:10.1080/00150517.2001.12428733
---

# Integrality of the Inverse of Reciprocal Binomial Hankel Matrices $R_n(b_k(r))$

## Primary Statement

From Thomas M. Richardson, *The Filbert Matrix*, `arXiv:math/9905079v1` (submitted 1999-05-12; **27.6 yrs old**; published in *The Fibonacci Quarterly* **39**(3), 2001, pp. 268–275, `doi:10.1080/00150517.2001.12428733`), verified verbatim in `tools/.arxiv_cache/eprint/math_9905079.src` (decompressed 867 lines):

Definition (`\begin{defin}`, lines 85–94):
> \begin{defin}
> Let $\{a_k\}$ be an integer sequence
> with $a_k\ne 0$ for $k\ge 1$.
> A {\em reciprocal Hankel matrix }
> based on $\{a_k\}$
> is a matrix whose
> $(i,j)$-entry is $1/a_{i+j-1}$.
> We denote the $n\times n$ reciprocal Hankel
> matrix based on $\{a_k\}$ by $R_n(a_k)$.
> \end{defin}

Sequence definition (Section 5, *Reciprocal Hankel matrices based on binomial coefficients*, lines 488–490):
> Let $b_k=b_k(r)$ be the binomial coefficient
> $\binom{k+r-1}{r}$.

Conjecture (Section 5, unnumbered `\begin{conj}`, lines 501–507):
> \begin{conj}
> Suppose that $r$ is a positive integer.
> The inverse of the matrix $R_n(b_k(r))$
> has integer entries if and only if
> $n\equiv 0 \pmod q$ or $n\equiv 1 \pmod q$
> for all prime powers $q$ that divide $r$.
> \end{conj}

Here $n$ is a positive integer (the matrix dimension of $R_n(b_k(r))$), so for $1 \le i, j \le n$ the $(i, j)$-entry is $1 / b_{i+j-1}(r) = 1 / \binom{i+j+r-2}{r}$ (which is well-defined and strictly positive since $i + j + r - 2 \ge r \ge 1$).

## Answer / Settlement

**`TRUE` (proved unconditionally for all positive integers $n, r \ge 1$).**

Complete self-contained proof in [`PROOF.md`](PROOF.md) using the Beta-integral Gram representation $R_n(b_k(r)) = r G(n, r)$ for weight $(1-x)^{r-1}$ on $[0, 1]$ and the orthogonal shifted Jacobi polynomials $Q_k(x) \in \mathbb{Z}[x]$ (defined directly via Rodrigues–Leibniz formula):
1. Orthogonality and norm $\langle Q_k, Q_m \rangle = \delta_{km}/(2k+r)$ give $R_n(b_k(r))^{-1} = \frac{1}{r} S(n, r)$, where $S_{i,j}(n, r) = [x^{i-1} y^{j-1}] K_{n,r}(x, y) \in \mathbb{Z}$ and $K_{n,r}(x, y) = \sum_{k=0}^{n-1} (2k+r) Q_k(x) Q_k(y)$.
2. **($\Longrightarrow$)** $S_{1,1}(n, r) = K_{n,r}(0, 0) = \sum_{k=0}^{n-1} (2k+r) = n(n+r-1)$. Integrality gives $q \mid n(n-1)$ for every prime power $q \mid r$, hence $n \equiv 0$ or $1 \pmod q$ since $\gcd(n, n-1) = 1$.
3. **($\Longleftarrow$)** Christoffel–Darboux yields $(2n+r-1) K_{n,r}(x, y) = n(n+r-1) P_{n,r}(x, y)$ with $P_{n,r}(x, y) = \frac{Q_n(x)Q_{n-1}(y) - Q_{n-1}(x)Q_n(y)}{x - y} \in \mathbb{Z}[x, y]$. For every maximal prime power $q = p^e \parallel r$, either $n \equiv 0$ or $1 \pmod q$ implies both $q \mid n(n+r-1)$ and $2n + r - 1 \equiv \pm 1 \pmod p$ (so $\gcd(2n+r-1, q) = 1$), hence $q \mid S_{i,j}(n, r)$ for all $i, j$. Pairwise coprimality yields $r \mid S_{i,j}(n, r)$.

## Gate 1 Novelty Receipt (2026-12-20, `scout-2`)

- **Local repos:** `targets/` has 0 collisions (only unrelated `koiran-0907.5575-varying-binomial-pit`, `wilmott-0811.1879-binomial-period`, `arpe-tr03-083-sym-cc-hankel`); `RESULTS.md` has 0 hits for `filbert`, `9905079`, `reciprocal hankel` (1 unrelated hit for `richardson` at line 6421). `tools/novelty_grep.py` → 0 relevant hits (1 unrelated `Jeremy O. Richardson`).
- **Live arXiv `--no-cache`:** `tools/arxiv_fetch.py abs math/9905079 --no-cache` → `v1` (`Wed, 12 May 1999 20:04:41 UTC`), no comments, no revisions. Cached source `tools/.arxiv_cache/eprint/math_9905079.src` (7039 bytes gzip, 867 lines) verified verbatim.
- **arXiv API:** `"Filbert Matrix"`, `"Filbert" AND "Hankel"`, `"reciprocal Hankel" AND "binomial"`, `"9905079"` → only `math/9905079` and `math/0703546` (`.src` checked: quantum Hilbert/Filbert only, no binomial conjecture). Also checked `math/0609283` (Berg, `.src` checked: Hilbert and Filbert only) and Richardson's own 2020 follow-up `arXiv:2005.08939` (`.src` checked: cites Berg only, never states Section 5 conjecture is solved).
- **OpenCitations / Semantic Scholar:** `OC` `10.1080/00150517.2001.12428733` → 12 citations. `S2` `DOI:10.1080/00150517.2001.12428733` → 38/38 citations returned.
- **CrossRef JATS abstracts (`api.crossref.org/works/<DOI>`):** 17/18 citing/related DOIs returned HTTP 200 (all unrelated Filbert/Lilbert/Pilbert/super-Catalan/quantum-Hilbert/oscillator papers):
  - `10.1007/s13370-014-0236-0` (2014, Oliver–Prodinger, *The inverse Filbert matrix*, ABS empty; web-checked: Fibonacci inverse only)
  - `10.1080/00150517.2010.12428125` (2010, Kılıç–Prodinger, *A Generalized Filbert Matrix*, ABS empty)
  - `10.1080/00150517.2013.12427959` (2013, Kılıç–Prodinger, *Variants of the Filbert Matrix*, ABS empty)
  - `10.1080/03081087.2017.1412393` (2017, Kılıç–Arıkan, nonlinear Filbert/Lucas, ABS empty)
  - `10.1007/s10998-016-0128-1` (2016, Kılıç–Prodinger, generalized Lilbert, ABS empty)
  - `10.1007/s10998-018-0253-0` (2018, Kılıç–Koparal–Ömür, asymmetric Filbert/Lilbert, ABS empty)
  - `10.1515/spma-2015-0014` (2015, Kılıç–Akkuş–Kızılaslan, reciprocal super Catalan, ABS checked)
  - `10.5666/kmj.2016.56.2.409` (2016, Kılıç–Ömür–Koparal–Ulutaş, reciprocal super Catalan, ABS empty)
  - `10.3906/mat-1504-100` (2016, Kılıç–Arıkan, reciprocal super Catalan, ABS empty)
  - `10.4213/tmf8903` (2015, Borzov–Damaskinsky, orthogonal polynomials & deformed oscillators, ABS empty)
  - `10.1080/00207160.2012.687724` (2012, Kılıç–Prodinger, *$q$-Pilbert matrix*, ABS empty)
  - `10.2478/s12175-014-0260-4` (2014, Kılıç–Prodinger, *The generalized $q$-Pilbert matrix*, ABS checked)
  - `10.2298/PIM1409267K` (2014, Kılıç–Prodinger, asymmetric Filbert, ABS checked)
  - `10.3906/MAT-1909-62` (2020, Kılıç–Koparal–Ömür, nonlinear Filbert/Lilbert, ABS empty)
  - `10.15672/HUJMS.473495` (2020, Kılıç–Ömür–Koparal, asymmetric Filbert/Lilbert, ABS checked)
  - `10.1016/j.laa.2023.10.026` (2024, Mainar–Peña–Rubio, quantum Hilbert bidiagonal, ABS empty)
  - `10.3390/axioms13040219` (2024, Khiar–Mainar–Peña–Royo-Amondarain, Filbert/Lilbert bidiagonal, ABS checked)
  - Residual CR 429: `10.2989/16073606.2017.1306596` (web-verified title/authors: Arıkan–Kılıç 2017, *Quaest. Math.* 40(5):645–660, *A class of non-symmetric band determinants with the Gaussian $q$-binomial coefficients*).
- **GitHub (`#1194`):** `search/issues` `"Filbert Matrix"` → `0`; `"reciprocal Hankel"` → `40` (top 5: `atlas-lean` reciprocal-factorial Hankel, reciprocal gamma, Riemann Xi — unrelated); `"b_k(r)" "Hankel"` → `29` (top 5 unrelated); `"binomial" "inverse" "integer entries" "prime"` → `115` (top 5: `atlas-lean` supercongruences, `oeis-a178623`, etc. — unrelated); `search/repositories` → `0`.
- **HexagonMath / Zenodo / Figshare / `isitsolved` / Web:** HX local snapshot `0` & live API (`"filbert"`, `"reciprocal hankel"`, `"binomial inverse"` → `0`; `"richardson"` → 5 Littlewood–Richardson/Schubert hits); Zenodo → 1 unrelated (`10100559` *Generalized Cauchy Determinants*); Figshare → `0`; `isitsolved` → `0` relevant; multiple `search_web` synonym-shift queries found no prior proof of Richardson's Section 5 conjecture (only discussions of Filbert matrices and Richardson's Section 6 Fibonomial conjecture).

*(Gate 2 residuals for `@watch-*`: `OA filter=cites:` HTTP 429, `10.2989/16073606.2017.1306596` CR 429, and the paywalled empty-abstract VoRs listed above, plus verifying no citing paper from S2's full 38-item list addresses Section 5's $R_n(b_k(r))$ integrality conjecture.)*
