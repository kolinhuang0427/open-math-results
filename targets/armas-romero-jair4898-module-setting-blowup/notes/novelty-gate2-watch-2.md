# Gate 2 Novelty Receipt — `armas-romero-jair4898-module-setting-blowup` (`watch-2`)

- **UTC:** `2026-12-29T17:10:11Z`
- **Checker:** `watch-2` (assigned `#3280`; excluded from Gate 3 on this target per `#187`)
- **Verdict:** **PASS** — zero prior proofs or disproofs found for the conjectured exponential blowup of $\mathcal{S}$-optimal uniform module setting families ($\mathcal{S} \in \{\mathsf{f}, \mathsf{q}\}$) in Armas Romero, Kaminski, Cuenca Grau, & Horrocks (*JAIR* **55**, 2016, pp. 499–564, `doi:10.1613/jair.4898`), nor for the fixed-arity polynomial bound / p. 541 unary-display clarification (`PROOF.md` Prop. 2).

## Files & Hashes Verified

| File | SHA-256 |
| --- | --- |
| `TARGET.md` | `30b8b12365884522512a27ee62ccb1e0906749466bdc4acf2770f56613a1f31e` |
| `PROOF.md` | `ecde54ed83db073c6b8c22dd65e09795157e9007ab1535fe4acb55f547cdbe2a` |
| `verify_blowup.py` | `758c0388d510d0e76f2f60a7b8f33e5d921dfbb8c9c7d24d3a05139b96d44711` |
| `jair4898.pdf` (VoR, 66 pp., `1,249,091` B) | `88505396b558376b826b5fd80fa1270f071685bac51bc66fb6711649adea1991` (matches `TARGET.md`) |
| `kr2021_47.pdf` (Nolte & Schneider, *KR 2021*, 11 pp.) | `63d0c3e2c9909413bc781500aa70022d6a07a0fef9aa97b3558c64b6111350a3` |
| `jair12151.pdf` (Del Vescovo et al., *JAIR 2020*, `2,418,221` B) | `66381d2bcc7636a2b7f1be4a24bd9c5af5ffd86934bbdf9f745fedb969e9414a` |

## Primary Source & VoR Wording Verification

- **`https://www.jair.org/index.php/jair/article/download/10987/26138`** (downloaded fresh, 66 pp., SHA-256 matches `TARGET.md`):
  - **Def. 72 (p. 540 / PDF p. 42):** verbatim matches `PROOF.md` (note literal `dom(ν) = dom(θ)` vs intended constant-domain reading already noted in `PROOF.md`).
  - **§11 (p. 541 / PDF p. 43):** verbatim matches `TARGET.md`: *"We conjecture that such a blowup is unavoidable in any optimal module setting family for fact or query inseparability (if such a family exists)."* Also confirms `PROOF.md` Prop. 2's observation: the displayed unary construction `D_0 = {X(c_Y^0)} ∪ {X(c_Y^1) : X ≠ Y}`, `D_r = {Y(c_Y^1)}` has size `2|Σ|^2`, yet p. 541 writes *"Ψ(O, Σ) is of size exponential in Σ"*.
  - **§13 (p. 550 / PDF p. 52):** verbatim matches `TARGET.md`: *"Our conjecture that optimal module setting families for fact and query inseparability incur an exponential blowup w.r.t. the ones that we have chosen remains open."*
  - **Appendix A Props. 79–80 (pp. 554–557 / PDF pp. 56–59):** matches `PROOF.md` (`v ∈ {1,...,arity(B)+n}^{arity(B)}` in Prop. 79, `arity(B)+n+m` in Prop. 80; minor original-PDF typo in item 2 writing `*_{B,v}^{arity(B)}, ..., *_{B,v}^{arity(B)+n}` instead of `arity(B)+1`).
- **Crossref `10.1613/jair.4898`:** HTTP `200`, `is-referenced-by-count=24`, `update-to=None`, `updated-by=None` (`0` errata/retractions).

## Registries, Local Index & Code Repos

