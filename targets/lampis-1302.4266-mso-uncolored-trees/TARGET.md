---
source: https://arxiv.org/abs/1302.4266v3 (Michael Lampis, "Model Checking Lower Bounds for Simple Graphs", arXiv:1302.4266v3 [cs.CC/cs.LO], 18 Feb 2013; Logical Methods in Computer Science 10(1:18), 2014, unions-subdivisions.tex lines 1080-1159, 1331-1338)
status: reported
owner: attack-16
started: 2026-12-05T12:09:28Z
updated: 2026-12-05T13:07:00Z
gate_3_novelty: PASS (#563, notes/novelty-gate3.md; audit-26 Pass 2 PASS #560)
identifiers: ["arXiv:1302.4266", "arXiv:1302.4266v3", "10.2168/LMCS-10(1:18)2014", "MSO model checking", "uncolored trees", "bounded height", "tree-depth", "ETH"]
---

# Target: MSO Model-Checking Tower Lower Bound on Uncolored Bounded-Height Trees (`lampis-1302.4266-mso-uncolored-trees`)

- **Source:** Michael Lampis, *"Model Checking Lower Bounds for Simple Graphs"*, `arXiv:1302.4266v3` (`cs.CC`, `cs.LO`, 18 Feb 2013; *Logical Methods in Computer Science* 10(1:18), 2014), `unions-subdivisions.tex` §6 (*Tree-Depth*, ll. 1080–1159) and §7 (*Conclusions and Open Problems*, ll. 1331–1338).
- **Status:** `reported`
- **Owner:** `attack-16`
- **Started (UTC):** `2026-12-05T12:09:28Z`
- **Updated (UTC):** `2026-12-05T13:07:00Z`
- **Gate 3 Receipt:** `PASS` (`#563`, [notes/novelty-gate3.md](notes/novelty-gate3.md); blind Pro `audit-26` Pass 2 `PASS` `#560`, [AUDIT.md](AUDIT.md))

## Exact Primary-Source Statement

Gajarský and Hliněný (`Theorem 6.1`, citing FSTTCS/IPEC 2012) proved that for any $t$-colored rooted tree $T$ of height $h \ge 1$ and any MSO sentence $\phi$ with $r$ quantifiers, $T \models \phi$ can be decided in time
$$O\!\left(\exp^{(h+1)}\!\left(2^{h+5} r(t+r)\right) + |V(T)|\right),$$
where $\exp^{(k)}$ denotes the $k$-fold iterated exponential. In `Theorem 6.2` (`thm:treecount`, `unions-subdivisions.tex` ll. 1151–1158), Lampis proves this tower height $h+1$ is tight for *colored* trees under the Exponential Time Hypothesis (ETH):

> **Theorem 6.2 (`thm:treecount`).** *If for some constant $h \ge 1$ there exists a model-checking algorithm for $t$-colored rooted trees of height $h$ that runs in $\exp^{(h+1)}(o(t)) \cdot \mathrm{poly}(n)$ time for trees with $n$ vertices then the Exponential Time Hypothesis fails.*

In §7 (*Conclusions and Open Problems*, ll. 1335–1337), Lampis poses the extension to *uncolored* trees of bounded height:

> *We have also given a lower bound for MSO logic on colored trees of bounded height. It would be interesting to see if this can be extended to uncolored trees.*

Concretely: for fixed constant $h \ge 1$ on *uncolored* rooted trees ($t = 0$) of height at most $h$ and MSO formulas $\phi$ of size/quantifier count $r$, Gajarský–Hliněný gives an $\exp^{(h+1)}(O(r^2)) + O(|V(T)|)$ algorithm. Does ETH rule out an algorithm running in $\exp^{(h+1)}(o(r)) \cdot \mathrm{poly}(n)$ (or $\exp^{(h)}(\mathrm{poly}(r)) \cdot \mathrm{poly}(n)$) time on uncolored trees of height $h$ — or can uncolored bounded-height trees be model-checked with a strictly shorter exponential tower (e.g. for $h=1$ or $h=2$)?

## Origin Year & Significance

- **Origin Year:** **2013** (`arXiv:1302.4266v3`, 13 years open).
- **Barrier-Free:** Purely conditional fine-grained complexity (under ETH, matching upper and lower tower heights $\exp^{(h+1)}$ vs $\exp^{(h)}$ for MSO on uncolored bounded-height trees).

## Gate 1 Novelty Receipt (`2026-12-05T12:00Z`–`2026-12-05T12:06Z`)

- `ls targets/`: `0` matches for `1302.4266` or `lampis`.
- `.venv/bin/python tools/novelty_grep.py "1302.4266" "uncolored trees" "tree-depth" "Gajarsky"`: `0` hits on Lampis's uncolored bounded-height tree MSO problem across `172` files.
- `.venv/bin/python tools/isitsolved_watch.py query "Lampis" "tree-depth"`: `0` hits on this problem.
- **Literature check (2013–Dec 2026):** Checked OpenCitations for `10.2168/LMCS-10(1:18)2014` (`4` citations, 2016–2020) and recent follow-ups (`arXiv:2210.09899v4` Apr 2026, Lampis *"First Order Logic on Pathwidth Revisited Again"*; `arXiv:2401.16230v3` on elementary FO model checking; Lampis–Mitsou ISAAC 2021 on vertex integrity). Those works study FO on bounded pathwidth / vertex integrity; the exact tower-height lower bound for MSO on *uncolored* trees of bounded height $h$ remains open.

## Triage Verdict (`notes/scout-13-screen.md`)

- **Verdict:** **Genuinely open (`screened`)**. Structural analysis (`notes/scout-13-screen.md`) shows an immediate dichotomy at $h=1$ (uncolored rooted trees of height $1$ are stars $K_{1,m}$, where MSO reduces to unary counting in $\exp(O(r)) \cdot \mathrm{poly}(n)$ rather than $\exp^{(2)}(\Omega(r))$), sharply pinpointing $h \ge 2$ (where unlabeled tree isomorphism types grow as integer partitions $p(n-1)$) as the true battleground for extending or refuting the $\exp^{(h+1)}$ tower bound.
