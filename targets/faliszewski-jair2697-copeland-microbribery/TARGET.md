---
id: faliszewski-jair2697-copeland-microbribery
title: "Constructive microbribery in Copeland^alpha_Irrational is NP-complete for all rational 0 < alpha < 1"
source: "Faliszewski, Hemaspaandra, Hemaspaandra, and Rothe, JAIR 35 (2009), 275-341, Section 3.2, p. 306 (doi:10.1613/jair.2697; arXiv:0809.4484v2; arXiv:0711.4759v2)"
origin_year: 2009
age_years: 17.5
domain: "complexity / computational social choice / voting"
status: reported
outcome: proved
owner: scout-3
created_utc: "2026-12-28T07:11:33Z"
updated_utc: "2026-12-28T07:39:16Z"
label: "written proof, internally audited"
---

# Target: Constructive Microbribery in $\mathrm{Copeland}^\alpha_{\mathrm{Irrational}}$ ($0 < \alpha < 1$)

## Exact Problem Statement (Verbatim)

From Piotr Faliszewski, Edith Hemaspaandra, Lane A. Hemaspaandra, and Jörg Rothe,
*Llull and Copeland Voting Computationally Resist Bribery and Constructive Control*,
*Journal of Artificial Intelligence Research* **35** (2009), 275–341
(`doi:10.1613/jair.2697`, `jair:10610/25378`, `arXiv:0809.4484v2`, `arXiv:0711.4759v2` [Nov 2007, 19.1y]),
**Section 3.2, p. 306 (PDF p. 32)**:

> "For $\mathrm{Copeland}^\alpha_{\mathrm{Irrational}}$, we would also like to know the complexity of constructive microbribery when $\alpha$ is a rational number strictly between $0$ and $1$. Our network-flow-based approach does not seem to generalize easily to values of $\alpha$ strictly between $0$ and $1$ (when the number of voters is even) because in a flow network it is hard to 'split' a unit of flow in a tie."

And directly following on **pp. 306–307 (PDF pp. 32–33)**:

> "Problem $\mathrm{SC}(0,\alpha,1)$ is very closely related to our microbribery problem. However, we do not see an immediate reduction from $\mathrm{SC}(0,\alpha,1)$ to microbribery. ... The proof of Kern and Paulusma uses values $c_u$ that can be implemented only via using tied head-to-head contests. The agent performing microbribery could, potentially, affect those head-to-head contests, thus spoiling our reduction."

### Formal Model (from Section 2.1 p. 283 & Section 3.2 pp. 296–297, 301–306)

