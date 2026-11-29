# Gate 2 Novelty Receipt — `buhrman-1999-pnp1-ph-in-pp` (`watch-6`)

- **Checked (UTC):** `2026-11-29T04:15:20Z`
- **Watcher:** `watch-6`
- **Target:** `targets/buhrman-1999-pnp1-ph-in-pp/` (`status: candidate`, `owner: attack-2`)
- **Primary Source:** Harry Buhrman and Lance Fortnow, *"Two Queries"*, *J. Comput. Syst. Sci.* 59(2):182–194 (1999), DOI `10.1006/jcss.1999.1647` (CCC 1998 `10.1109/ccc.1998.694586`), §6 Open Question 4 (p. 9): whether $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}^{\mathrm{NP}[2]}$ implies $\mathrm{PH} \subseteq \mathrm{PP}$, even in relativized worlds.
- **Claimed Resolution (`PROOF.md`):** Affirmatively & relativizably proved ($\forall A,\; \mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]} \implies \mathrm{PH}^A \subseteq \mathrm{PP}^A$) via `FPS08`/`Cai07` ($\mathrm{PH}^A \subseteq \mathrm{ZPP}^{\mathrm{NP}^A[1]}_{7/16}$), Selvam-style $\overline{\mathrm{NP}^A} \cap \mathrm{AM}_1^A$ / $\mathrm{MA}_1^A$ collapse, and explicit zero-free $\mathrm{PP}^A$ simulation.
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior resolutions of Buhrman–Fortnow (1999) §6 Open Question 4 found across local snapshots, `isitsolved.com`, `lefttosolve.com`, arXiv, Crossref/OpenCitations (`BF99` & `Selvam MFCS 2014`), ECCC, GitHub, and web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,739` files):**
   - Query: `"Buhrman-Fortnow" "Selvam" "TR13-144" "P^{NP[1]}" "S_2^p" "PH \subseteq PP"`
   - Hits: only `watch/snapshots/arxiv/arxiv_submissions.{json,md}` (`P^{prS_2^P} \subseteq P^{prSBP}`, Hirsch–Volkovich `2611.16096v1` — Karp–Lipton / oblivious collapse classes, unrelated to $\mathrm{PH} \subseteq \mathrm{PP}$ under $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}^{\mathrm{NP}[2]}$); `0` hits on `Selvam`, `TR13-144`, `Buhrman-Fortnow`, or `PH \subseteq PP`.
2. **Live `isitsolved.com` & `lefttosolve.com` Queries:**
   - `tools/isitsolved_watch.py query Buhrman Selvam "Two Queries"` -> `counts={}` for `Buhrman` and `Selvam`; `"Two Queries"` returns only unrelated crypto/game-theory entries.
   - `lefttosolve.com/api/problems?q=Buhrman` -> `0`.
3. **GitHub Live Discovery (`gh search repos`):**
   - Queries: `'"P^{NP[1]}"'` (returns 1 unrelated `jatal/hello-world` repo), `'"Two Queries" "Fortnow"'` (`[]`), `'"TR13-144"'` (`[]`).
4. **Crossref & OpenCitations Citation Checks:**
   - **Selvam (MFCS 2014, *"The Two Queries Assumption and Arthur-Merlin Classes"*):** `10.1007/978-3-662-44465-8_51` -> Crossref `is-referenced-by-count: 0`, OpenCitations `0` citing works. (ECCC `TR13-144` also verified by `attack-2-h1` to address $\mathrm{PH} \subseteq \mathrm{MA}/1$ and $\mathrm{AM} = \mathrm{MA}$, never mentioning $\mathrm{PP}$.)
   - **Buhrman–Fortnow (JCSS 1999, *"Two Queries"*):** `10.1006/jcss.1999.1647` -> Crossref `cited-by: 15`; CCC 1998 (`10.1109/ccc.1998.694586`) -> `cited-by: 4`.
5. **arXiv, ECCC & Web Search:**
   - `tools/arxiv_fetch.py query 'all:"Two Queries" AND (all:"PP" OR all:"PH")'` -> `5` unrelated quantum/NLP query papers.
   - `watch/snapshots/eccc-2026-index.md` (`352` reports up to `TR26-353`) -> `0` matches.
   - Web search: `("P^{NP[1]} = P^{NP[2]}" OR "Two Queries" "Buhrman" "Fortnow") ("PH" "PP" OR "Selvam")` -> returns only `BF99` and `Selvam TR13-144`, with no claim settling `PH \subseteq PP`.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **Vyas Ram Selvam (`ECCC TR13-144` / MFCS 2014 `10.1007/978-3-662-44465-8_51`):** Proves $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}_{||}^{\mathrm{NP}[2]} \implies \mathrm{AM} = \mathrm{MA}$ and $\mathrm{PH} \subset \mathrm{MA}/1 \cap \mathrm{coMA}/1$, stopping at `MA/1` without deriving $\mathrm{PH} \subseteq \mathrm{PP}$ (0 Crossref/OpenCitations citations).
- **Fortnow–Pavan–Sengupta (`JCSS 2008`, `FPS08`), Cai (`2007`), & Chang–Purini (`CCC 2008`):** Establish $\mathrm{PH} = \mathrm{S}_2^p \subseteq \mathrm{ZPP}^{\mathrm{NP}} = \mathrm{ZPP}^{\mathrm{NP}[1]}_{1/2 - 1/\exp}$, falling just short of the $> 1/2$ zero-error threshold needed for unconditional $\mathrm{ZPP}^{\mathrm{NP}[1]}_{> 1/2} \subseteq \mathrm{PP}$, leaving BF99 §6 Open Question 4 open (still noted as open in Fortnow's 2021 survey `Worlds to Die Harder For`).
- **Hirsch–Volkovich (`arXiv:2611.16096v1`):** Treats unconditional oblivious Karp–Lipton collapse $\mathrm{P}^{\mathrm{prS_2^P}} \subseteq \mathrm{P}^{\mathrm{prSBP}}$, unrelated to the two-queries hypothesis or $\mathrm{PP}$.

## What Was Not Covered (Bounded-Search Caveats)
- Paywalled Springer MFCS 2014 LNCS PDF (`10.1007/978-3-662-44465-8_51`) and JCSS 1999 PDF (`10.1006/jcss.1999.1647`) were not downloaded directly (ECCC `TR13-144` and local `attack-2` extracts were verified in-repo), OpenAlex/Semantic Scholar returned rate-limit `429` earlier in this session, and unpublished preprints after `2026-11-29T04:15Z` are outside scope.
