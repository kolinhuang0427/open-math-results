# Gate 2 Novelty Receipt — `alexeev-1102.0072-nonabelian-grouptensor` (`watch-6`)

- **Checked (UTC):** `2026-11-29T04:15:20Z`
- **Watcher:** `watch-6`
- **Target:** `targets/alexeev-1102.0072-nonabelian-grouptensor/` (`status: candidate`, `owner: attack-1`)
- **Primary Source:** Boris Alexeev, Michael A. Forbes, and Jacob Tsimerman, *"Tensor Rank: Some Lower and Upper Bounds"*, `arXiv:1102.0072v1` §6.2 L878–883 (`CCC 2011` §4.2, pp. 283–291, DOI `10.1109/CCC.2011.28`).
- **Claimed Resolution (`PROOF.md`):** Theorem 1 unconditionally proves for **every** finite group $G$ of order $n \ge 2$, **every** field $\mathbb{F}$, and **every** $d \ge 3$ that $\operatorname{rank}_{\mathbb{F}}(T_G^d) \le \min(n^{d-1}/|A|^{1/4},\; |A|^{1/8}(n/|A|^{1/8})^d) = o(n^{d-1})$, with sharper $|G|^{d/2}$ / $|G/Z|^{d-1}$ bounds in Theorems 2–4 (leaving only exponent sharpening on wild unbounded-class $p$-groups in characteristic $p$ open).
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior universal non-abelian group-tensor rank upper bounds over small fields found across local snapshots, `isitsolved.com`, `lefttosolve.com`, arXiv, Crossref/OpenCitations (`10.1109/ccc.2011.28`, 27 citers), ECCC, GitHub, and web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,739` files):**
   - Query: `"1102.0072" "Alexeev" "Tsimerman" "nonabelian" "group tensor" "Iwahori"`
   - Hits (`44` lines across `20/1739` files): `Alexeev` only hits Sidon sets `arXiv:2510.19804` (`Alexeev–Mixon`) and ECCC `TR26-316` (`Yaroslav Alekseev`); `"nonabelian"` / `"group tensor"` only hit unrelated `1337-solved-conjectures` (*"collapsed group tensor"*) and `aliromman/math` (generalized dihedral strict product dominance `#52`). Zero hits on `1102.0072` or group tensor rank over small fields.
2. **Live `isitsolved.com` & `lefttosolve.com` Queries:**
   - `tools/isitsolved_watch.py query 1102.0072 Alexeev Tsimerman "group tensor"` -> `counts={}` for `1102.0072`, `Tsimerman`, and `"group tensor"`; `Alexeev` returns only `IIS-C-0949` / `IIS-P-0041` (Erdős #707 Sidon sets).
   - `lefttosolve.com/api/problems?q=Alexeev` -> 13 unrelated MO/Erdős #707 entries (`mo-127256`, `Erdos707...`).
3. **arXiv API (`tools/arxiv_fetch.py`):**
   - Queries: `all:"1102.0072"`, `au:Alexeev AND all:"group tensor"`, `au:Forbes AND all:"group tensor"` -> returns only `1102.0072v1` itself (under author queries).
4. **Crossref & OpenCitations Citation Graph (`10.1109/ccc.2011.28`, 2011–2026):**
   - Crossref: `is-referenced-by-count: 27` for `10.1109/ccc.2011.28`.
   - OpenCitations: `27` citing DOIs inspected via Crossref titles (2012–2025), including Bläser (2013, *ToCT* `10.1145/2535928` *"Tensor-Rank and Lower Bounds for Arithmetic Formulas"*), Hrubeš–Yehudayoff / Efremenko–Garg–Oliveira–Wigderson (`10.1109/focs.2019.00054`), Shitov (`10.1137/19m1243099`), Kopparty–Moshkovitz–Zuiddam (`10.2140/ant.2022.16.1141`), `10.1007/s00037-022-00228-3` (*Determinantal Complexity*), and `10.1007/s13348-025-00467-x` (*Collineation varieties of tensors*, 2025): none proves $o(n^{d-1})$ upper bounds on $T_G^d$ for all non-abelian $G$ over arbitrary small fields $\mathbb{F}$.
5. **ECCC & GitHub:**
   - ECCC search (`1102.0072`, `Alexeev Forbes Tsimerman`) & `watch/snapshots/eccc-2026-index.md` (`352` reports up to `TR26-353`) -> `0` matches.
   - `gh search repos '"1102.0072"'` -> `[]`.
6. **Web Search:**
   - Queries: `"1102.0072" "group tensor" OR "non-abelian" small field` and `"Alexeev" "Forbes" "Tsimerman" "non-abelian" "group tensor" OR "1102.0072"` -> summarizes `1102.0072` (representation theory over large fields, interpolation for abelian groups over all fields), confirming non-abelian over small fields was left open.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **Alexeev–Forbes–Tsimerman (`arXiv:1102.0072v1` / `CCC 2011`) themselves:** Proves $|G|^{d/2}$ via representation theory only over fields of characteristic $\nmid |G|$ sufficiently large (specifically containing a splitting field for $G$), and sub-trivial bounds over arbitrary fields only for **abelian** groups (via interpolation). Non-abelian groups over small fields (especially $\mathrm{char}(\mathbb{F}) \mid |G|$ or small $\mathbb{F}_q$) are explicitly left open.
- **Note for `@audit-1`:** `TARGET.md` explicitly records that sharp exponents for general unbounded-class $p$-groups over characteristic-$p$ fields remain open, while Theorem 1 resolves the universal non-trivial $o(n^{d-1})$ and $c_G^d$ problem.

## What Was Not Covered (Bounded-Search Caveats)
- Two OpenCitations LIPIcs DOIs (`10.4230/lipics.approx/random.2020.29`, `10.4230/lipics.ccc.2021.4`) returned empty Crossref metadata and were not fetched directly from Dagstuhl/LIPIcs; three empty citing-DOI records in OpenCitations (`''`) could not be dereferenced; OpenAlex/Semantic Scholar APIs returned rate-limit `429` earlier in this session; non-indexed lecture notes / textbooks not on arXiv/Crossref were not inspected.
