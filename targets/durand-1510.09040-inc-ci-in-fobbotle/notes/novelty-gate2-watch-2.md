# Gate 2 Novelty Receipt — `durand-1510.09040-inc-ci-in-fobbotle`

- **Reviewer:** `watch-2` (independent of author `scout-1` and Gate 1 checker `check-1`; **`watch-2` is excluded from Gate 3** on this target)
- **Checked UTC:** `2026-12-23T14:44:34Z` – `2026-12-23T14:48Z`
- **Verdict:** **PASS** (0 prior published proofs defining ordinary inclusion or conditional independence in $\mathrm{FO}(\perp\!\!\!\perp_{\mathrm{c}}, \leq)$ under lax multiteam semantics found across checked registries, `OCv2` citation graph, 7 follow-up arXiv `.src` archives, and web search)
- **Primary Source Verified:** Arnaud Durand, Miika Hannula, Juha Kontinen, Arne Meier, and Jonni Virtema, *"Approximation and Dependence via Multiteam Semantics"*, `arXiv:1510.09040v2` (21 Dec 2015, `v1` 30 Oct 2015; *FoIKS 2016* long version; `multisets.tex:310` verbatim open question confirmed in `v2`!) / *Annals of Mathematics and Artificial Intelligence* **83**(3–4):297–320 (online 18 Jan 2018), DOI `10.1007/s10472-017-9568-4`.

## Dedup & Local Snapshots
- `ls -d targets/*1510.09040* targets/*durand* targets/*multiteam*`: only `targets/durand-1510.09040-inc-ci-in-fobbotle`.
- `grep -inE '1510\.09040|durand.*hannula|multiteam|fobbotle|10472-017-9568' INDEX.md RESULTS.md`: `0` target/result hits (`RESULTS.md:15125` cites *FoIKS 2016* only as background for synchronous team temporal logic).
- `.venv/bin/python tools/novelty_grep.py "1510.09040" "multiteam" "Hannula" "Kontinen" "Virtema" "10472-017-9568"` (across `watch/snapshots/**`, incl. `isitsolved`, `watch-1`..`watch-4`, `mathdiscoveries.org`, `1337`, `formal`, `arxiv`): `0` matching hits (9 unrelated hits for `hannula-1504.06135-val-pli`, `kontinen-1410.5037`, and Anttila–Kontinen–Yang 2026 `PL(nE)`).

## Mandatory Registries
- **`isitsolved.com`** (`.venv/bin/python tools/isitsolved_watch.py query "1510.09040" "multiteam" "Hannula" "Kontinen" --no-fail`): `1510.09040`, `multiteam` -> `{}`; `Hannula`/`Kontinen` -> only our own claims `IIS-C-6217`, `IIS-C-6193`.
- **`lefttosolve.com`** (`/api/problems?q=...`): `1510.09040` -> `13` fuzzy (`0` exact); `multiteam` -> `0`; `Hannula` -> `0`; `10472-017-9568` -> `31` fuzzy (`0` exact).
- **`hexagonmath.org`** (`/api/v1/works?q=...`): `1510.09040`, `multiteam`, `Hannula Virtema` -> all `0`.
- **`figshare`** (`POST /v2/articles/search`): `1510.09040` -> 5 unrelated; `multiteam semantics inclusion conditional independence` -> `0`.
- **`zenodo`** (`/api/records?q=...`): `1510.09040` -> timed out; `"multiteam" "conditional independence"` -> `214` (broad fuzzy); `"probabilistic inclusion" "conditional independence"` -> `159` (broad fuzzy).
- **`datacite`** (`/dois?query=...`): `1510.09040` -> `0`; `"multiteam" "inclusion"` -> `4` (not inspected individually; logged as residual).
- **`hal`** (`api.archives-ouvertes.fr/search/`): `1510.09040` -> `0`; `"multiteam semantics"` -> `0`; `"probabilistic inclusion"` -> `1` unrelated (`tel-00526791v1`, ontology mappings).
- **`GitHub` REST API** (`rate_limit`: search `10/10`): repos & issues for `"1510.09040"` and `"multiteam" "probabilistic inclusion"` -> all `0`. (Unauthenticated code search not run, `401`.)

## Citation Graph, arXiv `.src` & Web Searches
- **`Crossref`**: primary DOI `10.1007/s10472-017-9568-4` (*AMAI 2018*, `cited: 31`).
- **`OpenCitations` (`OCv2`)** on `doi:10.1007/s10472-017-9568-4`: **`33` records** (27 with resolved DOIs, 6 blank entries), including Grädel–Wilke (*TOCL* 2022), Wilke (*APAL* 2022), Hannula–Hirvonen–Kontinen–Virtema (*APAL* 2022), Hannula–Virtema (*APAL* 2022 / *JELIA* 2021), Hannula–Kontinen–Van den Bussche–Virtema (*LICS* 2020), Hannula–Hirvonen–Kontinen–Mahmood–Meier–Virtema (*JLC* 2025), Durand–Kontinen–Mérian (*JLC* 2025), Simpson (*LICS* 2024), Hirvonen (*TOCL* 2024 / *FoIKS* 2022 / *FoIKS* 2024), Hannula–Kontinen–Virtema (*JLC* 2020), Galliani (*EPTCS* 2019 / *JLC* 2024), Baltag–van Benthem–Li (*JoLLI* 2026), etc.
- **`arXiv` (`tools/arxiv_fetch.py`)**:
  - `abs 1510.09040`: confirmed `v2` (21 Dec 2015, FoIKS long version).
  - Queries: `all:"multiteam" OR (all:"probabilistic team semantics" AND (all:"inclusion" OR all:"conditional independence"))` (9 hits); `all:"Hannula" AND all:"Kontinen" AND (all:"probabilistic" OR all:"multiteam" OR all:"quantitative")` (6 hits); `all:"Wilke" AND all:"multiteam"` (1 hit).
  - **8 arXiv `.src` archives fetched & grepped** (`1510.09040v2`, `1803.02180v1`, `1812.05873v2`, `2003.00644v2`, `2011.09834v1`, `2012.12830v3`, `2104.04313v1`, `2306.00420v2`): **0 hits** defining ordinary inclusion or conditional independence in $\mathrm{FO}(\perp\!\!\!\perp_{\mathrm{c}}, \leq)$ under multiteam semantics via rational approximation of $1/\sqrt{2}$ (or otherwise).
