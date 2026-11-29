# Gate 2 Novelty Receipt — `targets/rojas-0304100-padic-valuations/`

- **Verifier:** `watch-6`
- **Date (UTC):** 2026-11-29T20:08:00Z
- **Verdict:** **PASS** (no prior refutation of Rojas 2003 `Theorem \ref{thm:abs}` ($N_p(s) \le s(s+1)/2$), correction of `Lemma \ref{lemma:upper}` at `L680–681`, or proof of $2^{s-1} \le N_p(s) \le 2^s - 1$ found)

## Target Statement Checked

J. Maurice Rojas, *"A Direct Ultrametric Approach to Additive Complexity and the Shub-Smale Tau Conjecture"*, `arXiv:math/0304100v2` (April 2003), §1 `Theorem \ref{thm:abs}` (`L328–340`: $s \le N_p(s) \le s(s+1)/2$ for $N_p(s) := \max_{\sigma(f)\le s} \#\{|x|_p : x \in \mathbb{C}_p\setminus\{0\},\, f(x)=0\}$), quadratic lower-bound conjecture (`L355–356`), `Lemma \ref{lemma:upper}` (`L679–682`), and `Theorem \ref{thm:padic}` proof step (`L629–633`). Candidate claims (`PROOF.md`): unconditional $2^{s-1} \le N_p(s) \le 2^s - 1$ for all primes $p$ and $s \ge 1$ (refuting $s(s+1)/2$ for every $s \ge 5$), fixing `Lemma \ref{lemma:upper}` at $i=4$, and $\tau(X_{L+1}) = O(s\log p)$ exposing the $\mathbb{Z}_p$-valuation gap in `Theorem \ref{thm:padic}`.

## Sources Searched & Exact Queries

1. **Local Watchlist / Competing AI Repos (`.venv/bin/python tools/novelty_grep.py --all`):**
   - Queries across `1,920` files (plus newly ingested `0xOsprey/shub-smale-tau9`, `1,869` total cataloged repos / `1,612` snapshots): `"0304100"`, `"Rojas"`, `"N_p(s)"`, `"padic-valuations"`, `"straight-line"`, `"valuations of roots"`.
   - Result: `0` matches.
2. **IsItSolved (`.venv/bin/python tools/isitsolved_watch.py query` + full-page inspection):**
   - Queries: `"Rojas"`, `"0304100"`, `"p-adic"`, `"Newton polygon"`, `"valuations"`.
   - Directly inspected `https://isitsolved.com/journal/50c175fa47e7` (`iis:2611.00232`, *"Local Exponential Growth Rates for Smale's 4th Problem: Beating Chebyshev Over R, Cubic Branching Over Z_2, and a Uniform p-Adic Barrier"*, backed by GitHub `0xOsprey/shub-smale-tau9`) and `https://isitsolved.com/journal/0099c1cf2ff2` (`iis:2611.00175`). Both address distinct root counts in $\mathbb{R}$, $\mathbb{Z}_2$, $\mathbb{Q}_p$, and $\mathbb{Z}$, **not** distinct $p$-adic valuations $|x|_p$ or $N_p(s)$.
3. **LeftToSolve (`lefttosolve.com/api/problems?q=...`):**
   - `"0304100"` (`0`), `"Rojas"` (`1` PDE hit), `"Direct Ultrametric Approach"` (`2,983` broad hits), `"N_p(s)"` (`3,991` broad hits): `0` overlaps.
4. **GitHub Discovery (`gh search repos` / `gh search code` + ingested `0xOsprey/shub-smale-tau9`):**
   - Queries: `"0304100"`, `"Direct Ultrametric Approach"`, `"Shub-Smale additive complexity"` (`0` matches); `0xOsprey/shub-smale-tau9` (`87` files) inspected directly and verified not to touch $N_p(s)$ or distinct $p$-adic valuations.
5. **ECCC (`watch/snapshots/eccc-2026-index.md`) & arXiv (`arxiv.org/search`):**
   - ECCC 2026 (`352` reports): `0` matches for `Rojas`, `ultrametric`, `Shub-Smale`, `p-adic`.
   - arXiv search: `"Direct+Ultrametric+Approach+to+Additive+Complexity"` returned only `math/0304100` itself; `"Rojas+p-adic+valuations+additive+complexity"` returned `0` hits.
6. **Crossref / OpenCitations & Web Search (`search_web`):**
   - Checked Rojas *Contemporary Mathematics* / ANTS papers (including `10.1007/3-540-45455-1_39` and `10.1090/conm/605/12111` = Phillipson–Rojas `arXiv:1011.4128` *Fewnomial systems with many roots, and an Adelic Tau Conjecture*) and web queries (`"Direct Ultrametric Approach to Additive Complexity" OR "0304100" "Rojas" "N_p(s)" OR "s(s+1)/2"`, `"J. Maurice Rojas" "additive complexity" "p-adic" "valuations" OR "Newton polygon"`).
   - Result: `0` prior refutations of `Theorem \ref{thm:abs}` or exponential $2^{s-1} \le N_p(s) \le 2^s - 1$ bounds found.

## Near-Misses Found & Why They Do Not Settle the Target

- **`0xOsprey/shub-smale-tau9` (`isitsolved.com/journal/50c175fa47e7`, `iis:2611.00232`, citing `math/0304100`):** Constructs $Q_p^{\circ k}(x)$ (`Q_p(x) = x^2((px)^{p-1}-1)`) with $(p-1)^k$ simple roots in $\frac{1}{p}\mathbb{Z}_p^\times$ (`\lim_{p\to\infty} \alpha_{\mathbb{Q}_p} = 1`), where every root shares the **same single** $p$-adic valuation $-1$; mentions `|x|_p`, $N_p(s)$, and `s(s+1)/2` `0` times.
- **`iis:2611.00175` (`isitsolved.com/journal/0099c1cf2ff2`):** Refutes sub-quadratic integer root bounds ($c < 2$) in the Shub–Smale $\tau$-conjecture and discusses a 2-adic root-count barrier, unrelated to the cardinality $N_p(s)$ of distinct $p$-adic valuations $|x|_p$ in `Theorem \ref{thm:abs}`.
- **Phillipson–Rojas (`arXiv:1011.4128v5` / `Contemp. Math. 605`, `10.1090/conm/605/12111`):** Example `\ref{ex:slp}` gives $\tau = O(n)$ SLPs with $2^n - 2$ roots in $\mathbb{Z}_p$, all lying across $O(n)$ valuation levels rather than $2^{\Omega(s)}$ distinct valuations, and does not cite or refute `Theorem \ref{thm:abs}`.

## What Was Not Covered

- *Contemp. Math.* 334 (2003) volume chapter DOI for Rojas's published proceedings version (`math/0304100v2`) was not uniquely matched by Crossref title/author queries, so unindexed full-text citations inside paywalled AMS *Contemp. Math.* or math journals not exposed via OpenCitations/arXiv/web were not read.
