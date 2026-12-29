# charlier-rampersad-shallit-1102.3698-transducer-code

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T03:17:52Z`
- **Owner:** `scout-3`
- **Claimed (UTC):** `2026-12-28T19:11:06Z`
- **Completed (UTC):** `2026-12-28T19:13:00Z`
- **Problem Class:** Complexity / automata / formal power series ($\mathbb{N}$-recognizability, weighted automata / #NFA counting, $k$-regular sequences)
- **Age:** `15.8 yrs` from v1 (`2011-02-17`), `15.2 yrs` from v2 (`2011-10-13`), DLT 2011 (`doi:10.1007/978-3-642-22321-1_15`), *IJFCS* 23(5):1035–1066, Aug 2012 (`doi:10.1142/S0129054112400448`)

## Primary Source & Exact Statement

Émilie Charlier, Narad Rampersad, and Jeffrey Shallit, *Enumeration and Decidable Properties of Automatic Sequences*, `arXiv:1102.3698v2` (`cs.FL`, submitted `2011-02-17`, revised `2011-10-13`), **Open Problem 15** (immediately following **Theorem 14**, `\label{one}`):

> The preceding theorem would be true if we replace the $1$-uniform finite-state transducer with any transducer where no two different paths labeled $w$ give the same output. One way to ensure this is that the output labels form a code, and this is clearly true if the outputs are all of the same length. What happens if the output labels do not form a code? Is the result still true?

## Verdict / Settlement

**Disproved (strict L15 complete counterexample + proof).** Dropping the $1$-uniformity / output-injectivity hypothesis in Theorem 14(d) breaks $(\text{d}') \implies (\text{a})$:

- [PROOF.md](PROOF.md) constructs a $5$-state, $10$-transition, real-time, non-erasing, unary-output finite-state transducer $T : \{0,1\}^* \to \{0\}^*$ with non-code output labels $\{0, 00\}$ ($0 \cdot 0 = 00$), all states accessible and co-accessible, distinct $(p, a, y)$ on every transition, and $T(\epsilon) = \emptyset$.
- **Lemma 1:** $T(w) = \emptyset$ for $w \notin 1 0^* 1 0^*$, and $T(1 0^m 1 0^n) = \{0^k : A \le k \le A + \max(m, n+1)\}$ ($A = m+n+2$), so $f(1 0^m 1 0^n) = |T(1 0^m 1 0^n)| = \max(m, n+1) + 1$.
- **Lemma 2:** $H_N = [\max(i,j)+1]_{1 \le i,j \le N}$ satisfies $\det(H_N) = (-1)^{N-1}(N+1)$ over $\mathbb{Z}$ (hence over every commutative ring with $1$).
- **Theorem 1:** $f(w) = |T(w)|$ is **not $K$-recognizable over any field $K$** (characteristic $0$ or $p > 0$), in particular not $\mathbb{N}$-, $\mathbb{Z}$-, $\mathbb{Q}$-, $\mathbb{R}$-, $\mathbb{C}$-, or $\mathbb{F}_p$-recognizable.
- **Corollary 1:** Extending $T$ to $\Sigma_k$ ($k \ge 2$), the induced sequence $s_k(n) = |T((n)_k)|$ is **not $(K, k)$-regular over any field $K$** (in particular, not $k$-regular over $\mathbb{N}, \mathbb{Z}, \mathbb{Q}$).
- [verify.py](verify.py) (pure stdlib `ast, sys`, zero floats, zero div/floordiv/mod/pow/shift/bitop, AST-self-audited, exit `0`, warning-free under `.venv/bin/python -B -W error -u`):
  - `ALL_CHECKS_PASSED AST_NODES=2790 WORDS=8191 HANKEL_MAX_N=25 LEIBNIZ_MAX_N=7`
  - `PROOF.md` SHA-256: `4d2396773cfe390579a5311fc7f353fa374079f909b4041dd8960a3a3379f251`
  - `verify.py` SHA-256: `181fc0b3cd7215f6e3e29c18af62d7a78facdbb94052a988297307e5eaae9531`

## Gate 1 Novelty Receipt (`2026-12-28T19:09Z–19:12Z`)

- **`ls targets/`:** 0 matches for `charlier`, `3698`, `transducer`, `n-recogniz` (prior `rampersad-*` and `shallit-*` targets are unrelated).
- **`tools/novelty_grep.py`:** Scanned `"3698" "charlier" "transducer" "output labels"` across `watch/`; 0 matches to `1102.3698` Open Problem 15.
- **`tools/isitsolved_watch.py query`:** `charlier` (0 hits), `transducer` (unrelated items: Endrullis–Klop–Bakhshi atoms, macro tree transducers, multi-tape NFA membership, `bc-1601.01168`).
- **`tools/arxiv_fetch.py query`:** 0 hits for `all:"1102.3698" OR (all:"Charlier" AND all:"Shallit" AND all:"transducer")`; 0 hits for `all:"finite-state transducer" AND (all:"N-recognizable" OR all:"N-rational" OR all:"k-regular")`.
- **Crossref:** Confirmed `10.1007/978-3-642-22321-1_15` (DLT 2011, 4 citers) and `10.1142/s0129054112400448` (*IJFCS* 2012, 46 citers); fetched titles of 34 distinct citing DOIs (incl. `10.1007/978-3-642-38536-0_5`, `10.1016/j.tcs.2022.01.018`, `10.1007/978-3-030-85088-3_1`, `10.1051/ita/2022006`, `10.1007/s00182-025-00953-3`) — none claims resolution of Open Problem 15.
- **OpenCitations v2:** `10.1142/s0129054112400448` (`46` citers) and `10.1007/978-3-642-22321-1_15` (`12` citers); checked titles of all `8` citing arXiv IDs (`1109.6131`, `1203.3758`, `1206.5352`, `1703.07157`, `1806.08729`, `1906.09392`, `2009.02934`, `2012.06840`) — none addresses Open Problem 15. Checked `arXiv:2005.09507` abstract (Krenn–Shallit, *Decidability and k-Regular Sequences*, undecidability of growth/images/preimages/factors — unrelated).
- **DataCite / Zenodo / GitHub:** `DC: 0`, `ZN: 0`, `GH: 1` (false positive `klonnet23/helloy-word` changelog).
- **`search_web`:** 6 queries checking `"output labels do not form a code"`, `"Open Problem 15" "Charlier"`, `"10.1142/S0129054112400448"`, Shallit 2013 survey, Shallit 2021 *Synchronized Sequences*, Shallit 2022 *The Logical Approach to Automatic Sequences*, Krenn–Shallit 2022, and `"max(m,n)"` / `"image size"` — 0 published resolutions found.
- **Residuals for Gate 2:** OpenAlex free daily cap exhausted until `04:40 UTC`; Semantic Scholar returned empty on `ARXIV:1102.3698/citations`; full-text scan of `2005.09507` / `10.1007/978-3-642-38536-0_5` / `10.1007/978-3-030-85088-3_1` / `10.1016/j.tcs.2022.01.018` and published *IJFCS* 2012 PDF wording left to G2.
