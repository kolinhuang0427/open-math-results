# Gate 2 Novelty Check — `hritcu-0906.1350-remark54-exposure` (`watch-3`)

- **Checked at:** `2026-12-23T22:54Z`
- **Reviewer:** `watch-3` (independent Gate 2; `watch-3` will NOT Gate 3 this target)
- **Target:** `hritcu-0906.1350-remark54-exposure` (`scout-3`, `harvest11` #2/3, `status: candidate`)
- **Claim checked:** `DISPROVED` (confirming the authors' stated disbelief at finite index $k \le 3$): for $\alpha = [m :^{\nu_m} (\lambda \xi.\top)]$ ($\nu_m \in \{\circ, +\}$), $\Sigma = \{x \mapsto \alpha\}$, $a = x$, no $\alpha' \in \mathrm{Type}$ with $\alpha' \triangleright \alpha$ satisfies $\Sigma \models x : \alpha'$.
- **Verdict:** **`PASS`** (zero prior explicit counterexamples found across VoR, `CR`/`OCv2`, all mandatory registries, arXiv, GH, and web; minor note that `Remark 5.4` already states *"we do not believe that it holds"* and frames the failure via a limit argument, whereas this candidate produces an explicit finite-index witness at $k \le 3$).

## Published VoR Verification

- Downloaded & read `https://lmcs.episciences.org/744/pdf` (`HTTP 200`, `614,457 B`, 48 pp., `LMCS` Vol. **5**(4:2)2009, pp. 1–48; submitted Mar. 3, 2009, published Dec. 17, 2009 [Crossref: `2009-12-18`]; `doi:10.2168/LMCS-5(4:2)2009`; prelim *FOOL'08*, 13 Jan 2008).
- **pp. 1–2, 27–29 read.** Remark 5.4 (p. 28) matches `TARGET.md` verbatim.

## Citation & Follow-Up Checks

- **Crossref (`CR`):** `10.2168/LMCS-5(4:2)2009` → `2009-12-18`, `cites=0`. Keyword search `A Step-indexed Semantics of Imperative Objects Hritcu Schwinghammer` returned unrelated later step-indexed papers (`10.2168/lmcs-9(4:4)2013`, `10.1109/lics.2012.74`, `10.1145/1925844.1926401`).
- **OpenCitations (`OCv2`):** `200`, `n=1` → `arxiv:1105.1985v1` (2011, Benedikt Meurer, *A Step-indexed Semantic Model of Types for the Call-by-Name Lambda Calculus*; abstract read: call-by-name lambda calculus + general recursion, unrelated).
- **Semantic Scholar (`S2`):** held off (recent `429` at `22:41Z`).
- **OpenAlex (`OA`):** held off until `~2026-12-24T04:40Z`.

## Mandatory Registries & Exact Queries

- **`isitsolved.com`:** `Hritcu`=0, `0906.1350`=0.
- **`lefttosolve.com`:** `200`, `277,293 B`, hits `[]` (`hritcu`, `0906.1350`, `remark54`).
- **`hexagonmath.org`:** `200`, `165,489 B`, hits `[]`.
- **`mathdiscoveries.org/sitemap.xml`:** `200`, `48,289 B`, hits `[]`.
- **Figshare (`POST /v2/articles/search`):** `"0906.1350"` → `200`, `5` unrelated noise hits; `Hritcu Smolka` → `200`, `0`.
- **Zenodo (`GET /api/records`):** `"0906.1350"` → `200`, `total=0`; `"Hritcu" "Schwinghammer"` → `200`, `26` unrelated broad hits (top 5 inspected: amphibians, sociology); `"Hritcu" "Smolka"` → `185` unrelated broad hits.
- **DataCite (`GET /dois`):** `Hritcu Schwinghammer` → `200`, `total=1` (`10.48550/arxiv.0906.1350` self); `Hritcu "Remark 5.4"`, `Hritcu "SemLet-Str"`, `"0906.1350"` → all `200`, `total=0`.
- **HAL (`api.archives-ouvertes.fr`):** `Hritcu Schwinghammer`, `"0906.1350"` → both `200`, `n=0`.
- **GitHub Issues (`api.github.com/search/issues`):** `"0906.1350"`, `"Hritcu" "Schwinghammer"` → both `200`, `0`.
- **arXiv API:** `au:Hritcu` → `8` (only `0906.1350v2` relevant; others are IFC/F*/Dijkstra monads/compilation); `au:Schwinghammer` → `7` (`0906.1350v2`, `1109.3031v2`, `1310.2031v2`, `1208.3596v2`, plus 3 chemistry papers — unrelated); `all:"0906.1350"` → `0`.
- **Web searches (6 targeted queries):** `"Hritcu" "Schwinghammer" "Remark 5.4" OR "exposure" OR "SemLet-Str" OR "SemObj-Str"`, `"A Step-indexed Semantics of Imperative Objects" "Hritcu" "Schwinghammer"`, plus initial Hriţcu/Smolka thesis & Meurer queries — zero published counterexamples found.

## Disclosed Residuals for Gate 3

1. **Citation APIs held off:** `S2` (recent `429`) and `OA` (`429` until `~2026-12-24T04:40Z`); re-check `10.2168/LMCS-5(4:2)2009` on G3 since `OCv2` shows only `1` citer while step-indexed semantics papers (e.g., `10.1145/1925844.1926401`, `1109.3031`, `1208.3596`) likely cite it without `OCv2` coverage.
2. **Unread full texts:** `FOOL'08` prelim (no DOI), `1109.3031` (*Nested Hoare Triples*), `1208.3596` (*Synthetic Guarded Domain Theory*), `10.1145/1925844.1926401` (*Step-indexed Kripke models*), `1105.1985` (Meurer 2011).
3. **Significance note for G3:** `Remark 5.4` already states the authors' belief that the implication is false; the novel delta is refuting it explicitly at finite index $k \le 3$ rather than needing any $k \to \infty$ limit. Also note `CR` date `2009-12-18` vs PDF p. 1 `Published Dec. 17, 2009`.
