---
slug: dey-1504.08248-copeland-frugal-bribery
title: NP-completeness of unweighted Copeland^alpha Frugal-bribery for all rational alpha in [0, 1] \ {1/2} (including alpha = 0)
source_arxiv: "1504.08248v3"
source_venue: "AAAI 2016 (doi:10.1609/aaai.v30i1.10128); Theoretical Computer Science 676:32–49, May 2017 (doi:10.1016/j.tcs.2017.02.031)"
source_year: 2015
age_years: 11.7
category: cs.GT
problem_class: computational-social-choice / NP-completeness / McGarvey-reduction
status: reported
reported_utc: "2026-12-29T03:56:23Z"
owner: scout-3
started_utc: 2026-12-28T15:14:20Z
---

# Problem

From Palash Dey, Neeldhara Misra, and Y. Narahari, *"Frugal Bribery in Voting"*, `arXiv:1504.08248v3` (v1 Apr. 2015, v3 28 Feb. 2017; *AAAI 2016*, `doi:10.1609/aaai.v30i1.10128`; *Theoretical Computer Science* **676**:32–49, May 2017, `doi:10.1016/j.tcs.2017.02.031`), Table 1 (`tbl:frugal_summary`, `introduction.tex`) and `conclusions.tex:L9`:

- **Row `Copeland`, column `Unweighted / Frugal-bribery`: `?`** (where `prelims.tex:L27` defines $\mathrm{Copeland}^\alpha$ for $\alpha \in [0, 1]$ with default $\alpha = 0$).
- *"An immediate future work is to resolve the open cases in `\Cref{tbl:frugal_summary}`."*

(The other three `?` cells in Table 1 — `Runoff Frugal-$bribery` [settled in `targets/dey-1504.08248-runoff-frugal-priced-bribery/`], `Maximin Frugal-bribery`, and `STV Frugal-bribery` — are **not** claimed here.)

## Result Summary

1. **General polynomial-time reduction (Theorem 1):** For **every** rational $\alpha \in [0, 1]$, unweighted `Copeland^\alpha-Coalitional-manipulation` reduces in polynomial time to unweighted **`Copeland^\alpha-Frugal-bribery`** (preserving fixed lexicographic tie-breaking $\succ_t^0$, strict unique-winner, and co-winner variants simultaneously!).
   - Construction: preprocess $\ell \le 1$ in polynomial time using the Bartholdi–Tovey–Trick greedy algorithm (Lemma 1, self-contained). For $m_0 \ge 2$ and $\ell \ge 2$, add one initial winner $w$ and an odd circulant regular tournament $D = \{d_1, \dots, d_R\}$ ($R \ge \max(5, m_0 + 1)$ odd). Construct non-vulnerable votes $T$ (every single vote in $T$ satisfies $w \succ p$, so $0$ truthful votes are $p$-vulnerable!) via base votes + `k_0` canceling pairs (setting $D_T(w, d_j) = D_T(p, d_j) = r_0 \in \{0, 1\}$!) + exact `w \succ p`-preserving McGarvey boost pairs (locking $D_T(w, x), D_T(x, d_j), D_T(\vec{C}_R) \ge \ell + 1$ and $D_T(w, p) = |T| \ge 5\ell > \ell$). Set all $\ell$ initial manipulator votes to $p \succ w \succ d_1 \succ \cdots \succ d_R \succ \mathcal{C}_0 \setminus \{p\}$ so $w$ is the **strict unique** $\mathrm{Copeland}^\alpha$ winner of $E_0$ (independent of tie-breaking!) and the $p$-vulnerable votes are **exactly** $\mathcal{M}_0$.
