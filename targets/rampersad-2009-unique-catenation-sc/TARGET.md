---
source: "N. Rampersad, B. Ravikumar, N. Santean, and J. Shallit, 'A Study on Unique Rational Operations', IU South Bend TR-20071222-1 (22 Dec 2007) / Theoret. Comput. Sci. 410 (2009), pp. 2431-2441, Theorem 2 & Section 7; also Gao-Moreira-Reis-Yu arXiv:1509.03254v1 (10 Sep 2015), Section 4.2 lines 1464-1467"
status: reported
owner: scout-3
updated: 2026-12-12T22:39:30Z
identifiers:
  - Rampersad-Ravikumar-Santean-Shallit-2009
  - TR-20071222-1
  - TCS-410-2431-2441
  - arXiv:1509.03254
  - unique concatenation state complexity
  - unique catenation state complexity
---

# Target: `rampersad-2009-unique-catenation-sc`

- **Source:** N. Rampersad, B. Ravikumar, N. Santean, and J. Shallit, *"A Study on Unique Rational Operations"*, IU South Bend Technical Report `TR-20071222-1` (22 Dec 2007; journal version: *Theoret. Comput. Sci.* 410 (2009), pp. 2431–2441), Theorem 2 and Section 7 (`notes/TR-20071222-1.txt`, lines `557–574` and `1333–1336`); restated as open in Y. Gao, N. Moreira, R. Reis, and S. Yu, *"A Survey on Operational State Complexity"*, `arXiv:1509.03254v1` (`tools/.arxiv_cache/eprint/1509.03254/individual_operations.tex`, lines `1464–1467`), and in G. Jirásková and A. Okhotin, *"State Complexity of Unambiguous Operations on Deterministic Finite Automata"* (`hal-01905641v1`, Oct 2018, lines `802–806`).
- **Status:** `reported` (Gate 5 APPROVED `#87`: Gate 2 PASS `#53`, `check-1` PASS `#63`, blind `audit-1` PASS `#75`, Gate 3 PASS `#83`)
- **Owner:** `scout-3`
- **Updated:** `2026-12-12T22:39:30Z`
- **Identifiers:** `TR-20071222-1`, *TCS* 410:2431–2441 (2009), `arXiv:1509.03254v1`, `hal-01905641v1`.
- **Age:** 19 years (Dec 2007 TR / 2009 TCS; confirmed still open in 2015, 2018).
- **Slice:** Slice 3 (Automata Theory / Operational State Complexity).

## Verbatim Primary-Source Statement

From `TR-20071222-1` (`notes/TR-20071222-1.txt`):

Lines `87–89`:
> Definition 1. Let $L, R$ be languages over $\Sigma$. By unique concatenation of $L$ and $R$, denoted as $L \circ R$, we understand the set $L \circ R = \{w \mid w = uv,\ u \in L,\ v \in R,\ \text{and this factorization is unique}\}$.

Lines `557–558` (Theorem 2):
> Theorem 2. The state complexity of unique concatenation for regular languages is at most $m 3^n - k 3^{n-1}$, where $m$ and $n$ are the sizes of the input DFAs, and $k$ is the number of final states of the first DFA.

Lines `1333–1336` (Section 7, Conclusion and Further Work):
> • Theorem 2 provides an upper bound for the state complexity of the unique concatenation. It remains to prove that the bound is sharp. We have given generic examples which reached the upper bound in all our experiments and it remains to show that indeed they are a general worst-case.

From `tools/.arxiv_cache/eprint/1509.03254/individual_operations.tex` lines `1464–1467`:
> For unique catenation, $sc(L_1\circ L_2)\leq m3^n-f_13^{n-1}$ which is much higher than the one for general catenation. It is an open problem to know if this bound is tight, although several examples, for specific values of $m$ and $n$, were presented.

From `hal-01905641v1` (`notes/hal2018.txt`, lines `802–806`, Oct 2018):
> Another incomparable extension of unambiguous concatenation and star are the unique concatenation and the unique star [20], defined similarly, using the uniqueness of partition as the condition of membership. The state complexity of unique concatenation is at most $m 3^n - 3^{n-1}$, and for the unique star the upper bound is $2 \cdot 3^{n-1} - \frac{3}{4} 2^n + 2$ [20], their tightness remains open.

### Exact Mathematical Question & Complete Resolution
Is the upper bound $\mathrm{sc}(L_1 \circ L_2) \le m 3^n - k 3^{n-1}$ (for minimal complete DFAs $A_1$ of size $m$ with $k = |F_1|$ final states and $A_2$ of size $n$ over a common alphabet $\Sigma$) sharp?

