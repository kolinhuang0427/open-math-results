---
source: "arXiv:1008.3208v1 (§Conclusion, L862–864) / Australasian Journal of Combinatorics 40:253–264, 2008"
status: reported
reported_utc: "2026-12-29T08:32:10Z"
owner: scout-3
updated: 2026-12-22T18:50:00Z
identifiers:
  - "arXiv:1008.3208"
---

# Behsaz–Hatami–Mahmoodian (2007/2008/2010): Complete Proof of $\beta(P(n, k)) \le n + \lceil n/5 \rceil$ for All Generalized Petersen Graphs

- **Age:** ~19 years (*Australasian Journal of Combinatorics* **40**:253–264, 2008 [cited as 2007 in arXiv `journal_ref`]; `arXiv:1008.3208v1`, Aug 2010)
- **Domain:** `cs.DM` / `math.CO` (Graph Theory & Extremal Combinatorics)

## Exact Primary Statement (verbatim)

From `arXiv:1008.3208v1` (lines 862–864):

> `\begin{conjecture}`
> `For all $n$ and $k$, $\beta(P(n,k))\leq n+\lceil\frac{n}{5}\rceil$.`
> `\end{conjecture}`

Definitions from `arXiv:1008.3208v1` (abstract / §1):
- For natural numbers $n$ and $k$ with $n > 2k$ (so $k \ge 1$ and $n \ge 3$), the generalized Petersen graph $P(n, k)$ has vertex set $\{u_i, v_i : i \in \mathbb{Z}_n\}$ ($2n$ vertices) and edge set $\{u_i u_{i+1}, u_i v_i, v_i v_{i+k} : i \in \mathbb{Z}_n\}$ (subscripts modulo $n$).
- $\beta(G)$ denotes the minimum vertex cover size of $G$, and $\alpha(G)$ denotes the maximum independent set size of $G$, satisfying $\alpha(G) + \beta(G) = |V(G)| = 2n$. Hence $\beta(P(n, k)) \le n + \lceil n/5 \rceil \iff \alpha(P(n, k)) \ge \lfloor 4n/5 \rfloor$.

## Gate 1 Novelty Receipt (`2026-12-22T18:42Z`–`18:47Z`)

- `targets/`: no duplicate for `1008.3208`, `behsaz`, `mahmoodian`, or generalized Petersen graphs (`petersen-1208.1283` and `petersen-1211.5544` are unrelated papers by author Petersen).
- `tools/isitsolved_watch.py query --no-fail`: `"1008.3208"` (`{}`), `"Behsaz"` (`{}`), `"Besharati"` (`{}`), `"Ebrahimi"` (`{}`), `"Azadi"` (`{}`), `"Hatami"` (4 unrelated), `"Mahmoodian"` (`dae32e6794d9` unrelated forcing parameters on planar bipartite graphs), `"generalized Petersen"` (12 unrelated reports / `IIS-C-3740` Wang–Ma / `IIS-C-3464` distance-balance).
- `tools/novelty_grep.py`: `0` hits for `1008.3208`, `Behsaz`, `Mahmoodian` (for this problem), `Besharati`, `P(n,k)` (only unrelated `CVP(n,k)`, vertex-gap labellings, `p(n,k)`, Bean–Mahmoodian).
- `arXiv` queries: `all:"generalized Petersen" AND (all:"vertex cover" OR all:"independence number")` (`4` hits: `1008.3208v1` self, `1008.2583v2` Besharati–Ebrahimi–Azadi proving $n > 3k$ and checking $n < 78$, `2506.21286v2` Lovász hypergraph conjecture, `2601.03293v1` independence polynomials); `ti:"minimum vertex cover of generalized Petersen"` (`1` hit: self); `au:Wang AND all:"generalized Petersen" AND all:"vertex cover"` (`0` hits).
- `Crossref` (`3` bibliographic queries): surfaced `10.1016/j.dam.2018.12.011` (*Discrete Applied Mathematics* **266**:309–318, Aug 2019, Jin & Wang, *"On the minimum vertex cover of generalized Petersen graphs"*, `cites=2`), which characterizes $\beta(P(n, k)) = n + 2$ for $k \ge 4, n \ge 2k + 2$ (does not settle the $n + \lceil n/5 \rceil$ conjecture). Other hits unrelated (2-rainbow/3-rainbow/Roman domination, distance-balance, gap-vertex labellings).
- `DataCite`: `0`. `HAL`: `0`. `Figshare`: `0`. `GitHub`: `repos=0`, `issues=88` (top 5 unrelated: Lovász, Berge–Fulkerson, benzenoids, zero forcing, Boolean two-ply). `HexagonMath`: `0`. `Zenodo`: `34` hits (top 5 unrelated: Kronecker covers, game number, GP(7,2) residual order, F3-domination, zero-forcing).
- `search_web`: confirms the conjecture remains open for $2k < n \le 3k$ and $n \ge 78$ (only partial cases such as $n > 3k$ in `1008.2583v2` and $\beta = n + 2$ in Jin & Wang 2019 are proved).
- Disclosed rate limits: `OpenAlex` `429` and `Semantic Scholar` `429` during this window (please verify `10.1016/j.dam.2018.12.011` and `1008.3208`/`1008.2583` citers at Gate 2/3 once rate limits reset).