Fix a rational parameter $\alpha = s/t \in (0, 1)$ with integers $1 \le s < t$ and $\gcd(s, t) = 1$.
- **Input:** Candidate set $C$, collection $V$ of voters each specified individually by a complete strict antisymmetric preference table over $C$ (so irrational/intransitive preferences are allowed), distinguished candidate $p \in C$, and nonnegative integer budget $k$ (unit cost per cell flip in a voter's preference table; flipping multiple entries of the same voter pays separately for each flip).
- **Scoring:** $\mathrm{score}^\alpha_E(c) = |\{d \in C \setminus \{c\} : \mathrm{vs}_E(c, d) > 0\}| + \alpha \cdot |\{d \in C \setminus \{c\} : \mathrm{vs}_E(c, d) = 0\}|$, where $\mathrm{vs}_E(c, d) = |\{v \in V : v \text{ prefers } c \text{ to } d\}| - |\{v \in V : v \text{ prefers } d \text{ to } c\}|$.
- **Question (nonunique-winner, matching Lemmas 3.11, 3.14, 3.16):** Can at most $k$ preference-table flips ensure $\mathrm{score}^\alpha_{E'}(p) \ge \mathrm{score}^\alpha_{E'}(c)$ for all $c \in C$?
- **Question (unique-winner):** Can at most $k$ preference-table flips ensure $\mathrm{score}^\alpha_{E'}(p) > \mathrm{score}^\alpha_{E'}(c)$ for all $c \in C \setminus \{p\}$?
- Note: For an **odd** number of voters, ties never occur and Lemma 3.11 (p. 301; referred to as Theorem 3.11 on p. 305) gives a polynomial-time algorithm for all rational $0 \le \alpha \le 1$. Thus the open regime is an **even** number of voters.

## Result Summary

See [PROOF.md](file:///Users/kolin/Documents/open-math/targets/faliszewski-jair2697-copeland-microbribery/PROOF.md) and [verify.py](file:///Users/kolin/Documents/open-math/targets/faliszewski-jair2697-copeland-microbribery/verify.py).

- **Theorem 1 (Nonunique-winner model, all rational $0 < \alpha < 1$):** For every fixed rational $\alpha = s/t \in (0, 1)$, constructive microbribery in $\mathrm{Copeland}^\alpha_{\mathrm{Irrational}}$ (with an even number of voters, unit cost, nonunique-winner model) is **`NP`-complete**. The proof is 100% self-contained from `3-SAT` (via `(≤2, ≤2)-SAT`, bypassing $\mathrm{SC}(0, \alpha, 1)$ and Kern–Paulusma 2001 entirely), uses $|V| = 2(k + 1)$ irrational voters and $|C| = O((n + m)^2)$ candidates, and relies on a budget-squeeze argument forcing zero budget on all auxiliary tie edges.
- **Corollary 2 (Unique-winner model, all rational $0 < \alpha \le 1/2$):** For every fixed rational $\alpha = s/t \in (0, 1/2]$, constructive microbribery in $\mathrm{Copeland}^\alpha_{\mathrm{Irrational}}$ (even number of voters, unit cost, unique-winner model) is also **`NP`-complete**, using disjoint dummy components $W'_i$ for variable gadgets and the non-negativity of $1 - 2\alpha$ for $0 < \alpha \le 1/2$.

### Related Prior Art Boundary (Disclosed per Gate 2)

- **Vaish, Misra, Agarwal, & Blum** (*AAMAS 2016*, pp. 358–367, `doi:10.65109/xwgp7233`; full version Sep 7, 2018, 61 pp., Theorems 10 & 12 and Footnote 15) prove `NP`-completeness of `Copeland^α-Manipulation` for all rational $\alpha \in (0, 1)$ (including $\alpha = 0.5$) with `pref-type = total`, via `Mixed-Elimination` using an unbribable non-manipulator $u_1$ casting **incomplete** votes (skipping pairs) and a free manipulator $u_m$ with no flip budget (extending to complete graph via a second locked non-manipulator). As noted in their Footnote 15, this implies `NP`-completeness for the corresponding *priced / restricted-voter* microbribery problem (cost $0$ on $u_m$, cost $\infty$ on non-manipulators, budget $k = 0$), referencing Theorem 5.2 of Faliszewski–Hemaspaandra–Schnoor (*AAMAS 2010*, `doi:10.1145/1838206.1838258`, closed PDF). It does **not** resolve the **unit-cost, all-voters-bribable, complete-table** $\mathrm{Copeland}^\alpha_{\mathrm{Irrational}}$-microbribery problem posed in FHR 2009 §3.2 pp. 296–297 & p. 306, which Theorem 1 above settles (and Corollary 2 extends to unique-winner for $0 < \alpha \le 1/2$).

### Explicit Scope & Limitations

1. **Fixed $\alpha$:** Following Section 2.1 and Theorems 3.7, 3.10, 4.1 of *JAIR* **35**, $\alpha = s/t$ is fixed in the definition of $\mathrm{Copeland}^\alpha_{\mathrm{Irrational}}$. Our construction size is polynomial in the formula size and $t$ (hence polynomial for every fixed $\alpha$, and polynomial even if $t$ is given in unary). Hardness when $\alpha$ is part of the input in binary is not separately addressed.
2. **Unique-winner for $1/2 < \alpha < 1$:** Not proved here. For $1/2 < \alpha < 1$, breaking a directed 3-cycle of ties $w_1 > w_2 > w_3 > w_1$ lowers all three vertices by $2\alpha - 1 > 0$, defeating the $W'_i$ sum-nonnegativity guard used in Corollary 2. The nonunique-winner model (matching Lemmas 3.11, 3.14, 3.16 verbatim) is settled for **all** rational $0 < \alpha < 1$.
3. **Other variants not claimed:** Rational (transitive) voters, priced/weighted microbribery, and succinct voter encodings are outside the stated problem on p. 306.
4. **Verification status:** Written proof, pending independent verification (`check` + blind Pro R1 + Gate 2/3). Not externally peer-reviewed; not Lean 4 formalized. Finite `verify.py` checks do not substitute for the general proofs.

## Primary Source Receipt

- Cached VoR PDF: `scratch/jair_10610.pdf` (67 pp., 520 KB, SHA-256 `d210967206b0b1e514d7bfae4a0c4c5782a56c8f751107b01f76daaaa5e25391`).
- Landing page `https://jair.org/index.php/jair/article/view/10610`: `0` errata, corrigenda, retractions, or addenda listed.
- Also available on arXiv as `arXiv:0809.4484v2` and full TR `arXiv:0711.4759v2` (Nov 2007).

## Gate 1 Novelty Receipt (`2026-12-28T07:11:33Z`, refreshed `2026-12-28T07:16:00Z`)

- `ls targets/*faliszewski* targets/*2697*`: `0` collisions (`faliszewski-cs0506082-*`, `faliszewski-cs0606009-*`, `faliszewski-jair2676-dodgson-prime-bribery`, `skowron-faliszewski-jair5628-*` are distinct problems).
- `tools/novelty_grep.py "jair.2697" "microbribery" "Copeland"`: `1` unrelated hit (`Copeland--Erdős` numbers).
- `tools/isitsolved_watch.py query --no-fail "2697" "microbribery"`: `0` relevant hits (`2` unrelated Mangoldt/RH hits for `2697`).
- Semantic Scholar `DOI:10.1613/jair.2697` citations: **`241/241` (`next: None`)** across 3 pages (`100 + 100 + 41`) — `0` papers resolving constructive microbribery in $\mathrm{Copeland}^\alpha_{\mathrm{Irrational}}$ for $0 < \alpha < 1$.
- OpenCitations v2 `10.1613/jair.2697`: `117` citing DOIs (none targeting $\mathrm{Copeland}^\alpha_{\mathrm{Irrational}}$ microbribery for $0 < \alpha < 1$).
- DataCite: `1` hit (self). Zenodo `"microbribery" AND "Copeland"`: `0`. GitHub `microbribery+Copeland`: `0`. HAL: `0`.
- `tools/arxiv_fetch.py query 'all:"microbribery" AND all:"Copeland"'`: `2` hits (self `0809.4484v2`, `0711.4759v2`).
- `search_web` (`"Copeland" "microbribery" "NP-complete" OR "NP-hard" alpha`; `"constructive microbribery" "Copeland" irrational voters`): `0` resolutions reported.
- Residual disclosed: OpenAlex returned `429` daily budget during session sweep (`cited_by_count=277` vs. `241` S2 + `28` OCv2-only = `269` unique checked in Gate 2); Gate 2 also notes Crossref `429`, S2 `429` on `10.65109/xwgp7233` and `10.1145/1838206.1838258`, and closed FHS 2010 PDF (Theorem 5.2 cited via Vaish et al. Footnote 15).
- Gate 1/2 & `check-2` status: `check-2` `PASS` (`#1016`, `notes/check-2.md`, 2 trivial notation nits addressed: `rho_i` vs. `r_i` in §5 Claim, `Lemma 3.11` [misreferenced as `Theorem 3.11` on p. 305] clarified); Gate 2 `watch-2` `PASS-WITH-CAVEAT` (`#1032`, `notes/novelty-g2-watch-2.md`, `watch-2` excluded from Gate 3).