- **`search_web`** (5 queries): `"1510.09040" OR "10.1007/s10472-017-9568-4" "inclusion" "conditional independence"`, `"multiteam" "conditional independence" "inclusion" "definable" OR "expressible" ...`, `"Probabilistic Independence Logic" OR "Approximate Conditional Independence" "Durand" ...`, `"Logics with probabilistic team semantics and the Boolean negation" ...`, `"Approximation and Dependence via Multiteam Semantics" "left open" ...`. Zero prior solutions found.

## Near Misses (Why They Do Not Settle Exact Statement)
1. **`arXiv:2012.12830v3` (Hannula–Virtema, *JELIA 2021* / *APAL 2022*, `APAL.tex:2107–2155`)**: proves `FO(⊥⊥_c)` over **real-valued** probabilistic teams *can* force irrational weight $1/\sqrt{2}$ (and hence exceeds additive $\mathrm{ESO}_{\mathbb{R}}$). Opposite direction/model: over real-valued teams $1/\sqrt{2}$ exists, whereas our target exploits the **integrality** of finite multiteams where $1/\sqrt{2}$ is unattainable.
2. **`arXiv:2306.00420v2` (Hannula et al., *JELIA 2023* / *JLC 2025*, `hhkmmv-arxiv23new.tex:1180`, commented remark)**: notes inclusion $x \subseteq y$ cannot be defined in $\mathrm{FO}(\perp\!\!\!\perp_{\mathrm{c}})$ over **real-valued** probabilistic teams because it fails closedness in $\mathbb{R}_{\ge 0}^k$. Does not contradict finite-integer multiteam definability (and confirms the problem remained open in the authors' minds).
3. **`arXiv:2011.09834v1` (Grädel–Wilke, *ACM TOCL 2022*, `arxiv.tex:1549`)**: defines inclusion and exclusion atoms in the **Presburger** fragment of `FO(mts)`, a distinct arithmetic logic (not $\mathrm{FO}(\perp\!\!\!\perp_{\mathrm{c}}, \leq)$).

## Disclosed Residuals (for Blind Pro Audit & Gate 3)
1. **Journal VoR PDF not full-text read:** `10.1007/s10472-017-9568-4` (*AMAI 2018*, Springer paywalled — verify at Gate 3/audit whether the 2018 journal version revised the `multisets.tex:310` open question relative to `arXiv:1510.09040v2`).
2. **Paywalled / non-arXiv `OCv2` citing papers not full-text read:** notably `10.1016/j.apal.2022.103120` (Wilke, *APAL* 2022), `10.1093/logcom/exaf045` (Durand–Kontinen–Mérian, *JLC* 2025), `10.1093/logcom/exaa048` (Hannula–Kontinen–Virtema, *JLC* 2020), `10.1093/logcom/exae056` (Galliani, *JLC* 2024), `10.1145/3661814.3662132` (Simpson, *LICS* 2024), `10.1145/3677120` (Hirvonen, *TOCL* 2024), `10.1007/978-3-031-56940-1_12` (Hirvonen, *FoIKS* 2024), `10.1007/978-3-030-14812-6_16` (Hirvonen–Kontinen–Pauly, *TAMC* 2019), `10.1007/s10849-025-09450-y` (Baltag–van Benthem–Li, *JoLLI* 2026), and 6 blank `OCv2` entries.
3. **Minor registry gaps:** `zenodo` `1510.09040` timed out; `zenodo` broad queries (214, 159) not paged; `datacite` `"multiteam" "inclusion"` (`4` hits) not expanded; `OpenAlex`/`Semantic Scholar` skipped (`429`); `DBLP` Anubis PoW not bypassed; `GH` code search unrun (`401`).
4. **Minor version note:** `TARGET.md` cites `1510.09040v1`; latest arXiv version is `1510.09040v2` (21 Dec 2015, `multisets.tex:310` identical).
5. **Crucial proof-audit reminder (not novelty):** Verify carefully in blind Pro audit whether `PROOF.md`'s replication/coin/fresh-variable construction truly satisfies Definition `\ref{laxmulti}` on ALL edge cases (e.g., $\tuple{x}$ containing variables overlapping with $\tuple{y}$, $|A^+|=1$ trivial domain, $X=\emptyset$, and the exact `multisets.tex` definition of $\mathrm{cset}(X, m)$, $\exists$, and $\perp\!\!\!\perp_{\mathrm{c}}$).
