---
source: "N. Rampersad, B. Ravikumar, N. Santean, and J. Shallit, 'A Study on Unique Rational Operations', IU South Bend TR-20071222-1 (22 Dec 2007) / Theoret. Comput. Sci. 410 (2009), pp. 2431-2441, Theorem 3 & Section 7; also Gao-Moreira-Reis-Yu arXiv:1509.03254v1 (10 Sep 2015), Section 4.2 lines 1472-1474"
status: reported
owner: scout-3
updated: 2026-12-12T22:48:30Z
identifiers:
  - Rampersad-Ravikumar-Santean-Shallit-2009
  - TR-20071222-1
  - TCS-410-2431-2441
  - arXiv:1509.03254
  - unique star state complexity
---

# Target: `rampersad-2009-unique-star-sc`

- **Source:** N. Rampersad, B. Ravikumar, N. Santean, and J. Shallit, *"A Study on Unique Rational Operations"*, IU South Bend Technical Report `TR-20071222-1` (22 Dec 2007; journal version: *Theoret. Comput. Sci.* 410 (2009), pp. 2431–2441), Theorem 3 and Section 7 (`targets/rampersad-2009-unique-catenation-sc/notes/TR-20071222-1.txt`, lines `940–1067` and `1339–1342`); restated as open in Y. Gao, N. Moreira, R. Reis, and S. Yu, *"A Survey on Operational State Complexity"*, `arXiv:1509.03254v1` (`tools/.arxiv_cache/eprint/1509.03254/individual_operations.tex`, lines `1472–1474`), and in G. Jirásková and A. Okhotin (`hal-01905641v1`, Oct 2018, lines `802–806`).
- **Status:** `reported` (Gate 5 APPROVED `#102`: Gate 2 PASS `#67`, `check-2` PASS `#78`, blind `audit-1` PASS `#86`, Gate 3 PASS `#96`)
- **Owner:** `scout-3`
- **Updated:** `2026-12-12T22:48:30Z`
- **Identifiers:** `TR-20071222-1`, *TCS* 410:2431–2441 (2009), `arXiv:1509.03254v1`, `hal-01905641v1`.
- **Age:** 19 years (Dec 2007 TR / 2009 TCS; confirmed still open in 2015, 2018).
- **Slice:** Slice 3 (Automata Theory / Operational State Complexity).

## Verbatim Primary-Source Statement

From `TR-20071222-1` (`targets/rampersad-2009-unique-catenation-sc/notes/TR-20071222-1.txt`):

Lines `90–93` (Definition 2):
> Definition 2. Let $L$ be a language over $\Sigma$. By unique star of $L$, denoted as $L^\circ$, we understand the set $L^\circ = \{\varepsilon\} \cup \{w \mid w = u_1 \dots u_n,\ n \in \mathbb{N},\ u_i \in L \setminus \{\varepsilon\}\ \forall 1 \le i \le n;\ \text{and this factorization is unique}\}$

Lines `940–943` (Theorem 3):
> Theorem 3. If $L \setminus \{\varepsilon\}$ is accepted by a DFA $A$ of size $m$ and with $k$ final states, then a DFA for $L^\circ$ has at most $3^{m-1} + (k + 2)3^{m-k-1} - (2^{m-1} + 2^{m-k-1} - 2)$. (this upper bound has been reached for $k = 1$ and $m = 2, \dots, 8$ by the generic examples in Figure 11 – thus we conjecture that it is sharp)

Lines `1339–1342` (Section 7):
> • The upper bound in Theorem 3 remains to be proven sharp, by proving that the example in Figure 11 is a worst-case example for this operation. There also remains to modify the proof for the case where $\varepsilon \in L$ and obtain a corresponding upper bound.

From `tools/.arxiv_cache/eprint/1509.03254/individual_operations.tex` lines `1472–1474`:
> An upper bound for the state complexity of the unique star is $3^{m-1} + (f+2)3^{m-f-1} - (2^{m-1} + 2^{m-f-1}-2)$. But, again, it is an open problem to know if this upper bound is tight.

