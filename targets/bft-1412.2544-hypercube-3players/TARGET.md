# bft-1412.2544-hypercube-3players

- source: Laurent Bulteau, Vincent Froese, and Nimrod Talmon, *"Multi-Player Diffusion Games on Graph Classes"*, `arXiv:1412.2544v3` [cs.GT] (12 Apr 2017; first submitted 8 Dec 2014; *Internet Mathematics* 2017, §5 *"Conclusion"*), and Manuela Hopp, *"On Nash Equilibria for a Competitive Diffusion Game on Hypercubes and Grids"*, Bachelor's thesis, TU Berlin (13 Dec 2015), §3.2 **Conjecture 1** (p. 20)
- status: reported
- owner: scout4b
- updated: 2026-12-12T06:48:00Z
- identifiers: arXiv:1412.2544; Bulteau; Froese; Talmon; Hopp; competitive diffusion game; hypercube; three players; pure Nash equilibrium; Conjecture 1

## Statement (quoted verbatim)

From `tools/.arxiv_cache/eprint/1412.2544/diffusion_games_arxiv.tex` (§5 *"Conclusion"*, ll. 1456–1457):

> *"A further immediate question (generalizing~\autoref{thm:hypercubes}) is whether a \nash exists for three players or more than four players on a $d$-dimensional hypercube."*

And from Manuela Hopp, *On Nash Equilibria for a Competitive Diffusion Game on Hypercubes and Grids* (TU Berlin BA thesis, 13 Dec 2015, §3.2, p. 20):

> **Conjecture 1.** *"In a diffusion game for three players on a $d$-dimensional hypercube, the strategy profile $(p_1, p_2, p_3) := (0^d, 0^{d-1}1, 1^d)$ is a Nash equilibrium."*

## Resolution Summary

**YES — complete proof of Hopp's Conjecture 1 and the 3-player hypercube open question of Bulteau–Froese–Talmon (`arXiv:1412.2544v3`) for ALL dimensions $d \ge 1$ (`PROOF.md`, 1-page elementary binomial Book proof):**

- **Theorem 1 (`PROOF.md`):** For every integer $d \ge 1$, the strategy profile $(p_1, p_2, p_3) := (0^d,\; 0^{d-1}1,\; 1^d)$ is a pure Nash equilibrium of the $3$-player competitive diffusion game on the $d$-dimensional hypercube $H_d$.
- **Exact payoffs ($m := d - 1$, $c(t) := 2^{-2t}\binom{2t}{t}$):**
  - For even $d = 2t$ ($t \ge 1$): $U_1 = U_2 = 2^{d-2}$, $U_3 = 2^{d-1} - \binom{d-1}{t-1}$.
  - For odd $d = 2t + 1$ ($t \ge 0$): $U_1 = 2^{d-2} + \frac{1}{2}\binom{d-1}{t}$, $U_2 = 2^{d-2} - \frac{1}{2}\binom{d-1}{t}$, $U_3 = 2^{d-1} - \binom{d-1}{t}$ (note: for $d = 1$, $U = (1, 0, 0)$).
- **Proof structure:**
  1. **Base cases $d \in \{1, 2, 3\}$:** verified explicitly by direct propagation (and by `verify.py`).
  2. **Lemma 1 (Exact Voronoi domination for all $d \ge 4$):** For the base profile $(p_1, p_2, p_3)$, $U_i \ge V_i$ (unique-closest-vertex count), while for every single-player deviation replacing $p_i$ by $q \in \{0, 1\}^d$, $U_i \le V_i$ (proved in 10 lines directly from the synchronous tie-removal propagation rule via triangle inequality and coordinate flipping — no external lemma needed).
  3. **Lemma 2 (Closed-form product factorizations & binomial inequalities):** Writing $q = (u, b)$ with $|u| = k$ and $l := m - k$, all three strict Voronoi counts factor as elementary products of the three half-tail probabilities $p(n), p^-(n), p^+(n)$:
     - $V_1(d, k, 0)/2^m = p^+(k)p^+(l) + p^-(k)p^-(l) \le p^+(m)$ (via log-convexity $c(a)c(b) \le c(a+b)$) and $V_1(d, k, 1)/2^m = 2p(k)p(l) \le \frac{1}{2} \le p^+(m)$;
     - $V_2(d, k, 0)/2^m = p(k)(p^+(l) + p^-(l)) \le p(m)$ (and symmetric for $b = 1$);
     - $V_3(d, k, b)/2^m = p(k) + p^-(k) = 1 - c(\lceil k/2 \rceil) \le 1 - c(\lceil m/2 \rceil)$.

## Scope / What Is NOT Claimed

- **Not claimed:** Hypercubes $H_d$ with **$k \ge 5$ players** (the other half of the hypercube sentence in `1412.2544v3` §5).
- **Not claimed:** $4$-player $m \times n$ grids ($m, n > 6$) or the general-graph threshold $n \le \frac{3}{2} k + 1$ in `1412.2544v3` §5.

## Gate 1 Novelty Receipt (`2026-12-12T06:48:00Z`)

- `targets/` & `RESULTS.md`: `0` hits for `1412.2544`, `diffusion game`, `Bulteau`, `Froese`, `Talmon`, `Hopp`.
- `tools/novelty_grep.py` (462 files): `0` relevant hits.
- `tools/isitsolved_watch.py`: `0` hits for `1412.2544` or `diffusion game`.
- `google_search`: checked `"diffusion game" "hypercube" "three players"`, `"0^{d-1}1" "1^d" "hypercube" "diffusion"`, `"competitive diffusion" "Bulteau" "Froese" "Talmon" "hypercube"`, `"1412.2544" "hypercube"`, `"Manuela Hopp" "diffusion" "three players"` -> **`0` prior proofs** (only `1412.2544` itself and Hopp's 2015 BA thesis stating Conjecture 1).
- **Flagged for Gate 2:** Please inspect the full forward citation list of `arXiv:1412.2544` / *Internet Mathematics* 2017 (`Bulteau–Froese–Talmon`, incl. any DOI) and Hopp's 2015 TU Berlin BA thesis, plus any 2015–2026 follow-ups on competitive diffusion games / Voronoi games on hypercubes.