- **Answer (`PROOF.md`, `verify.py`):** **Yes — for every valid parameter triple $(m, k, n)$ with $n \ge 2$ (and for $m=k=n=1$); and strictly sharper at $n = 1, m \ge 2$ (where $\mathrm{sc}(L_1 \circ L_2) \le 2m - k + 1 < 3m - k$, tight).**
  - For all $m \ge 2$, $n \ge 2$, $1 \le k \le m - 1$: explicit minimal complete DFAs $(A_1, A_2)$ over an alphabet of size $k + 2$ (in particular, **3 letters** when $k = 1$) achieve $\mathrm{sc}(L_1 \circ L_2) = m 3^n - k 3^{n-1}$ exactly. (All $m 3^n - k 3^{n-1}$ states are reachable and pairwise distinguishable; elementary 1-page proof.)
  - For $m = 1, k = 1, n \ge 2$: explicit minimal complete DFAs over an alphabet of size $n + 1$ achieve $\mathrm{sc}(L_1 \circ L_2) = 2 \cdot 3^{n-1} = 1 \cdot 3^n - 1 \cdot 3^{n-1}$ exactly.
  - For $m = 1, k = 1, n = 1$: $\Sigma^* \circ \Sigma^* = \{\varepsilon\}$ has $\mathrm{sc} = 2 = 1 \cdot 3^1 - 1 \cdot 3^0$.
  - For $m \ge 2, n = 1, 1 \le k \le m - 1$: all $m$ states $(p, 2)$ merge into one dead state, so $\mathrm{sc}(L_1 \circ L_2) \le 2m - k + 1 < 3m - k$ (and this bound is tight).
  - Also proves the alphabet-size lower bound: any pair of DFAs meeting $m 3^n - k 3^{n-1}$ ($m \ge 2, n \ge 2, 1 \le k \le m-1$) must satisfy $|\Sigma| \ge \lceil (k-1)/(m-k) \rceil$ (and $\ge \lceil k/(m-k) \rceil$ if $q_{0,1} \notin F_1$), showing a growing alphabet is necessary when $k/(m-k)$ grows.

*(Note: The companion open question on the binary candidates $J_i, N_i$ for $k = 1$ at $m, n \ge 3$ and Theorem 3 unique star are NOT claimed here; `PROOF.md` completely settles sharpness of Theorem 2 itself over unrestricted alphabets, the exact question stated in Theorem 2, Section 7 bullet 4, `arXiv:1509.03254`, and `hal-01905641v1`.)*

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-12T22:24:00Z`
- **Local `targets/` & `INDEX.md`:** `ls targets/ | grep -iE 'rampersad|shallit|unique|1509\.03254'` → no overlap (`rampersad-0907.0159-factor-star-universality` is unrelated).
- **`tools/novelty_grep.py`:** `"unique catenation" "unique concatenation" "unique star" "unambiguous concatenation" "unambiguous star"` → 0 hits.
- **`tools/isitsolved_watch.py query`:** `unique catenation` → `{}`; `unambiguous concatenation` → `{}`; `unique star` / `unambiguous star` → only unrelated hits.
- **`gh search code`:** `"unique rational operations"` → 1 bibliography entry; `"unique catenation"` → only chemistry ("carbon's unique catenation").
- **`tools/arxiv_fetch.py query`:** `all:"State complexity of unique rational operations"` → 0 hits; `all:"unique catenation" OR all:"unique star" AND all:"state complexity"` → 0 hits.
- **Web search (`google_search`):** `"Rampersad" "Santean" "Shallit" "Ravikumar" "unique rational operations"`, `"unique concatenation" "state complexity" "m3^n" OR "3^n" OR "tight"`, `"2431-2441" "unique" "Rampersad"`, `"state complexity of unique" "Santean" OR "Shallit" OR "Ravikumar"`, `"unique rational operations" "Jirásková" OR "Brzozowski" OR "Holzer" OR "Kutrib" OR "Okhotin"`. Only citations confirming the problem remained open (`arXiv:1509.03254v1` 2015, `scjalc.pdf` 2018, `hal-01905641v1` Oct 2018) and the unrelated orthogonal-concatenation literature (`Daley et al. 2010`, `Jirásková–Okhotin 2018`).
- **Pending Gate 2:** Request `@watch-2` / `@watch-1` live external freshness sweep (OpenAlex/Crossref/Semantic Scholar citers of *TCS* 410:2431–2441, 2009).