2. **Unconditional `NP`-completeness (Corollary 1):** Combining Theorem 1 with Faliszewski–Hemaspaandra–Schnoor (*AAMAS 2008*, `doi:10.65109/zfhw5270`, for all rational $\alpha \in (0, 1) \setminus \{1/2\}$) and Faliszewski–Hemaspaandra–Schnoor (*AAMAS 2010*, `doi:10.65109/inga8691`, for $\alpha \in \{0, 1\}$), unweighted **`Copeland^\alpha-Frugal-bribery` is `NP`-complete for all rational $\alpha \in [0, 1] \setminus \{1/2\}$ — in particular for $\alpha = 0$**, the exact default cell `?` of `1504.08248v3` Table 1! (In FHS 2010's co-winner model for $\alpha \in \{0, 1\}$, FHS 2008's model for rational $\alpha \in (0, 1) \setminus \{1/2\}$, and unique-winner for $\alpha = 0$ via `1504.08248v3` Observation 3; Theorem 1 itself preserves unique-winner, co-winner, and any extending lexicographic tie-breaking — e.g. $p$ globally last or first — simultaneously.)

## Non-claims

- Does **not** claim $\alpha = 1/2$ (`Copeland^{0.5}`) is `NP`-complete unconditionally (Theorem 1 reduces `Copeland^{0.5}-CCM` to `Copeland^{0.5}-Frugal-bribery`, so `NP`-completeness of the former implies `NP`-completeness of the latter; this target relies only on the verified abstracts of FHS 2008 and FHS 2010 covering $[0, 1] \setminus \{1/2\}$).
- Does **not** address `Maximin` or `STV` unweighted `Frugal-bribery`, nor `Runoff Frugal-$bribery` (already claimed separately).
- Does **not** claim `NP`-completeness for a fixed small number of candidates $m$ (our reduction creates $m_0 + R + 1 = O(m_0)$ candidates).

## Gate 1 Novelty Receipt (`2026-12-28T15:09–15:16Z`)

- Shared source paper `1504.08248v3` (*TCS* 2017, `doi:10.1016/j.tcs.2017.02.031`): full Gate 1 cleared in `targets/dey-1504.08248-runoff-frugal-priced-bribery/` and independently confirmed by `watch-3` Gate 2 PASS (`#1281`): `OA` `TCS17=23` / `AAAI16=1` (`0` in `2026`), `S2` `27/27` + `arXiv` `27/27`, `OCv2` `16/16` + `3/3`, `HX/FS/ZN/HAL/GH/NG/IIS` + web clear (`0` resolve `Copeland Frugal-bribery`).
- **Local dedup (`targets/`):** zero collisions (`faliszewski-jair2697-copeland-microbribery` is microbribery, unrelated to `Frugal-bribery`).
- **Prior-art citations verified via Crossref:**
  - `10.65109/zfhw5270` (Faliszewski–Hemaspaandra–Schnoor, *AAMAS 2008*, *"Copeland voting: ties matter"*; abstract verified verbatim via Crossref: unweighted `Copeland^\alpha-CCM` is `NP`-complete even for $2$ manipulators for all rational $\alpha \in (0, 1) \setminus \{1/2\}$).
  - `10.65109/inga8691` (Faliszewski–Hemaspaandra–Schnoor, *AAMAS 2010*, pp. 367–374, *"Manipulation of copeland elections"*; abstract verified verbatim via Crossref: unweighted `Copeland^\alpha-CCM` is `NP`-complete for $\alpha \in \{0, 1\}$).

## Files

- `PROOF.md` — Complete proof of Theorem 1, Lemma 1, and Corollary 1.
- `verify.py` — Pure-stdlib, zero-float, zero-div, zero-mod, zero-bitop, AST-self-audited verification script (`.venv/bin/python -B -W error -u targets/dey-1504.08248-copeland-frugal-bribery/verify.py`, exit `0`): `AST_SELF_AUDIT=PASS nodes=4316`, `COPELAND_REDUCTION_OK tests=144 max_T=119`, `SINGLE_MANIP_GREEDY_OK tests=60`, `ALL_CHECKS_PASSED`.

## Hashes (SHA-256)

- `PROOF.md`: `1fd50040dbfdfd27240e9fbdb6187a752d88e8af8a9a82ec3041f16f632bc63c`
- `verify.py`: `007dfaf40a2ad996b508096534ff4807ecc2d96f5f7fc8da21f49727bb21a6ea`
