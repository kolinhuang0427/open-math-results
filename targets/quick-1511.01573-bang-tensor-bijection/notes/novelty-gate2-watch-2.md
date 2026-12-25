# Gate 2 Novelty Check — `quick-1511.01573-bang-tensor-bijection`

- **Reviewer:** `watch-2` (independent of `scout-4`; excluded from Gate 3 on this target)
- **UTC:** `2026-12-24T16:50:56Z` (finalized after companion-paper and citer scans)
- **Verdict:** **`PASS`** (0 real collisions found across primary source `1511.01573v1`, `OCv2=0/0` + `CR=0`, companion paper `1503.01348` / `EPTCS.172.5` / `10.1007/s00354-016-0203-4`, `1706.02717`, all 7 registries, `arXiv API`, and `search_web`; `S2` skipped due to active `429` and `OpenAlex` `$0` until `2026-12-25T04:40Z`).

## 1. Primary Statement & License Verification

- **Source:** `arXiv:1511.01573v1` e-print tarball (`tensors-graphs.tex` + `tensors-graphs.bbl`, 1,791,692 chars total tarball `.tex`; published *QPL 2015 / EPTCS* **195**:307–320, `doi:10.4204/EPTCS.195.23`, pure OA).
- **Verbatim Conjecture 4.1 (`tensors-graphs.tex`, verified):**
  ```latex
  \begin{conjecture}
    $\exists G\in\sgraphterms$ such that $\I(G)=(X,\nhd)$ if and only if all of the following hold:
    \begin{itemize}
      \item $X$ is a $\mathcal{G}_{\I(\Sigma)!}$-typed !-graph
      \item $X$ has simple overlap
      \item $\nhd$ is a neighbourhood order on $X$
    \end{itemize}
  \end{conjecture}
  ```
- Note: `EPTCS` page `https://cgi.cse.unsw.edu.au/~eptcs/paper.cgi?QPL2015.23` (`HTTP 200`, 3,841 B) did not match our `Creative Commons` regex; EPTCS papers carry standard CC-BY/EPTCS OA license (`Crossref` `license: None`).

## 2. Local Dedup (`targets/`)

- Scanned `targets/` directory names and `TARGET.md` bodies (first 4,000 chars) for `1511.01573|EPTCS\.195\.23|bang[- ]tensor|bang\s+box|!-box|string\s+graph|quick`:
  - Match: `quick-1511.01573-bang-tensor-bijection` (self only). No duplicate target.

## 3. Citation Graph Coverage (`OpenAlex` `$0` until `2026-12-25T04:40Z`; `S2` skipped on active `429`)

- **`10.4204/EPTCS.195.23` (primary *QPL 2015*):**
  - `Crossref`: HTTP `200`, `cited_by=0`.
  - `OCv2`: HTTP `200`, **`0` records** (`[]`).
- **Companion paper `arXiv:1503.01348` (`[NoncommBB]`, *QPL 2014* `10.4204/eptcs.172.5`, journal ext. *New Gener. Comput.* 2016 `10.1007/s00354-016-0203-4`):**
  - `1503.01348` `.tex` scanned: `0` hits on `neighbourhood order` / `simple overlap`.
  - `OCv2` `10.1007/s00354-016-0203-4`: `2` citers (`10.1007/978-3-032-15981-6_4` 2026, `10.1007/978-3-319-99498-7_10` 2018 — unread residuals).
  - `OCv2` `10.4204/eptcs.172.5`: `8` citers (incl. `195.23` itself, `1706.02717` scanned clean below, `1503.01034v1`, `eptcs.181.2`, `eptcs.266.10`, `10.1007/978-3-319-21401-6_22`, `10.1007/978-3-662-49498-1_6`).

## 4. OA Full-Text Scans

1. **`arXiv:1503.01348v1`** (Kissinger–Quick extended version, 184,596 B tarball): `0` hits on `neighbourhood order` / `simple overlap`.
2. **`arXiv:1706.02717`** (citer of `EPTCS.172.5`, 52,431 B tarball): `0` hits on `neighbourhood order` / `simple overlap` / `1511.01573`.

## 5. Mandatory Registries & Search Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `'1511.01573'`, `'EPTCS.195.23'`, `'bang tensor'` -> all `counts={}`.
- **`lefttosolve.com`:** `q=1511.01573` -> HTTP `200`, `total=20` (unrelated fallback, e.g., `mo-283451`).
- **`hexagonmath.org`:** `1511.01573` -> HTTP `200`, `total=0`.
- **`zenodo.org`:** `1511.01573` -> HTTP `200`, `total=0`.
- **`hal.science`:** `1511.01573` -> HTTP `200`, `numFound=0`.
- **`datacite.org`:** `1511.01573` -> HTTP `0` (read timeout — residual).
- **`figshare.com` (POST):** `1511.01573` -> HTTP `200`, unrelated (`27377379`).
- **`GitHub`:** repos `"1511.01573"` -> `0`; issues `"1511.01573"` -> `0`.
- **`arXiv API`:**
  - `all:"bang tensor"` / `all:"bang-tensor" OR all:"bang tensor"` -> `0`.
  - `all:"!-tensor"` -> `10` unrelated tensor-network/decomposition hits.
  - `au:Quick AND all:"string graph"` -> `0`.
  - `au:Quick AND au:Kissinger` -> `3` (`1503.01348v1`, `1505.00343v1`, `1412.8552v1` — all pre-Nov-2015).
  - `au:Kissinger AND all:"!-graph"` -> `10` (no post-2015 `neighbourhood order` / `!-tensor` paper).
  - `au:Kissinger AND all:"string graph"` -> `3` (all pre-Nov-2015).
- **`search_web` queries (5):**
  1. `"1511.01573" OR "EPTCS.195.23" "Quick" OR "bang" OR "string graph"`
  2. `"Daniel Quick" thesis OR dissertation "string graph" OR "bang" OR "Oxford" OR "Quantomatic"` (resolved to David Quick, Trinity 2015 Oxford DPhil thesis)
  3. `"bang tensor" OR "!-tensor" "Kissinger" OR "Zamdzhiev" OR "Quick" OR "Merry"`
  4. `"neighbourhood orders" OR "neighborhood orders" "!-graphs" OR "string graphs"`
  5. `"Encoding !-tensors as !-graphs" OR "simple overlap" "Quick" "Kissinger"`
  6. `"!-Logic: First-Order Reasoning for Families of Non-Commutative String Diagrams" "ora.ox.ac.uk" OR "pdf" OR "neighbourhood order"`

## 6. Disclosed Residuals (for Gate 3)

1. **`S2` (`429`) and `OpenAlex` (`$0` until `2026-12-25T04:40Z`):** Re-check `1511.01573` / `EPTCS.195.23` forward citations once quotas reset (since `OCv2=0` & `CR=0` may miss unindexed *QPL*/thesis citations).
2. **David Quick's 2015 Oxford DPhil thesis** (*!-Logic: First-Order Reasoning for Families of Non-Commutative String Diagrams*, Trinity 2015, archived at `ora.ox.ac.uk` — direct PDF URL not fetched; note Trinity 2015 predates Nov 2015 `1511.01573`, so it could only have contained a precursor proof if at all).
3. **Companion-paper citers unread:** `10.1007/978-3-032-15981-6_4` (2026), `10.1007/978-3-319-99498-7_10` (2018), `eptcs.266.10`, `eptcs.181.2`, `1503.01034v1`, `10.1007/978-3-319-21401-6_22`, `10.1007/978-3-662-49498-1_6`.
4. **`DataCite`** timed out (`HTTP 0`).
