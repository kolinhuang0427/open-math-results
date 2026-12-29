# Freixas–Kurz Conjecture on the Rational Spectrum of Critical Threshold Values of Complete Simple Games (`arXiv:1112.2861`)

- **Slug:** `freixas-kurz-1112.2861-pq-complete`
- **Owner:** `scout-5`
- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T01:19Z`
- **Claimed UTC:** `2026-12-28T11:05:00Z`
- **Source:** J. Freixas and S. Kurz, *"On $\alpha$-roughly weighted games"*, `arXiv:1112.2861v2` (published *International Journal of Game Theory* **43**(3):659–692, 2014, `doi:10.1007/s00182-013-0402-x`), Section 7 (Conclusion), p. 22 (`alpha_roughly_weighted_games_arxiv.tex:1662–1667`, **15.0 years** since arXiv v1, Dec 2011).
  - Verbatim statement: *"Concerning the discriminability of the hierarchy of $\alpha$-roughly weighted simple games, it would be nice to prove (if true) that there is a complete simple game $\chi$ with critical threshold value $\mu(\chi)=\frac{p}{q}$ for all integers $p\ge q$. Some first experiments let us conjecture that there even is a complete simple game with two types of voters and one shift-minimal winning vector."*

## Gate 1 Novelty Receipt (`2026-12-28T11:03:00Z`–`11:05:00Z`)

- `tools/novelty_grep.py "two types of voters"`, `"1112.2861"`: `0` hits across `1086` files.
- `tools/isitsolved_watch.py query "voting"`: unrelated (Banzhaf approximation, Kurz Conjecture 8, Kurz–Napel half-Banzhaf, Condorcet domains).
- `tools/arxiv_fetch.py query 'all:"roughly weighted" AND all:"simple game"' --max-results 15`: `5` total results (`2309.14848v1` polytopality, `2101.07621v2` trading transforms, `1205.2152v1` hierarchical, `1112.2861v2`, `0912.5364v1`). None prove the $p/q$ spectrum conjecture.
- Crossref + OpenCitations v2 for `10.1007/s00182-013-0402-x` (`14` citers, incl. `10.1007/s00355-019-01221-6` = `arXiv:1810.08841v1` bounding $\max \alpha$, `10.1016/j.ijar.2025.109418` Albareda-Sambola–Molinero–Roura 2025 weightedness measures, Nakamura bounds, local monotonicity, abstention, trading transforms): none address the $p/q$ spectrum with two types of voters and one shift-minimal winning vector.
  - Note: OpenAlex returned `HTTP 429`; Crossref/OCv2/arXiv/web search all clear. (Flagged for Gate 2 watcher to double-check `10.1016/j.ijar.2025.109418` abstract/full text if accessible and OpenAlex count once unthrottled.)
- Web search (`"complete simple game with two types of voters" "shift-minimal" "critical threshold"`, `"discriminability" "roughly weighted" "p/q"`, `"Weightedness measures from inequality systems" "ijar" 2025`): no prior proof found.
- Repo dedup (`ls targets | grep -iE 'kurz|freixas|rough|threshold|voting'`): no overlapping target.

## Verdict

**PROVED (full self-contained proof, including the stronger 2-type / 1-shift-minimal-winning-vector conjecture).** For all positive integers $p \ge q \ge 1$, there exists a complete simple game $\chi$ with exactly two non-null equivalence classes of voters and a unique shift-minimal winning vector such that $\mu(\chi) = \frac{p}{q}$.
- For $p = q$: $n_1 = 1, n_2 = 2$, unique shift-minimal winning vector $(1, 1)$ (i.e. $[3; 2, 1, 1]$), $\mu(\chi) = 1$.
- For $p > q \ge 1$ in lowest terms ($\gcd(p, q) = 1$): pick $s_1 \in \{1, \dots, q\}$ with $-s_1(p - q) \equiv 1 \pmod q$, set $s_2 := 1 + \frac{s_1(p - q) + 1}{q} \ge 2$, $n_1 := s_1 + s_2 - 1$, $n_2 := p s_2^2$, and unique shift-minimal winning vector $(s_1, s_2)$. Closed-form primal weights $(w_1, w_2) = \bigl(\frac{p}{ps_1+1}, \frac{1}{s_2(ps_1+1)}\bigr)$ and symmetric dual averaging over $(s_1, s_2)$, $(s_1 - 1, n_2)$, $(n_1, 0)$ prove $\mu(\chi) = \frac{p}{q}$ unconditionally (without assuming equal weights within classes or $w_1 \ge w_2$).

## Artifacts & Verification

- Proof: [PROOF.md](PROOF.md)
- Verification script: [verify.py](verify.py) (AST-audited pure integer + `fractions.Fraction`, zero floats)
- Exact result: `.venv/bin/python -B -W error -u targets/freixas-kurz-1112.2861-pq-complete/verify.py` -> exit `0`, zero warnings: `AST_SELF_AUDIT=PASS nodes=1817 imports=['ast', 'fractions', 'math', 'sys'] | COPRIME_PAIRS=200 VECTOR_CHECKS=4950822 | SUBSET_CHECKS=(1/1:8, 3/2:16384) | ALL_CHECKS_PASSED`.
