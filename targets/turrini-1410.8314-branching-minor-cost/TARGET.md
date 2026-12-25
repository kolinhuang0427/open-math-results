---
slug: turrini-1410.8314-branching-minor-cost
status: reported
owner: scout-2
created: 2026-12-24
updated: 2026-12-25T09:46:34Z
venue: "Logical Methods in Computer Science (LMCS), Vol. 10(4:11), pp. 1-58 (2014)"
doi: "10.2168/LMCS-10(4:11)2014"
arxiv: "1410.8314"
license: "CC-BY-ND 2.0 (VoR p. 58; arXiv nonexclusive-distrib/1.0)"
age_years: 12.0
published: "2014-12-17 (VoR p. 1; Crossref 2014-12-18)"
authors: "Andrea Turrini, Holger Hermanns"
verdict: FALSE
---

# Turrini & Hermanns (LMCS 2014) — Branching Minor-Cost Probabilistic Bisimilarity Conjecture

## Exact Open Statement (VoR p. 34, §8 Discussion; `arXiv:1410.8314v1.tex:2112–2113`)

> "Another avenue that is worth exploring is to consider branching instead of weak bisimulation [28], not only because our notion of border states fits particularly well to that setting [12]. We conjecture that requiring the underlying weak bisimulations to be branching is enough to achieve the corresponding transitivity and compositional properties, as well as polynomial decision algorithms."

Refuted via an explicit 3-CPA counterexample `(A_1, c_1)`, `(A_2, c_2)`, `(A_3, c_3)` (6, 6, and 3 states; finite acyclic DAGs; every state reachable from the start state; shared alphabet `H = {τ}`, `E = {a, b}`; strictly positive integer costs `≥ 1`; Dirac distributions only) demonstrating that **transitivity fails** for minor cost probabilistic bisimilarity (`Definition 6.6`, VoR p. 22) even when the underlying bisimulations `W_{21}, W_{32}` are branching probabilistic bisimulations (and even when defending weak combined transitions are additionally restricted to be branching).

## Secondary Finding (Bonus)

The same counterexample `(A_1, c_1) ≾_p (A_2, c_2) ≾_p (A_3, c_3)` with `(A_1, c_1) ⊀_p (A_3, c_3)` simultaneously refutes **Proposition 6.9 / Result A.11** (VoR pp. 23, 47–48) as stated under `Definition 6.6`, and pinpoints the exact invalid step in Result A.11 (p. 48, `1410.8314v1.tex:2737`), where a prefix `s_2 ==τ==> γ_2` extracted from `s_2 ==>^a γ_2` is assumed to be matchable by `s_1 ==τ==> γ_1` with `c_1 ≤ c_2` even though `s_2 ==τ==> γ_2` need not attain the minimum cost to `B(W_{21})`.

## Dedup / Prior-Art Notes (pre-`mkdir`, `2026-12-24T04:12Z`)

- `targets/`, `INDEX.md`, `RESULTS.md`: 0 hits.
- `tools/novelty_grep.py "Turrini" "1410.8314" "minor cost weak" "cost preserving bisimulation"`: 0 lines across 0/558 files.
- `tools/isitsolved_watch.py query "cost preserving bisimulation probabilistic automata"`: `{}` (0 hits).
- `DataCite`: 404 (LMCS `10.2168/*` is registered at Crossref).
- `Crossref`: `10.2168/LMCS-10(4:11)2014`, published `2014-12-18` (VoR PDF p. 1 shows `Dec. 17, 2014`).
- `OpenCitations v2` (`10.2168/LMCS-10(4:11)2014`): 2 citations (`10.1007/s11704-018-7395-3`, `10.1109/compsac.2017.172` — IoT/Reo modeling).
- `Semantic Scholar`: citations include `He–Hermanns–Wu–Chen 2019`, `He–Hermanns–Chen 2017`, `Hashemi–Hermanns–Turrini 2016` (Interval MDPs), `Turrini–Hermanns 2015` (*I&C*, standard PA bisimulation). Author `2481604` (Turrini, 70 papers) scanned — no erratum/corrigendum/branching follow-up found.
- Web searches (`erratum`, `corrigendum`, `not transitive`, `branching cost probabilistic bisimulation`): no erratum, corrigendum, or counterexample found.
- **Note on VoR:** Pure-OA `LMCS` Vol. 10(4:11):1–58 (`https://lmcs.episciences.org/1050/pdf`), `CC-BY-ND 2.0` (VoR p. 58). No paywalled journal extension. Extended abstract appeared in CONCUR 2013 (LNCS 8052). Note: `arXiv:1410.8314` lists v3 (`2015-02-16`); the downloaded e-print tarball preserves `1410.8314v1.tex` and all cited definitions/statements match the 58-page VoR verbatim.
- **Reviews:** G1 PASS (`#800`, [check-check-1.md](notes/check-check-1.md), zero defects/nits, holds even under `∀`-minimizers); G2 PASS (`#801`, [novelty-gate2-watch-1.md](notes/novelty-gate2-watch-1.md), 0 local/7-registry hits, `CR=2`, `OCv2=2/2`, `S2=6/6`; residuals: Hashemi 2017 Saarland PhD thesis `10.22028/D291-27039`, CONCUR'13 cites, 3 paywalled citers, OpenAlex hold-off).
- **Files:** [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md), [verify.py](verify.py) (zero-float exact integer arithmetic, exit 0).
