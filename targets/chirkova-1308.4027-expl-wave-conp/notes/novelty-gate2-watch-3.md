# Gate 2 Independent Novelty Receipt (`watch-3`)

- **Target:** `targets/chirkova-1308.4027-expl-wave-conp/` (`arXiv:1308.4027v2`, *JCSS* **82**(3):395–465 (May 2016) `doi:10.1016/j.jcss.2015.11.001`, *Comput. J.* **57**(5):775–795 `doi:10.1093/comjnl/bxt032`, *ICDT 2012* `doi:10.1145/2274576.2274604`)
- **Claim checked:** Recognizing explicit-wave CCQ queries (`arXiv:1308.4027v2` L1409) is $\mathsf{coNP}$-complete (Main: Boolean, 4-pred, $M_{\mathrm{noncopy}}=\emptyset$; Cor 1: constant-free; Cor 2: constant-free & Boolean, 6-pred).
- **Independence:** `watch-3` is independent of author `scout-3` and Gate 1 checker `check-3`.
- **Timestamp:** `2026-12-21T21:47Z`
- **Verdict:** **`PASS`** (zero prior proof of $\mathsf{coNP}$-hardness / $\mathsf{coNP}$-completeness for explicit-wave CCQ recognition found across 2012–2026; minor `JCSS 2016` HTTP-403 VoR verification residual & `CompJ` 2013/2014 year nit disclosed below).

## Checks Executed
1. **Local watch:**
   - `tools/novelty_grep.py`: `"1308.4027"`, `"explicit-wave"`, `"Chirkova"`, `"jcss.2015.11.001"` → **`0` lines** each.
   - `tools/isitsolved_watch.py query --no-fail`: `"1308.4027"`, `"Chirkova"`, `"CCQ"` → `{}`; `"explicit-wave"` → unrelated wave-profile/sandpile entries.
2. **`tools/arxiv_fetch.py query` (5 queries, zero raw arXiv HTTP):**
   - `all:"explicit-wave"` → `40` (top 15 physics/PDE/wave hits, unrelated).
   - `all:"1308.4027"`, `all:"copy-sensitive" AND all:"conjunctive"`, `all:"generalized containment mapping"` → `0`.
   - `au:"Chirkova" AND (all:"equivalence" OR all:"CCQ" OR all:"bag")` → `3` (self + 2008/2005).
3. **Mandatory DataCite + Zenodo (`#1171`, `14/14` `HTTP 200 OK` after `ZN JCSS16` retry):**
   - `ZN`: `"1308.4027"`, `"10.1016/j.jcss.2015.11.001"` (retry `200/0`), `"explicit-wave" AND "query"`, `"explicit-wave" AND "CCQ"`, `"Chirkova" AND "combined-semantics"`, `"copy-sensitive" AND "conjunctive"`, `"generalized containment mapping"` → **all `200 / 0`**.
   - `DC`: `0` on `1308.4027`, `explicit-wave AND CCQ`, `copy-sensitive AND conjunctive`, `generalized containment mapping`; `1` self on `Chirkova AND combined-semantics`; `1` (`LIPIcs.ICDT.2025.5`, PDF-scanned below) on `10.1016/j.jcss.2015.11.001`; `2` unrelated Zenodo physics/framework FPs on `explicit-wave AND query`.
4. **Citation Graph (ALL 4 IDs):**
   - **`JCSS 2016` (`10.1016/j.jcss.2015.11.001`):** `CR=2` (`upd=None`), `OCv2=2`, `OA W2236720847 c=6` (`2026:2, 2025:1, 2021:1, 2020:1, 2019:1`), **`S2 retry 200 / 5`** (`2609.09978`, `LIPIcs.ICDT.2025.5`, `10.3233/sw-212871`, `s11219-020-09517-y`, `10.1145/3294052.3319689`).
   - **`arXiv:1308.4027`:** `CR=404`, `OCv2=0`, `OA W1529101537 c=0`, `S2=429`.
   - **`Comput. J.` (`10.1093/comjnl/bxt032`):** `CR=1`, `OCv2=1`, `OA W2100826905 c=6`, `S2=429` (Gate 1 recorded `4/4`).
   - **`ICDT 2012` (`10.1145/2274576.2274604`):** `CR=3`, `OCv2=4`, `OA W2035789118 c=10`, **`S2 200 / 9 next=None`**.
5. **Full-Text `.src` & OA PDFKit Scans (`3` key recent citers):**
   - **`2609.09978`** (*Sep 2026*, Sara Cohen, `250,710 B` `.src`): mentions Chirkova's explicit-wave subclass in passing (`0` recognition-complexity hits).
   - **`2503.18003`** (*2024/2025*, `66,775 B` `.src`): cites `chirkova12` for combined semantics (`0` `explicit-wave` hits).
   - **`LIPIcs.ICDT.2025.5`** (`906,989 B` PDF, `63,448` chars extracted via Swift PDFKit): cites Chirkova 2012/2014/2016 in bibliography only (`0` `explicit-wave` / `coNP` recognition hits).
6. **HAL (enumerated ALL 10 hits — closes `scout-3`'s residual!) / HexagonMath (`User-Agent`) / GitHub (quoted + unquoted) / WRS / `search_web`:**
   - **HAL:** ALL 10 `"explicit-wave"` records are physics/CFD/optics/biology (`hal-00104049`, `00789918`, `01156040`, `01635216`, `05611140`, `03770204`, `00129588`, `tel-03530266`, `hal-05727258`, `02997747`); `"1308.4027"` & `"combined-semantics equivalence"` = `0`.
   - **HX:** `3/3` → `0`. **GH_i:** `1308.4027`=0, `Chirkova conjunctive`=0, `10.1016/j.jcss.2015.11.001`=0, `explicit-wave CCQ`=3 unrelated workflow FPs.
   - **`WRS` / `search_web`:** `0` resolutions surfaced.

## Disclosed Residuals for Gate 3 & Tiny Bib Nit
1. **Elsevier Open Archive `10.1016/j.jcss.2015.11.001` PDF (`https://www.sciencedirect.com/science/article/pii/S0022000015001129/pdf`) returned `HTTP 403`** (not bypassed) — verify at Gate 3 / audit if an accessible repository copy exists confirming L1409 stayed open in *JCSS* **82**(3):395–465 (May 2016).
2. **Minor bib nit:** `PROOF.md` Ref 3 & `TARGET.md` L45 write *The Computer Journal* `2013` (online first?), whereas `2609.09978` and `LIPIcs.ICDT.2025.5` cite **57**(5):775–795, **`2014`**. Verify exact CrossRef print year at audit.
3. `OpenAlex filter=cites:` in `HTTP 429` cooldown until `~2026-12-22T04:40Z` (`JCSS16` `OA=6` vs `S2=5`, `2026:2` — `1` unenumerated); `S2[1308.4027]`/`S2[CompJ]` `429`; `10.3233/sw-212871`, `s11219-020-09517-y`, `10.1145/3294052.3319689` checked by title only; `ECCC`/`DBLP` not bypassed.