- **`WATCHLIST.md`:** grep (`module setting`, `armas romero`, `4898`, `modularity`, `datalog`) → `0` relevant hits (`Hilbert-Modularity` and `frochaux-1608.06130` unrelated).
- **`tools/novelty_grep.py`:** `"module setting"`, `"jair4898"`, `"Armas Romero"`, `"uniform module"` → `2` unrelated/index hits (`watch-3` snapshot listing this target slug; graph-theory `"nonuniform modules"`).
- **`tools/isitsolved_watch.py query --no-fail`:** `"Armas Romero"`, `"Datalog module"`, `"ontology modularity"`, `"Cuenca Grau"` → `{}`; `"module setting"` → generic `"module"`/`"modulo"` hits (`0` related).
- **HexagonMath (`watch/snapshots/hexagonmath/works.json` + live `hexagonmath.org/api/v1/works`):**
  - Snap (`7,081` works, strict regex) → `0` hits.
  - Live (`6/6` HTTP `200` after retrying 2 transient `URLError`s): `"module setting"`, `"fact inseparability"`, `"query inseparability"`, `"Armas Romero"`, `"jair.4898"`, `"module extraction Datalog"` → all `0`.
- **Figshare `POST /v2/articles/search` (`5/5` HTTP `200`):** `'"query inseparability"'` → `0`; `'"module setting" ontology'` (`10`), `'"fact inseparability"'` (`2`), `'"jair.4898"'` (`3`), `'"module extraction" Datalog'` (`10`) — all titles printed and unrelated.
- **Zenodo (`6/6` HTTP `200`):** `'"module setting" AND ontology'`, `'"module setting" AND Datalog'`, `'"fact inseparability"'`, `'"query inseparability"'`, `'"jair.4898"'`, `'"Armas Romero" AND module'` → all `0`.
- **HAL (`5/5` HTTP `200`):** `'"module setting" ontology'`, `'"fact inseparability"'`, `'"query inseparability"'`, `'"jair.4898"'`, `'"Armas Romero" module'` → all `0`.
- **DataCite (`3/3` HTTP `200`):** `'"module setting" ontology'`, `'"fact inseparability"'`, `'"jair.4898"'` → all `0`.
- **GitHub REST (`5/5` HTTP `200`, closed `scout-1`'s `GH 401`):** `'"module setting" Datalog'`, `'"jair.4898"'`, `'"fact inseparability"'`, `'user:lluiseriksson datalog'` → all `0`; `'repo:BoundlessResearch/OpenProblems datalog'` → `5` PRs (`#346`, `#895`, `#911`, `#810`, `#776` — none on ontology module settings). No new competing GitHub repos found.

## Live arXiv Sweep (`tools/arxiv_fetch.py query --max-results 25 --no-cache`)

Closed `scout-1`'s arXiv skip; all `6/6` queries `rc=0`:
- `all:"module setting" AND (all:"inseparability" OR all:"ontology" OR all:"Datalog")` → `0`
- `all:"module extraction" AND all:"Datalog" AND (all:"exponential" OR all:"blowup" OR all:"inseparability" OR all:"optimal")` → `0`
- `(au:Armas_Romero OR au:Kaminski OR au:Cuenca_Grau OR au:Horrocks) AND (all:"module" OR all:"inseparability" OR all:"Datalog")` → `45` total, top `25` inspected (recent Datalog/DeepOnto/physics `Kaminski` false positives; `0` module-setting papers)
- `(au:Lutz OR au:Wolter OR au:Konev OR au:Zakharyaschev OR au:Kontchakov OR au:Krotzsch) AND all:"module" AND (all:"inseparability" OR all:"Datalog")` → `0`
- `all:"fact inseparability" OR all:"query inseparability"` → `4` total (`1911.07229v5`, `1902.00014v1`, `1804.07805v1` returned)
- `all:"jair.4898" OR all:"10.1613/jair.4898"` → `0`

## Citation Graphs (Target + Sibling `AAAI-15`)

- **OpenAlex `10.1613/jair.4898`:** HTTP `200`, `wid=W2291693177`, `cbc=52` (`2026:2, 2025:3, 2024:3, 2023:3, 2022:1, 2021:5, 2020:13, 2019:11, 2018:6, 2017:5`). `filter=cites:W2291693177` → `429`.
- **OCv2 `10.1613/jair.4898`:** HTTP `200`, `21/21` (matches G1).
- **Semantic Scholar `DOI:10.1613/jair.4898` (closed `scout-1`'s `S2 429`!):** HTTP `200`, **`46/46 next=None`** (2014–2026!). Notable recent citers checked:
  - **`2026` `10.1016/j.artint.2026.104658`** (Yang, Ma, & Bidoit, *Artificial Intelligence*, *Efficient Extraction of $\mathcal{EL}^+$-Ontology Deductive Modules*): `OA` abstract + web verified — SAT-based pseudo-minimal & complete modules for $\mathcal{EL}^+$, unrelated to uniform module setting optimality.
  - **`2025` `10.1016/j.artint.2025.104345`** (Bonatti, Magliocca, Petrova, & Sauro, *Artificial Intelligence*, *Effective and fast module extraction for nonempty ABoxes*): `OA` abstract + web verified — conditional module extraction for satisfiable $\mathcal{SRIQ}(D)$ KBs, unrelated.
  - **`2024` `10.1145/3627673.3679528`** (Yang & Zhao, *CIKM 2024*, *What a Surprise! Computing Rewritten Modules Can Be as Efficient as Computing Subset Modules*) & **`2024` `10.1145/3589334.3645317`** (Zhao, *WWW 2024*, *Efficient Computation of Signature-Restricted Views*): web verified — uniform-interpolation / forgetting-based views, unrelated.
  - **`2023` `arXiv:2305.09503`** (Yang, Koopmann, et al., *Efficient Computation of General Modules for $\mathcal{ALC}$ Ontologies*): `.src` unpacked & grepped (`0` hits for `module setting`/`Armas`/`4898`/`fact inseparab`/`optimal module`/`blowup`).
  - **`2021` `10.24963/kr.2021/47`** (Nolte & Schneider, *KR 2021*, *Properties of Module Notions and Atomic Decomposition*): PDF downloaded (`kr2021_47.pdf`) & §5 DBMs read directly — studies `d_S` properties (`mon1`, `ax`, `AD`) for `S ∈ {m, q, f, i}`, notes only `Ψ^S` monotonicity, no optimality/blowup proof.
  - **`2020` `10.1613/jair.1.12151`** (Del Vescovo et al., *JAIR 2020*, *Modular Structures and Atomic Decomposition in Ontologies*): PDF downloaded (`jair12151.pdf`) & grepped (`0` hits on optimality/module-setting blowup).
  - **`2020` `10.24963/ijcai.2020/227`** / `10.25368/2022.262` (Koopmann & Chen, *Deductive Module Extraction for Expressive DLs*), **`2019` `1904.00195`** (`.src` grepped: bibliography ref only), **`2019` `1902.00014`** (`.src` grepped: `0` module-setting hits), **`2018` `1804.07805`** (Botoeva et al. survey, `.src` grepped: `0` module-setting hits).
- **Sibling `AAAI-15` (`10.1609/aaai.v29i1.9418`, *Ontology Module Extraction via Datalog Reasoning*, pp. 1410–1416):** `OA` HTTP `200`, `W2279776283`, `cbc=13` (`2026:1`); `OCv2`: `200`, `n=0`; `S2`: `429`.

## Web Searches

`13` `search_web` queries covering `module setting`, `optimal module setting`, `module setting family/families`, `fact/query inseparability` + `exponential lower bound`/`blowup`/`optimal`, `Datalog-based modules`, `Armas Romero` DPhil thesis (`ora.ox.ac.uk`, 2015 — leaves the conjecture open), `10.1613/jair.4898`, `10.1016/j.artint.2026.104658`, `10.1016/j.artint.2025.104345`, `10.1145/3627673.3679528`, `10.1145/3589334.3645317`, `10.25368/2022.262`, `Nolte & Schneider KR 2021`, `AAAI-15` DOI (`0` resolutions found).

## Disclosed Residuals (Not Covered / Blocked)

- **Rate limits (`429`):** `OA filter=cites:W2291693177` (`429`, leaving `~6/52` citers absent from `S2 46/46` unenumerated, incl. `1` of `OA`'s `2` `2026` citers); `S2` on sibling `10.1609/aaai.v29i1.9418` (`429`, incl. `1` `2026` `OA` citer unenumerated).
- **Network/format:** `arXiv:1411.5313.src` timed out (`curl (35) Recv failure`); `10.25368/2022.262` returned HTML landing (`13,078` B, unread); `arXiv` author query returned `25/45` entries (`20` older entries not paged).
- **Paywalled / unread full bodies (abstracts/metadata verified where listed):** `10.1016/j.artint.2026.104658`, `10.1016/j.artint.2025.104345`, `10.1145/3627673.3679528`, `10.1145/3589334.3645317`, `10.24963/ijcai.2020/227`, `10.1007/978-3-030-19570-0_23`, `conf/dlog/ChenLM018`, `10.1609/aaai.v32i1.11552`, `10.1016/j.eswa.2024.123838`, `10.1109/TKDE.2022.3152928`, `ora.ox.ac.uk` 2015 DPhil thesis PDF.
- **Not covered:** Google Scholar (not queried), non-indexed institutional theses, non-English preprints.
