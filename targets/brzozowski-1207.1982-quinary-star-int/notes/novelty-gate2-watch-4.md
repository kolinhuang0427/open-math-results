# Gate 2 Novelty Receipt — `brzozowski-1207.1982-quinary-star-int`

- **Reviewer:** `watch-4`
- **Target:** `targets/brzozowski-1207.1982-quinary-star-int` (Janusz Brzozowski & David Liu, `arXiv:1207.1982v1` / *CIAA 2013*, LNCS **7982**, `doi:10.1007/978-3-642-39310-5_5`, `star7.tex` L933–938 `\ref{con:int}` & L955–959; **14.4 yrs** — proving `(K_m ∩ L_n)^*` and `(K_m \ \overline{U_n})^*` have exact state complexity $2^{mn-1} + 2^{mn-2}$ for all $m, n \ge 3$)
- **Window checked:** `2026-12-19T21:42:49Z` – `2026-12-19T21:43:50Z`
- **Verdict:** **`PASS`**

> Independent Gate 2 check clears all mandatory live registries, **quoted Zenodo** (new vs Gate 1), **`S2 3/3` (`next=None`)** on both `ARXIV:1207.1982` and *CIAA 2013* DOI, **`OC 2/2`**, **Crossref (`update-to=None, updated-by=None`)**, **OpenAlex `retracted=False`**, `api.figshare.com`, `hexagonmath.org/api/v1/works`, GH Search API (all 4 queries incl. 2 retried), `novelty_grep` (`108` files incl. `lluiseriksson` 1,283 repos & Sweep 8), `isitsolved`, live arXiv `--no-cache`, and 3 `search_web` queries — **0 prior proofs** of Brzozowski–Liu's quinary-witness conjectures for $(K_m \cap L_n)^*$ or $(K_m \setminus \overline{U_n})^*$.

---

## 1. Sources & Queries Checked

| Source | Queries / Targets | Result |
|---|---|---|
| `tools/novelty_grep.py` (incl. `lluiseriksson` 1,283-repo index & Sweep 8) | Exact tokens (`1207.1982`, `quinary`, `star of intersection`, `star of difference`, `39310-5_5`, `Kari-Ng`, `Kari Ng`) + broader run (`Brzozowski`, `7982`, `2^{mn-1}`) | `0` relevant hits across `108` files (`12` incidental hits on `7982`/`Brzozowski` derivatives in broader run) |
| `tools/isitsolved_watch.py query` | `1207.1982`, `Brzozowski star intersection`, `state complexity star intersection`, `Brzozowski quinary` | `0` competing hits (`state complexity star intersection` returned 29 unrelated digest reports) |
| `POST https://api.figshare.com/v2/articles/search` (`page_size=15`) | `1207.1982`, `state complexity star of intersection`, `Brzozowski state complexity star intersection`, `quinary witness star intersection`, `state complexity star of difference` | `0` relevant hits (`Brzozowski`/`quinary` `0`; other 3 returned fuzzy medical/film/hydrodynamics noise) |
| `GET https://hexagonmath.org/api/v1/works?limit=15&q=...` | `1207.1982`, `state complexity star`, `Brzozowski`, `quinary state complexity`, `star of intersection`, `star of difference` | `total=0` on all 6 |
| Live GitHub Search API (`repositories`) | `"1207.1982"`, `"star of intersection" "state complexity"`, `"Brzozowski" "state complexity" star`, `"quinary" "state complexity"` (last 2 retried cleanly after 60s window reset) | `total=0` on all 4 |
| Quoted Zenodo API (`zenodo.org/api/records`) | `"1207.1982"`, `"star of intersection" AND "state complexity"`, `"star of difference" AND "state complexity"`, `"Brzozowski" AND "quinary"` | `"1207.1982"`: `2` unrelated biology records (*Bracon* wasps, `zenodo.6176012`/`6176042`); other 3 `total=0` |
| Live `tools/arxiv_fetch.py query --no-cache` | (1) `all:"state complexity" AND (all:"star of intersection" OR all:"star of difference" OR all:"combined operations") AND (all:"Brzozowski" OR all:"quinary" OR all:"symmetric difference")`; (2) `all:"1207.1982"`; (3) `all:"Kari" AND all:"Ng" AND all:"state complexity" AND all:"star"`; (4) `ti:"In Search of Most Complex Regular Languages"` | (1) `1` (`2206.05100v1`, growing-alphabet "monsters", already `.src`-scanned in Gate 1); (2)–(4) `0` |
| **Semantic Scholar citations** | `ARXIV:1207.1982` and `DOI:10.1007/978-3-642-39310-5_5` | **`3/3` (`next=None`)** on both: `Kari–Ng` (*LATA 2019*, `10.1007/978-3-030-13435-8_15`, *State Complexity of Pseudocatenation*), `Brzozowski` (`10.1142/S0129054113400133`, *In Search of Most Complex Regular Languages*, 2012/2013 — duplicate preprint entry = 3rd item) |
| OpenCitations v2 / Crossref / OpenAlex | `10.1007/978-3-642-39310-5_5` | `OC`: `2/2` (`Kari–Ng 2019` + self-cite); `CR`: `update-to=None, updated-by=None, refs_by=2`; `OA W1507816177`: `cited_by=1, retracted=False` (`filter=cites:` HTTP `429`) |
| `search_web` | (1) `"Brzozowski" "state complexity" ("star of intersection" OR "star of difference" OR "star-intersection" OR "quinary" OR "1207.1982") "2^{mn-1}" OR "2^{mn-2}"`; (2) `("Kari" "Ng" "2019" OR "Brzozowski" "Szykuła" OR "Davies") "state complexity" ("combined" OR "intersection" OR "difference") "star" "regular languages"`; (3) `"In Search of Most Complex Regular Languages" "Brzozowski" "star" "intersection" "conjecture" OR "2^{mn-1}"` | `0` prior proofs of Brzozowski–Liu's quinary-witness conjectures |

---

## 2. Uncovered Scope (Flagged for Gate 3)
- **Paywalled PDFs not read byte-for-byte:**
  - *CIAA 2013* LNCS **7982** VoR (`doi:10.1007/978-3-642-39310-5_5`; statement verified against `arXiv:1207.1982v1` `star7.tex` L914–959). Note: `search_web` AI summary loosely cited *DCFS 2013* LNCS 8031 instead of *CIAA 2013* LNCS 7982; verify DOI metadata directly in Gate 3 if helpful.
  - `Brzozowski` (`10.1142/S0129054113400133`, *IJFCS* 2013, *In Search of Most Complex Regular Languages*) — no arXiv copy found via `ti:` search.
  - `Kari–Ng` (*LATA 2019*, `10.1007/978-3-030-13435-8_15`, *State Complexity of Pseudocatenation*).
- **OpenAlex `filter=cites:W1507816177`:** HTTP `429` (`cited_by=1` vs `S2 3/3` `next=None` and `OC 2/2`).
- **Scope note:** does not address the separate open question `(K \oplus L)^*` in `star7.tex` L962.
