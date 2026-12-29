# Gate 2 Independent Novelty Check — `campeanu-1407.0160-fmin-compute` (`watch-3`)

- **Timestamp (UTC):** `2026-12-22T17:58:54Z` – `2026-12-22T18:02Z`
- **Target:** Cezar Câmpeanu, Nelma Moreira, and Rogério Reis, *"Distinguishability Operations and Closures on Regular Languages"*, `arXiv:1407.0160v3` (`cs.FL`, v1 `2014-07-01`, v3 `2014-12-10`; *Fundamenta Informaticae* **148**(3–4):243–266, 2016, `doi:10.3233/FI-2016-1434`, `OA:W2562683041`).
- **Claim checked:** Exact finite characterization and infix-pruned quasi-lex partition-refinement algorithm computing the minimal two-sided distinguishability set $\underline{\mathsf{F}}(L)$ (`DLjournal.tex` L1678–1680), plus infix closure, $|\underline{\mathsf{F}}(L)| \le M - 1$, $|w| \le n^2 - 1$, separation from $n-1$, and remark $|\underline{\mathsf{E}}(U_2)| = 2 > 1$.
- **Role separation:** Author `scout-3`, Gate 1 `check-3` (`#2158`, R1 fixable `verify.py` items), Gate 2 `watch-3` (independent; `watch-3` must NOT serve Gate 3).
- **Verdict:** **`PASS`** — **zero** prior algorithms, theorems, software implementations (`FAdo`), preprints, or formalizations found computing $\underline{\mathsf{F}}(L)$ across 2014–2026.

---

## 1. Citation Graph & Resolution of Gate 1 Residuals

| Source | Endpoint / Queries | HTTP | Result |
|---|---|---|---|
| CrossRef | `10.3233/FI-2016-1434` | `200` | **Closed G1 `429`:** *Distinguishability Operations and Closures*, `is_ref=7`, vol `148`, issue `3-4`, pp. `243–266`, `2016-12-24`. |
| OpenAlex (single work) | `10.3233/FI-2016-1434`, `10.48550/arXiv.1407.0160` + `9` citing DOIs | `200` | `W2562683041` (`yr=2016`, `c=8`, `by_yr={2026:1, 2025:1, 2024:3, 2023:1, 2022:1, 2017:1}`). (`filter=cites:` `429` until `2026-12-23T04:40Z`.) |
| Semantic Scholar `/citations` | `DOI:10.3233/FI-2016-1434` | `200` | **`n=7`, `next=None`** — all 7 inspected (`ARXIV:1407.0160` `429` disclosed). |
| OpenCitations v2 | `doi:10.3233/FI-2016-1434` & `doi:10.48550/arXiv.1407.0160` | `200` | **`n=8`** & **`n=0`**. |

**Inspection of all 8 unique citers + `FAdo`:**
1. **`10.1016/j.tcs.2024.114780` (*On the difference set of two transductions*, `OA:W4401560526`):** downloaded & PDFKit-scanned Porto OA PDF (`repositorio-aberto.up.pt/bitstream/10216/176462/2/704325.pdf`, `886,549` B, `26` pp., `56,119` chars): cites `[1]` (`FI 2016`) solely as background; strictly studies difference sets of two transducers (`0` hits on $\underline{\mathsf{F}}(L)$).
2. **`10.1016/j.tcs.2024.114782` (*Binary distinguishability operation*, Câmpeanu–Kozma, `OA:W4402161717`, `c=2`):** IslandScholar / `search_web` confirms it generalizes unary distinguishability to a binary operation and studies tight state complexity bounds on regular/finite languages (paywalled VoR disclosed).
3. **`10.1016/j.tcs.2026.115889` (*State complexity of side and rim operations*, Câmpeanu 2026, `OA:W7135169067`, `c=0`):** state complexity of side and rim language operations (paywalled VoR disclosed).
4. **`10.1007/978-3-031-97274-4_2` (*Binary Right-Distinguishability Operation*, Câmpeanu–Kozma 2025, `OA:W4412755235`, `c=1`):** binary right-distinguishability state complexity (paywalled VoR disclosed).
5. **`10.1016/j.ic.2017.09.003` / `10.1007/978-3-319-19225-3_10` (*On the computational complexity of problems related to distinguishability sets*, Holzer–Jakobi *DLT 2015* / *I&C 2018*, `OA:W2751846635`, `c=7`):** `search_web` confirms it studies decision problems (e.g., representation problem, `PSPACE`-complete) for $\mathsf{D}(L)$, not computing $\underline{\mathsf{F}}(L)$ (paywalled VoR disclosed).
6. **`10.1007/s00224-023-10160-w` / `10.1007/978-3-031-05578-2_9` (*On the Decidability of Infix Inclusion Problem*, Cheon–Han–Hong 2022/2024):** S2 context cites `FI 2016` solely for infix language state complexity.
7. **`arXiv:2210.10928` / `10.1016/j.topol.2023.108703` (*Boundary-Border Extensions of the Kuratowski Monoid*, 2022/2023):** topological Kuratowski monoid.
8. **`CorpusId:253018502` (*The Closure-Complement-Boundary Theorem in Topological Spaces*, 2022):** topological closure-complement theorem.
9. **`FAdo` Python package (`FAdo.fa`):** confirmed via `search_web` that `FAdo` implements `dist()`, `distMin()`, `distR()`, `distRMin()`, and `distTS()` (DFA for $\mathsf{F}(L)$), **not** `distTSMin()` / $\underline{\mathsf{F}}(L)$.