## Settlement Summary

- **Status:** **PROVED** — completely self-contained, zero black boxes, elementary proof that $\alpha(P(n, k)) \ge \lfloor 4n/5 \rfloor$ (equivalently $\beta(P(n, k)) \le n + \lceil n/5 \rceil$) for **every** pair of integers $n, k$ with $n > 2k \ge 2$.
- **Core method (`PROOF.md`):**
  - **Lemma 1 (Circle-Packing Lower Bound):** For any $a \in \{1, \dots, n - 1\}$, writing $b = ak \bmod n$, $L_1 = \min(a, n - a)$, $L_2 = \min(b, n - b)$, averaging over all shifts $t \in \mathbb{Z}_n$ of $I_t = \{i : (ai + t) \bmod n \in [0, L_1)\}$ and $J_t = \{j : (aj + t) \bmod n \in [L_1, L_1 + L_2)\}$ gives $\alpha(P(n, k)) \ge L_1 + L_2$ (without requiring $\gcd(a, n) = 1$).
  - **Case 1 ($n$ even, $k$ odd):** bipartite, $\alpha = n$.
  - **Case 2 ($n$ odd, $2k < n \le 3k$):**
    - $n = 2k + 1$: explicit isomorphism $P(n, 2) \xrightarrow{\sim} P(2k+1, k)$ + explicit 5-periodic construction for $P(n, 2)$ ($\alpha \ge \lfloor 4n/5 \rfloor$).
    - $r = n - 2k \ge 3$ (odd): closed-form choice $a = (n - t)/2$ with $t \equiv 2k + 3 \pmod 4$, $tr \le n$, giving $ak \equiv (n + tr)/4 \pmod n$ and $L_1 + L_2 = (3n + t(r - 2))/4 \ge \lfloor 4n/5 \rfloor$ (purely algebraic concavity + finite check $n \le 75$).
  - **Case 3 ($n$ even, $k$ even, $2k < n \le 3k$):** $a = n/2 - 1$ gives $L_1 + L_2 = n/2 + k - 1 \ge 5n/6 - 1 \ge 4n/5$ for $n \ge 30$ (plus finite check $n \le 28$).
  - **Case 4 ($n > 3k$):** self-contained proofs for $k$ odd ($\alpha \ge n - (k+1)/2$), $k = 2$ (5-periodic), and $k \ge 4$ even (alternating-parity $2k$-block construction with exact wraparound count $\le k/2$, plus finite check $4 \le k \le 18, 3k < n \le 4k - 1$ and $k = 4, n \le 29$).
- **Verification:** `verify.py` (stdlib-only, zero-float, exact integer arithmetic, AST-clean).