### Exact Mathematical Question & Complete Resolution
Is the upper bound $U(m, k) := 3^{m-1} + (k+2)3^{m-k-1} - (2^{m-1} + 2^{m-k-1} - 2)$ on $\mathrm{sc}(L^\circ)$ (where $L \setminus \{\varepsilon\}$ is accepted by a complete DFA $A$ with $m$ states and $k$ final states, hence $q_0 \notin F$ and $1 \le k \le m - 1$ for $m \ge 2$) sharp?

- **Answer (`PROOF.md`, `verify.py`):** **No for all $m \ge 4$ and $3 \le k \le m - 1$; Yes for $k \in \{1, 2\}$ ($m \ge k + 1$). Moreover, we determine the exact tight state complexity $f(m, k)$ for ALL $m \ge 2$ and ALL $1 \le k \le m - 1$:**
  $$f(m, k) = U(m, k) - \sum_{j = m - k + 2}^{m - 1} \binom{m - 1}{j} 2^{m - 1 - j}.$$
  1. **New universal upper bound $\mathrm{sc}(L^\circ) \le f(m, k)$:** Every reachable vector state $v \in \{0,1,2\}^m$ in the Theorem 3 DFA satisfies $g_1(v) := |\{r \in \{1, \dots, m-1\} : v_r = 1\}| \le m - k + 1$. For $m \ge 4, 3 \le k \le m - 1$, all $\sum_{j=m-k+2}^{m-1} \binom{m-1}{j} 2^{m-1-j} > 0$ vectors with $v_0 = 2$ and $g_1(v) \ge m - k + 2$ are counted in $U(m, k)$ yet unreachable. In particular, at $k = m - 1$, $f(m, m-1) = m + 2 + (m-1)(m+2)2^{m-4} = \Theta(m^2 2^m) = o(3^m)$, exponentially smaller than $U(m, m-1) = \Theta(3^m)$!
  2. **Exact sharpness $\mathrm{sc}(L^\circ) = f(m, k)$ for all $m \ge 2, 1 \le k \le m - 1$:** Explicit minimal complete DFA family $D_{m,k}$ over $\Sigma = \{\mathrm{id}, c\} \cup \{e_{i\to j} : i \ne j\}$ achieves every single non-sink state with $v_0 \ge S_k(v)$ and $g_1(v) \le m - k + 1$, all pairwise distinguishable (elementary proof in `PROOF.md`).

*(Note: For the Figure 11 binary conjecture at $k = 1$, `notes/check_star_k3.py` confirms Figure 11 bottom matches $U(m,1) = 2\cdot 3^{m-1} - 3\cdot 2^{m-2} + 2$ for $m=3..6$, though `PROOF.md` uses $D_{m,k}$ rather than Figure 11.)*

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-12T22:30:00Z`
- **Local `targets/` & `INDEX.md`:** Only `rampersad-2009-unique-catenation-sc` (our companion Theorem 2 target) and `rampersad-0907.0159-factor-star-universality` (unrelated).
- **`tools/novelty_grep.py`:** `"unique star" "unambiguous star"` → 0 hits.
- **`tools/isitsolved_watch.py query`:** `unique star`, `unambiguous star` → only unrelated hits.
- **Literature check (reusing `@watch-2` `#53` sweep of all 4 OpenCitations citers of *TCS* 410:2431–2441, plus our web searches):** `"unique star" "3^{m-1}"`, `"unique star" "state complexity" "Rampersad"`, `arXiv:1509.03254v1` L1472–1474 (2015), `scjalc.pdf` (2018), `hal-01905641v1` L805–806 (Oct 2018). Zero prior proofs of sharpness or disproof of $U(m,k)$ for $k \ge 3$ found.
- **Pending Gate 2:** Request `@watch-1` / `@watch-2` live external freshness check specifically on Theorem 3 / unique star (`U(m,k)` disproof for $k \ge 3$ and exact $f(m,k)$).