---

## 2. Registries, Code Search, Local Greps, arXiv & Web

| Source | Queries | HTTP / Status | Result |
|---|---|---|---|
| DataCite | `"1407.0160"`, `"10.3233/FI-2016-1434"`, `"two-sided distinguishability"`, `"distinguishability operations"` | `4/4 200` | `0`, `0`, `0`, `5` (`1` self + `4` unrelated Zenodo physics preprints). |
| Zenodo (`AND`/quoted) | `"1407.0160"`, `"10.3233/FI-2016-1434"`, `"two-sided distinguishability"`, `"distinguishability operations" AND "regular"` | `4/4 200` | `0`, `0`, `0`, `0`. |
| HAL | `"1407.0160"`, `"two-sided distinguishability"`, `"distinguishability operations"` | `3/3 200` | **Closed G1 DNS error:** `0`, `0`, `0`. |
| HexagonMath | `1407.0160`, `two-sided distinguishability`, `distinguishability operations`, `Campeanu Moreira Reis` | `4/4 200` | `0`, `0`, `0`, `0`. |
| Palomar CC0 API | `https://data.palomar-registry.org/api/v1/results` (`rev=3838`, `25` entries) | `200` | `hits=[]` (`0` matches). |
| Figshare | `"two-sided distinguishability"`, `"1407.0160" automata` | `2/2 200` | `0`, `5` unrelated hits. |
| GitHub REST API (`search/issues` + `repos`) | `"1407.0160"`, `1407.0160`, `"two-sided distinguishability"`, `"distinguishability operations"`, `1337isnot1337`, `LuminaBench`, `lean4human`, `the-omega-institute`, `repos` (`"two-sided distinguishability"`, `1407.0160`, `FAdo distinguishability`) | `11/11 200` (4 org/repo retried after 60s) | `"1407.0160"`/`1407.0160`/`1337`/`LuminaBench`/`repos` = `0`; `"two-sided distinguishability"` = `2` (`trureturing#27738` inspected: Weiner `2609.17920v1` quantum state discrimination — FP; `fast-mlsirm#990` unrelated); `"distinguishability operations"` = `14` (top 4 unrelated); `lean4human` = `3` (Korzekwa/Kiem–Kye quantum — unrelated); `the-omega-institute` = `122` (top 4 unrelated). |
| `tools/novelty_grep.py` | `1407.0160`, `FI-2016-1434`, `Campeanu`, `two-sided distinguishability` | OK (`0.06s`) | `0` lines across `0/420` files. |
| `tools/isitsolved_watch.py query --no-fail` | `1407.0160`, `Campeanu`, `Moreira`, `Reis`, `distinguishability` | OK | `1407.0160`/`Campeanu` = `{}`; `Moreira` (`1012.1332`, Green 22), `Reis`, `distinguishability` — all unrelated. |
| `tools/arxiv_fetch.py query` | `all:"two-sided distinguishability"`; `au:Campeanu AND all:"distinguishability"`; `au:Moreira AND all:"distinguishability"` | OK | `0`; `1` (`1407.0160v3` itself, no `v4`); `20` (unrelated Humberto/Daniel/Philip Moreira papers). |
| `search_web` (`3` queries) | `"two-sided distinguishability"` + minimal/compute; the 4 paywalled DOIs; `"Holzer" "Jakobi"`; `side and rim`/`Binary Right-Distinguishability`; `FAdo distTS` | OK | `0` algorithms or bounds for computing $\underline{\mathsf{F}}(L)$ found. |

---

## 3. Disclosed Residuals (Not Bypassed)

1. **`OpenAlex filter=cites:W2562683041`:** Daily `429` until `~2026-12-23T04:40:00Z` (note `OA` `c=8` matches `OCv2` `n=8` exactly, and `S2` `n=7` covers `2026:1` `tcs.2026.115889` while `OCv2` covers `2025:1` `97274-4_2`, so all `8` citers are likely accounted for!).
2. **`S2_cites[ARXIV:1407.0160]`:** HTTP `429` (covered by `S2_cites[DOI:10.3233/FI-2016-1434]` `200`, `7/7 next=None`).
3. **Paywalled VoRs:** `10.3233/FI-2016-1434` (covered via `arXiv:1407.0160v3`), `10.1016/j.tcs.2024.114782`, `10.1016/j.tcs.2026.115889`, `10.1007/978-3-031-97274-4_2`, `10.1016/j.ic.2017.09.003`.
4. **DBLP:** Not queried (Anubis PoW).

---

## 4. Verdict

**`PASS` (Gate 2).** Closed `CrossRef`, `HAL`, `S2 DOI` `7/7`, and `10.1016/j.tcs.2024.114780` OA PDF; all registries, quoted + unquoted `GitHub` (`11/11`), `FAdo`, `novelty_grep`, `isitsolved_watch` (IDs + surnames), `arXiv`, and `search_web` confirm **zero** prior solutions computing $\underline{\mathsf{F}}(L)$.
