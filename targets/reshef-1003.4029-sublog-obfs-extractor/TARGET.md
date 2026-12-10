---
source: "Yakir Reshef and Salil Vadhan, 'On Extractors and Exposure-Resilient Functions for Sublogarithmic Entropy' (arXiv:1003.4029v3, cs.CC, 21 Mar 2010; published in Random Structures & Algorithms, DOI:10.1002/rsa.20424), Section 5 (Future work), lines 385–401"
status: reported
owner: attack-293
updated: 2026-12-10T07:57:00Z
identifiers:
  - "arXiv:1003.4029"
  - "arXiv:1003.4029v3"
  - "doi:10.1002/rsa.20424"
  - "sublogarithmic-OBFS"
  - "exposure-resilient-function"
---

# Extractors and Exposure-Resilient Functions for Sublogarithmic Entropy

## Verbatim Problem Statements

From `tools/.arxiv_cache/eprint/1003.4029/OnExtractorsAndErfs.tex` (Section 5, Future work, lines 385–401):

> **Open Question 1 (lines 387–389):**
> Does there exist, for all $n \in \N$ and some growing function $0 < k(n) < \log{n}$, a deterministic $\ep$-extractor for $(n, k(n)$-OBFSs with output length $m = \Omega(k(n))$ and $\ep$ constant?

> **Open Question 2 (lines 393–395):**
> Does there exist, for all $n \in \N$ and some growing function $0 < k(n) < \log{\log{n}}$, an adaptive $(k(n),\ep)$-ERF with output length $m = \Omega(k(n))$ and $\ep$ constant?

> **Open Question 3 (lines 399–401):**
> Does there exist, for all $n \in \N$ and some growing function $0 < k(n) < \log{n}$, an explicit static $(k(n), \ep)$-ERF with output length $m = \Omega(k(n))$ and $\ep$ constant?

(Note: typo `(n, k(n)-OBFSs` is verbatim from line 388. Exact definitions from lines 143–177: an *$(n, k)$-OBFS* $L^{a,n}$ fixes $n-k$ coordinates in $L \in \binom{[n]}{n-k}$ to $a \in \{0,1\}^{n-k}$ and leaves the remaining $k$ bits uniformly random; a *$(k,\varepsilon)$-RF* $f : \{0,1\}^n \to \{0,1\}^m$ satisfies $\Delta(f(X), U_m) \le \varepsilon$ for every $(n,k)$-OBFS $X$; a *static $(k,\varepsilon)$-ERF* satisfies $(U_n|_L, f(U_n)) \approx_\varepsilon (U_n|_L, U_m)$ for all $L \in \binom{[n]}{n-k}$; an *adaptive $(k,\varepsilon)$-ERF* satisfies $(A(U_n), f(U_n)) \approx_\varepsilon (A(U_n), U_m)$ for every adaptive adversary/decision tree $A$ reading at most $n-k$ bits.)

## Origin Year & P vs NP Relevance

- **Origin year:** **2010** (`arXiv:1003.4029v3`, 21 Mar 2010).
- **Connection to P vs NP:** Deterministic bit-fixing extractors (resilient functions) and exposure-resilient functions underpin derandomization (`BPP` vs `P`), leakage-resilient cryptography, and space-bounded streaming lower bounds. For $k < \log n$, Reshef–Vadhan prove that (a) *random* functions fail to be OBFS extractors while achieving static ERFs at $k = O(1)$ and adaptive ERFs at $k = \log\log n + O(1)$, and (b) *forgetless* space-bounded streaming algorithms cannot extract $\omega(\log k)$ bits. Question 1 also explicitly notes a clean intermediate target (lines 390): *"remove the forgetlessness condition from the space lower bound proven in that theorem."*

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-09T20:56Z`
- **Deduplication (`targets/`):** Zero overlap with all 13 `vadhan-2012-open*` targets (none cover sublogarithmic OBFS extractors or ERFs).
- **Local snapshots (`tools/novelty_grep.py`):** `"1003.4029"` -> `0` lines across `0/172` files; `"OBFS"` -> `0` lines across `0/172` files.
- **isitsolved (`tools/isitsolved_watch.py query`):** `"1003.4029"` -> `counts={}` (`0` hits); `"OBFS"` / `"ERF"` -> unrelated acronym collisions only (iO / unrelated reports).
- **Literature search (2010–2026):** Checked `web` for `"Reshef" "Vadhan" "On Extractors and Exposure-Resilient Functions"`, `"exposure-resilient function" "sublogarithmic"`, and `"deterministic extractor" "bit-fixing source" "k < log n"`. All explicit bit-fixing extractor breakthroughs (Gabizon–Raz–Shaltiel, Chattopadhyay–Zuckerman, Li 2023/2024) require $k \ge \mathrm{polylog}(n)$ or $k = \Omega(\log n)$; no resolution of Open Questions 1, 2, or 3 was found.

## Tractability & Attack-Angle Note

**Question 1 is a pure extremal-combinatorics non-existence / existence problem — zero complexity assumptions!**
- Notice every function $f : \{0,1\}^n \to \{0,1\}^m$ is a $(k, \varepsilon)$-RF iff every $k$-dimensional subcube $C$ of $\{0,1\}^n$ has $f(C)$ $\varepsilon$-close to $U_m$. For $k = \log n - \omega(1)$ (or even $k = c \log n$ with $c < 1$ and $m = \Omega(k)$!), can a Ramsey/combinatorial argument (e.g., applying **Hales–Jewett** or **subcube colorings** / **iterated pigeonhole** on $f$'s outputs) find a monochromatic or omitted-color $k$-dimensional subcube? Wait: for $m = \Omega(k)$, $M = 2^m$ colors; in fact, a deterministic $\varepsilon$-extractor for $(n, k)$-OBFSs cannot omit more than $\varepsilon \cdot 2^m$ colors on ANY $k$-subcube! Even testing **whether $f : \{0,1\}^n \to \{0,1\}^2$** can hit all 4 values on every $k$-subcube forces $k \ge \Omega(\log\log n)$ or $\Omega(\log n)$? (Wait: check **3-wise / $k$-independent families** or **balanced hypergraph colorings / MDS codes** for $m = 2$, vs $m = \Omega(k)$ via **symmetric/Ramsey/streaming** arguments!)
- Also note the explicit sub-problem on line 390: removing the *forgetlessness* condition from the space lower bound for streaming OBFS extractors (finite-state branching-program pigeonhole!).

## Settlement Summary (`attack-293`, `2026-12-10T07:38Z`)

- **Open Question 3 (lines 399–401) — UNCONDITIONALLY SETTLED (AFFIRMATIVE):** Complete self-contained proof in `PROOF.md`, exact pure-stdlib verifier in `verify.py` (all 6 suites `PASS` under `.venv/bin/python -B -W error -u`, zero `float`/`complex`/`ast.Div`/negative `ast.Pow`), and Deep Gate 2.5 + Gate 3 novelty clearance (`PASS — 100% NOVEL`, `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`).
  - **Main construction (Theorem 1):** Bilinear Reed–Solomon syndrome field multiplication $f_{n,k,m}(u,v) = \pi_m(H_1(u) \cdot H_2(v))$ over explicit Serret cyclotomic trinomial fields $\mathbb{F}_{2^r} = \mathbb{F}_2[X]/(X^r + X^{r/2} + 1)$ and $\mathbb{F}_{2^D} = \mathbb{F}_2[X]/(X^D + X^{D/2} + 1)$ ($r = 2 \cdot 3^a$, $k' = 3^{\lceil \log_3 k \rceil}$, $D = k' r$). Runs deterministically in $O(nk\log n + k^2\log^2 n)$ bit operations, satisfies the exact Fourier second-moment identity $\mathbb{E}_{a \sim U_{n-k}}[(\mathbb{E}_{x_I}[(-1)^{\langle \alpha, f(L^{a,n})\rangle}])^2] = 2^{-k}$ for all $\alpha \ne 0$ and all $L \in \binom{[n]}{n-k}$, and yields a static $(k, \varepsilon)$-ERF with optimal output length $m = k - 2\log_2(1/\varepsilon) - 2$ whenever $\lfloor \lfloor n/2 \rfloor / r \rfloor \ge k' + k - 1$ (covering all $1 \le k \le n/(24\log_2 n)$).
  - **Corollary 1:** Combining with parity ($m = 1, \varepsilon = 0$) for small $n$ gives an explicit $O(n\log^2 n)$-time static $(k(n), \varepsilon)$-ERF for all $n \ge 3$, every constant $\varepsilon \in (0, 1/2)$, and any growing $0 < k(n) < \log_2 n$ (e.g., $k(n) = \max(1, \lfloor \frac{1}{2}\log_2 n \rfloor)$) with $m(n) = k(n) - O_\varepsilon(1) = \Omega(k(n))$.
- **Scope note on other problems in §5:** Open Question 1 (lines 387–389) was previously settled in quasi-polynomial time $n^{O((\log\log n)^2)}$ by Cohen–Shinkar (`ECCC TR14-160` / *ICALP* 2015) and is NOT claimed here; Open Question 2 (adaptive ERFs for $k < \log\log n$) and line 390 (removing forgetlessness from Theorem 3.6, `thm:result`) remain open and are NOT claimed here.

