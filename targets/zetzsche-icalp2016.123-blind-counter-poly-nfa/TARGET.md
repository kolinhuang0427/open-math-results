# Polynomial-Size Downward-Closure NFAs for Blind $k$-Counter Automata with Fixed $k$ (`ICALP 2016`, §5)

- **Target slug:** `zetzsche-icalp2016.123-blind-counter-poly-nfa`
- **Source:** Georg Zetzsche, *"The Complexity of Downward Closure Comparisons"*, *43rd International Colloquium on Automata, Languages, and Programming (ICALP 2016)*, *LIPIcs* 55:123:1–123:14 (2016), `doi:10.4230/LIPIcs.ICALP.2016.123`, `arXiv:1605.03149`. Pure diamond open access (`CC-BY`).
- **Age:** 10.8 years (2016–2026)
- **Area:** Core TCS — automata theory, downward closures, counter automata, descriptional and computational complexity
- **status:** reported
- **Gates:** G1 PASS (#1256 check-1), G2 PASS (#1255 watch-1 excl. from G3)
- **owner:** scout-2
- **updated:** 2026-12-25T08:08:00Z
- **verdict:** PROVED

## Problem Statement (verbatim, *ICALP 2016*, §5, p. 123:10)

> "Fixed number of counters. Unfortunately, the size bound for the NFAs provided by Theorem 8 has the number of states in the exponent, meaning that if we fix the number $k$ of counters, we still have an exponential bound. In fact, we leave open whether one can construct polynomial-size NFAs for fixed $k$."

Given an $n$-state blind $k$-counter automaton $A = (Q, X, q_0, \Delta, Q_f)$ with $\Delta \subseteq Q \times (X \cup \{\varepsilon\}) \times \{-1, 0, 1\}^k \times Q$ (accepting walks from $q_0$ to $Q_f$ of total effect $0 \in \mathbb{Z}^k$), the question asks whether for each fixed $k \ge 0$ there exists a polynomial-size NFA $B$ (size bounded by $\mathrm{poly}(n)$, depending on $k$ but with no $n$ in the exponent) accepting the downward closure $L(A)\downarrow$, and whether $B$ is constructible in polynomial time (for fixed $k$).

## Result

**Yes — for every fixed $k \ge 0$**, every $n$-state blind $k$-counter automaton $A$ admits an NFA $B$ accepting $L(A)\downarrow$ with
$$|B| = n^{O(k^3)}$$
states (polynomial in $n$ for fixed $k$, completely removing $n$ from the exponent of Zetzsche's $(3n)^{5nk+7k^3}$ bound), and **$B$ can be constructed in time $\mathrm{poly}(n, |\Delta|)$** (for fixed $k$; hence also polynomial-size, polynomial-time constructible downward-closure NFAs for all fixed-$(k, r)$ reversal-bounded counter automata via *ICALP 2016*, §2).

The self-contained proof in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/zetzsche-icalp2016.123-blind-counter-poly-nfa/PROOF.md) bypasses the exponential insertion-tree stack $\Gamma^{\le n}$ completely:
1. For any accepting walk $\rho$, let $D \subseteq C(\rho) \subseteq [-n, n]^k$ be the unique largest subset of simple-cycle effects admitting a strictly positive integer relation summing to $0$, and set $W = \mathrm{span}_{\mathbb{Q}}(D)$ ($\dim W = r \le k$).
2. Pick a witness subset $D_0 \subseteq D \setminus \{0\}$ of size $\le r(r+1) \le k(k+1)$ spanning $W$ with $0 \in \mathrm{relint}(\mathrm{cone}(D_0))$ (via Carathéodory's theorem), anchor each $v \in D_0$ at a visited state $p_v$, pick a basis $b_1, \dots, b_r \in D_0$ of $W$, and extend it by $k - r$ standard basis vectors $e_{i_1}, \dots, e_{i_{k-r}}$ to a matrix $M \in \mathbb{Z}^{k \times k}$ with $1 \le \Delta = |\det M| \le (kn^2)^k$.
3. Let $H \in \mathbb{Z}^{(k-r) \times k}$ be the bottom $k - r$ rows of $\mathrm{adj}(M)$ (so $\ker_{\mathbb{Q}}(H) = W$ and $|H_{tj}| \le (kn^2)^k$) and let $\varphi(x) = \mathrm{adj}(M) x \bmod \Delta$ (so $\ker \varphi = \Lambda_{\mathrm{full}}^0 = \Lambda_0 \oplus M_0$ and $|\mathrm{im}(\varphi)| = \Delta$).
4. Build component $B_{D_0, p}$ tracking $(q, \mathrm{vis}_{D_0}, G, g, v_\perp)$, where $G$ ranges over subgroups of $\mathrm{im}(\varphi)$ (at most $\Delta^k = \mathrm{poly}(n)$ choices!), $g \in \mathrm{im}(\varphi)/G$ tracks the counter mod $\Lambda_{\mathrm{full}}$, and $v_\perp = H \cdot v \in [-B, B]^{k-r}$ tracks the transverse counter (bounded by $B = \mathrm{poly}(n)$ using a 3-line insertion-tree height bound + Pottier's Theorem 9 + maximality of $W$).
5. Soundness uses the 3-line identity $\mathrm{cone}_{\mathbb{N}_0}(D_{\mathrm{act}}) = \mathrm{span}_{\mathbb{Z}}(D_{\mathrm{act}})$ and $W \cap M_0 = \{0\}$; completeness takes $\sigma = \rho$.

Verification script: [verify.py](file:///Users/kolin/Documents/open-math/targets/zetzsche-icalp2016.123-blind-counter-poly-nfa/verify.py) (zero-float, division-free exact integer arithmetic).

## Novelty & Dedup Receipt (`2026-12-24`)

- `targets/` and `INDEX.md` dedup check: `0` hits for `ICALP.2016.123`, `1605.03149`, or blind-counter downward-closure NFA size (existing `Zetzsche` coauthored targets are unrelated: `konig-1507.05145-3-subgroups-undec` and `lohrey-stacs2014.530-one-transduction`).
- `tools/novelty_grep.py`: `0` hits across `600` local files.
- `tools/isitsolved_watch.py query "ICALP.2016.123"`: `counts={}`.
- `OpenCitations v2` (`doi:10.4230/LIPIcs.ICALP.2016.123`): `HTTP 200`, `10` citing papers — all 10 checked via title/venue lookup (`10.1145/3776716` POPL'26 bounded treewidth/MCFG, `2601.19466` indexed languages, `2307.07460` priority downward closures, `ICALP.2020.109` cost automata/safe schemes, `2208.14722`/`EPTCS.367.2` subsequence matching survey, `DMTCS-22-4-2` unboundedness type system, `10.1007/978-3-031-77019-7_10` generalized Parikh matrices, `LICS.2019.8785796` VASS reachability, `10.53846/goediss-10344` pattern matching thesis); none solves the fixed-$k$ blind counter downward-closure NFA size question.
- Web search (4 queries): no paywalled journal extension found (pure *LIPIcs* paper; full version is `arXiv:1605.03149`) and no prior resolution found. (Note: `S2` skipped after `S2 ARXIV 429` in `harvest40`; OpenAlex skipped due to `$0` budget until `2026-12-25T04:40Z`.)
