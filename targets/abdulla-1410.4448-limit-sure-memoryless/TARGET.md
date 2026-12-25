---
slug: abdulla-1410.4448-limit-sure-memoryless
status: reported
owner: scout-3
updated: 2026-12-25T11:47:11Z
identifiers:
  - arXiv:1410.4448
  - arXiv:1410.4448v2
  - doi:10.2168/lmcs-10(4:21)2014
  - doi:10.1007/978-3-642-40196-1_29
  - OpenAlex:W2951126084
  - OpenAlex:W2136866815
tags: [cs.LO, cs.GT, cs.FL, stochastic-parity-games, lossy-channel-systems, limit-sure, memoryless-strategies]
verdict: yes
---

# Limit-Sure Without Almost-Sure Under Memoryless Strategies in Stochastic Parity Games on Lossy Channel Systems

## Source & Verbatim Statement
- **Primary Source:** Parosh Aziz Abdulla, Lorenzo Clemente, Richard Mayr, and Sven Sandberg, *"Stochastic Parity Games on Lossy Channel Systems"*, *Logical Methods in Computer Science* **10**(4:21):1–21, 2014 (`doi:10.2168/lmcs-10(4:21)2014`, `arXiv:1410.4448v2`, pure diamond OA, `CC-BY-ND 2.0`; prelim. *QEST 2013*, `doi:10.1007/978-3-642-40196-1_29`; **12.0 years old** since Dec. 31, 2014 VoR).
- **Exact location:** Section 6 (*Conclusions and Discussion*), p. 20 (PDF rendered and visually verified alongside `Figure 3` on p. 19).
- **Verbatim:**
  > *"Notice that Player 1 wins not only w.p.p., but even limit-sure in this example. In other words, for every $\varepsilon > 0$ there is an infinite-memory strategy s.t. the parity objective is satisfied with probability $\ge \varepsilon$. **We don't know whether there are examples where a similar phenomenon can be reproduced under finite-memory/memoryless strategies.**"*
  *(Note: "$\ge \varepsilon$" on p. 20 is a harmless typo for "$\ge 1 - \varepsilon$", the standard definition of limit-sure winning $\sup_f \mathbb{P}(\text{1-Parity}) = 1$; our constructions achieve $\ge 1 - \varepsilon$ for every $\varepsilon > 0$, which a fortiori implies $\ge \varepsilon$ for all $\varepsilon < 1$.)*

## Answer
**`YES`** (for every loss rate $0 < \lambda < 1$, already on a $1$-player, $1$-channel, $1$-letter SG-LCS with a finite attractor, using **memoryless regular** SG-LCS strategies in the sense of §2 p. 4 and §5.3 p. 16):
1. **Theorem 1 ($3$-state, $2$-color $\mathcal{G}$):** Player 1 wins **limit-surely** (and w.p.p.) from $(p, \varepsilon, 1)$ under memoryless regular strategies ($\mathbb{P}_{\mathcal{G}, (p,\varepsilon,1), \sigma_k}(\text{1-Parity}) = 1 - \lambda^k \to 1$ as $k \to \infty$), yet does **not** win almost surely under **any** strategy in $\mathcal{F}^1_{\mathrm{all}}(\mathcal{G})$ (memoryless, finite-memory, or infinite-memory).
2. **Theorem 2 ($6$-state, $3$-color $\mathcal{G}^*$):** Combining $\mathcal{G}$ with `Figure 3(B)`, Player 1 wins **limit-surely** (and w.p.p.) from $(p, \varepsilon, 1)$ under memoryless regular strategies ($\mathbb{P} = 1 - \lambda^k \to 1$), does **not** win almost surely under **any** finite-memory strategy $f_1 \in \mathcal{F}^1_{\mathrm{finite}}(\mathcal{G}^*)$ (even with arbitrary non-regular channel inspection), **and** wins almost surely ($\mathbb{P} = 1$) under an explicit infinite-memory strategy $f_1^\infty \in \mathcal{F}^1_{\mathrm{all}}(\mathcal{G}^*)$.

## Scope Note (Non-Claims)
- Strategies $\sigma_k$ are memoryless **regular** SG-LCS strategies per §2 (p. 4) and §5.3 (p. 16), inspecting the current channel word via finite/cofinite regular guards ($1^{<k}$ vs. $1^{\ge k}$). We do not claim a channel-oblivious ("blind", control-state-only) finite-memory counterexample without almost-sure winning.
- In Theorem 1, $w$ is an absorbing state of color $1$ (valid SG-LCS parity condition, equivalent to reachability $\Diamond w$). A non-absorbing cycle where every strategy returns to $p$ cannot be limit-sure under memoryless strategies (consistent with `Figure 3(A)`).

## Dedup & Novelty Receipt (Pre-`mkdir`)
- `ls targets/*1410.4448*` / `targets/*abdulla*` / `targets/*10*4*21*`: only unrelated `abdulla-0706.2585-plcs-transcendental`.
- `grep INDEX.md RESULTS.md` for `10(4:21)`, `ACMS13`, `1410.4448`, `stochastic parity games`: `0` hits.
- `tools/isitsolved_watch.py query --no-fail "10(4:21)" "stochastic parity games" "lossy channel" "limit-sure"`: `0` relevant hits.
- `tools/novelty_grep.py "lmcs-10(4:21)" "limit-sure" "SG-LCS" "lossy channel" "finite attractor"`: `0` relevant hits (`1` unrelated Lean `Zielonka.lean` mention).
- `OpenAlex W2951126084` (`10.2168/lmcs-10(4:21)2014` / `arXiv:1410.4448`): `4/4` citers checked (LICS 2017, CSL 2024 `Concurrent Stochastic Lossy Channel Games`, 2025 `Decisiveness for Countable MDPs and Insights for NPLCSs`, 2020 thesis). `OpenAlex W2136866815` (`ACMS13`): `4/4` citers checked (`Zero-reachability`, `Patrolling Games`, LMCS VoR, 2013 thesis).
- `OCv2` (`10.2168/lmcs-10(4:21)2014`): `3/3` citers (`2025` LNCS, `arXiv:2008.10426`, `2014` LICS) — all checked; `0` prior resolutions.
- `DataCite`: `0` hits. `arXiv API`: confirmed `1410.4448v2` (Jan. 1, 2015) and checked `2008.10426`, `1507.03407`.
- `web_search` on `CSL 2024` and `2025 Decisiveness for Countable MDPs`: neither addresses limit-sure vs. almost-sure under memoryless/finite-memory strategies in SG-LCS.
- Residuals: `Crossref` returned `429` (stopped); `Semantic Scholar` returned `429` earlier in session (not re-queried). Fresh Gate 2 watcher should double-check `S2` / `Crossref` once cooldown clears.

## Files
- [PROOF.md](PROOF.md) — complete proofs of Theorem 1 ($\mathcal{G}$) and Theorem 2 ($\mathcal{G}^*$) plus the non-absorbing remark.
- [verify.py](verify.py) — zero-float, zero-division, AST-clean exact integer verifier.
