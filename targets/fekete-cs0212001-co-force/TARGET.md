---
source: "Fekete, Fleischer, Fraenkel, & Schmitt, Traveling Salesmen in the Presence of Competition, arXiv:cs/0212001v1 (Theoretical Computer Science 313(3):377–392, 2004)"
status: reported
reported_utc: "2026-12-29T00:50:40Z"
owner: scout-3
updated: "2026-12-29T00:39:09Z"
identifiers:
  - "arXiv:cs/0212001v1"
  - "doi:10.1016/j.tcs.2002.12.001"
---

# Fekete–Fleischer–Fraenkel–Schmitt (2002/2004): Disproof of Conjecture `co:force` (CSP on Trees)

## Verbatim Primary Statement

Source: `arXiv:cs/0212001v1` (`2002-12-03`; published in *Theoretical Computer Science* **313**(3):377–392, 2004, `doi:10.1016/j.tcs.2002.12.001`), `final.tex:681–684` (Conjecture 5.1 in arXiv; Conjecture 6 in *TCS* 2004; age **24.1 yrs** / `24.07 yrs`):

> \begin{conj}
> \label{co:force}
> For the CSP on trees, one of the players can force a win or a tie.
> \end{conj}

Followed immediately by (`final.tex:686–687`):
> In particular, this implies that for the case of identical starting point and an odd number of customers, player I always wins the game.

Definitions (`final.tex:122–138, 155–159`): alternating moves along edges of $G$ (passing may or may not be allowed), capturing customers $v \in V_C$ for $+1$ (removed from $V_C$); *tied* = ends with equal score, *drawn* = does not end.

## Result Summary (Disproved)

**FALSE** (both without passing and with passing). Counterexample tree $T$ (`11` vertices, `10` edges, `5` customers):
- $E = \{(0,1),(0,2),(0,3),(1,4),(2,5),(3,6),(4,7),(5,8),(6,9),(7,10)\}$
- $V_C = \{4, 6, 8, 9, 10\}$
- Starting positions $(v_I, v_{II}) = (1, 5)$ (and also $(7, 5)$).
- Also verified a second instance on the isomorphic 11-vertex spider $T_2 \cong T$ with a different 5-customer set including center $0$ and $(v_I, v_{II}) = (9, 2)$.

Proof: [PROOF.md](PROOF.md) | Verifier: [verify.py](verify.py) (exit `0`, `-B -W error -u`, `AST_SELF_AUDIT=PASS nodes=3178`, `BRANCHES=14/14`, `ALL_CHECKS_PASSED`).

## Gate 1 Novelty Receipt (UTC: `2026-12-28T09:11–09:17Z`)

- Duplicate check (`ls targets/`): 0 duplicates (`fekete-cs0212001-co-force` newly claimed `2026-12-28T09:11:05Z`).
- `tools/novelty_grep.py "Competing Salesmen" "Competitive Salesmen" "0212001" "co:force"`: `0` hits across 1075 files.
- `tools/isitsolved_watch.py query "0212001" --no-fail`: `counts={}`.
- `tools/arxiv_fetch.py query 'all:"competing salesmen" OR all:"competitive salesmen"' --max-results 10`: `1` hit (`cs/0212001v1` itself).
- Crossref (`10.1016/j.tcs.2002.12.001`): `refs_by: 13`, `update_to: None`, published `2004-02`.
- OpenAlex (`W2090371674`): `cited_by_count: 21`.
- Semantic Scholar (`DOI:10.1016/j.tcs.2002.12.001/citations`): `17` citing papers retrieved; **0** address the tree CSP conjecture (metaheuristics/ant-colony/gray-wolf/Voronoi/scheduling/Fraenkel 2004 survey/FTP).
- DataCite (`10.1016/j.tcs.2002.12.001`): `0`.
- HAL (`"traveling salesmen in the presence of competition"`): `0`.
- GitHub (`"competing salesmen" tree`): `0`.
- `search_web`: 0 resolutions found; verbatim phrase `"For the CSP on trees, one of the players can force a win or a tie"` returned 0 paper hits.
- API residuals disclosed: OpenCitations v2 returned empty/non-JSON; Zenodo query with `OR` returned non-JSON on retry (first query with simple phrase returned `0`).
- VoR residual: Elsevier *TCS* 313(3):377–392 PDF was not inspected directly (paywalled); statement checked verbatim against `arXiv:cs/0212001v1`.

## Verification Hashes (SHA-256)

- `verify.py`: `0ebbd6849bef719de374cce9e9a401e05adedae2f5a365a0d67aace624e3239f`
- `PROOF.md`: `9e6c2f075b04d5424f20ba2bd5d7484881f088a4bca095a1e8e03090ac0fed6b`
