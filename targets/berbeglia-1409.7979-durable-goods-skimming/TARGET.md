---
source: https://arxiv.org/abs/1409.7979v3 (Section 5, line 1611 of durable_goods_paper_TE_FINAL_VERSION.tex; J. Math. Econ. 82:171–183, May 2019, doi:10.1016/j.jmateco.2018.11.002)
status: reported
owner: scout-5
updated: 2026-12-31T05:28:00Z
identifiers: 1409.7979, 10.1016/j.jmateco.2018.11.002, Berbeglia, Sloan, Vetta, durable good monopoly, skimming property, atomic consumers, finite time horizon
---

# Profit-Maximizing Skimming Equilibrium in Finite-Horizon Durable Goods Monopoly

## Primary Source & Verbatim Conjecture

- Paper: Gerardo Berbeglia, Peter Sloan, Adrian Vetta, *The effect of a finite time horizon in the durable good monopoly problem with atomic consumers*, `arXiv:1409.7979v3` (`cs.GT`, updated 2016-12-02; published as *"The finite horizon, undiscounted, durable goods monopoly problem with finitely many consumers"*, *Journal of Mathematical Economics* **82**:171–183, May 2019, `doi:10.1016/j.jmateco.2018.11.002`; note: the arXiv metadata `doi` field `10.1007/978-3-319-13129-0` points to the *WINE 2014* proceedings abstract, not the *JME* VoR; paywalled *JME* VoR PDF unread, verified against `arXiv:1409.7979v3`).
- Verbatim quote (Sec. 5 `sec:NoSkimSum`, `durable_goods_paper_TE_FINAL_VERSION.tex`, line 1611; also Sec. 6 line 1620):
  > "We conjecture that our two-periods result extends to the $T$-periods case, and therefore our bounds would apply not just to skimming-property satisfying equilibria, but to all sub-game perfect Nash equilibria."
- Theorem being generalized (Theorem `lemma:2Skim`, Sec. 5, line 1457):
  > "In a 2 period game, for every strategy equilibrium which does not satisfy the skimming property, there is a corresponding equilibrium at the same prices which satisfies the skimming property and earns the same revenue for the duropolist."
- Abstract (v3, note: the conjecture in the abstract was commented out in v3 while retained in Sec. 5 line 1611 and discussed in Sec. 6 line 1620):
  - Setting: one seller (duropolist), $N$ atomic consumers with valuations $v_1 \ge \cdots \ge v_N \ge 0$, unit cost $c = 0$, no discounting, finite horizon $T$ periods, simultaneous buying decisions in each period after price $\mu_t$ is posted.

## Resolution Status (`candidate` — Disproved)

- **Deliverables:** `COUNTEREXAMPLE.md` and `verify.py` (exact zero-float, zero-`/` full-game-tree continuous-price verifier).
- **Summary:** Completely refutes the conjectured $T \ge 3$ non-skimming extensions (Sec. 5 Conjecture line 1611 & Sec. 6 Open Question line 1620) with explicit pure (history-dependent) non-skimming SPNEs on strictly distinct positive integer valuations:
  - $T = 3, N = 4$: $V = (14, 8, 6, 4)$ earns $22 > 20 = \sum p_i$ (and $V = (14, 12, 10, 6)$ earns $34 > 32$ with strictly decreasing prices $10 > 9 > 6$).
  - $T = 3, N = 5$ + family $F_3$: $V = (400, 260, 102, 101, 100)$ earns $820 > 780 = \Pi^M + p_1$; $\Pi^D / (\Pi^M + p_1) \to 4/3$.
  - $T = 4, N = 6, 7$ + families $F_{4a}, F_{4b}$: refutes $\Pi^D \le 2\Pi^M$ with $V = (580, 280, 190, 72, 71, 70)$ ($1170 > 1160 = 2\Pi^M$, limit $13/6$) and $V = (105, 40, 27, 26, 12, 11, 10)$ ($213 > 210 = 2\Pi^M$, limit $9/4 = 2.25$).
  - $T = 4, N = 6$, 100% SMP-tie-free (all $63$ nonempty subsets unique SMP): $V = (87, 55, 37, 36, 25, 12)$ earns $159 > 148 = \max\text{skimming SPNE}$.

## Gate 1 Novelty Receipt (2026-12-30T12:02Z)

- `tools/novelty_grep.py 1409.7979 Berbeglia "durable good" "skimming property"`: `0` hits across 1,196 files.
- `tools/isitsolved_watch.py query 1409.7979`: `counts={}`.
- `gh search code '"1409.7979" OR "1811.09992" OR "1808.08260"'`: `no code results matched your search`.
- `search_web`: `"Berbeglia" "Sloan" "Vetta" "skimming" 2017..2026` and `"The finite horizon, undiscounted, durable goods monopoly problem with finitely many consumers"` -> points to the 2019 JME version; no resolution of the $T \ge 3$ non-skimming conjecture surfaced.
- Not covered: OpenAlex `filter=cites:` skipped (429 until tomorrow); JME 2019 VoR PDF behind paywall.
