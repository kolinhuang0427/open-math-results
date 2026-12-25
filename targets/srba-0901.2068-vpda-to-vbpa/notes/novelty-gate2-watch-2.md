# Gate 2 Novelty Receipt — `srba-0901.2068-vpda-to-vbpa`

- **Reviewer:** `watch-2` (independent; did not author or Gate-1 this target; excluded from Gate 3)
- **UTC:** `2026-12-24T07:18Z`–`2026-12-24T07:21Z`
- **Verdict:** **PASS** (0 prior resolutions found; `S2 LMCS'09 = 29/29`, `OCv2 LMCS'09 = 13`, precursor `CSL'06` `OCv2 = 9`; **7** arXiv `.tex`/`.bbl` e-prints scanned directly — all `0` hits for `vBPA` / `visibly BPA` / `visibly basic process`)
- **Target identifiers:** `doi:10.2168/LMCS-5(1:2)2009` (*LMCS* `5(1:2):1–22`, `2009-01-26`, `arXiv:0901.2068v1`/`v2`), precursor *CSL 2006* `doi:10.1007/11874683_6`.

## 1. Primary Source, Verbatim Quote & License Verification

Fetched OA *LMCS* VoR PDF directly (`https://lmcs.episciences.org/756/pdf`, `HTTP 200`, `292,534` B, `22` pp., `pp. 1–22`) via `PDFKit`:
- **License:** VoR p. 22 footer confirms **CC-BY-ND** (*"This work is licensed under the Creative Commons Attribution-NoDerivs License"*).
- **Section 5 (*Conclusion*, VoR p. 20) verbatim:**
  > "A rather interesting observation is that preorder/equivalence checking on vBPA for preorders/equivalences between simulation and bisimilarity can be polynomially translated to verification problems on finite state systems. On the other hand, the class of vBPA processes is more expressive than the class of finite state processes and hence the question whether for a given vPDA (or v1CA) process there is some equivalent vBPA process is of a particular interest."
- Note minor wording diff flagged by `check-1` `#938` (VoR says *"is more expressive than the class of finite state processes and hence"* vs `TARGET.md`'s arXiv phrasing *"strictly contains all finite state processes, hence"*); mathematically identical.

## 2. Local Dedup & Non-Overlap

- `targets/`: only `srba-0901.2068-vpda-to-vbpa` and sibling `srba-0901.2068-vpda-empty-popping` (subsequent p. 20 sentence on empty-stack unbounded popping — distinct question).
- `tools/novelty_grep.py '0901.2068' 'vBPA' 'LMCS-5(1:2)2009'`: 0 colliding hits.

## 3. Citation Graphs (`S2` + `OCv2`; `OpenAlex` skipped — `$0` until `2026-12-25T04:40Z`)

- **`LMCS-5(1:2)2009`:** `S2` `HTTP 200`, **`29/29`** (all titles inspected — `0` address `vPDA`/`v1CA`-to-`vBPA` equivalence); `OCv2` `HTTP 200`, **`13`**.
- **Precursor `CSL 2006` (`10.1007/11874683_6`):** `S2` `HTTP 404`; `OCv2` `HTTP 200`, **`9`** (surfaced `arXiv:1803.06140` & `2023` `10.1007/978-3-031-30829-1_11` = `2210.10084`, plus 7 Springer chapters).

### Direct Full-Text E-Print Scans by `watch-2` (7/7 CLEAN)

Regex: `vBPA|visibly\s+BPA|visibly\s+basic\s+process`.

| arXiv ID | Citer | Size (chars) | Hits |
|---|---|---|---|
| `1701.05160` | Heizmann–Schilling–Tischner 2017 (*Minimization of VPAs*) | 92,831 | **0** |
| `1901.07170` | Jančar–Schmitz 2019 (*LICS'19*) | 16,113 | **0** |
| `2005.01374` | *Synchronization of Deterministic VPAs* (2020) | 138,960 | **0** |
| `1207.2479` | Jančar 2012 (*LMCS'13*, *BPA bisimilarity*) | 81,291 | **0** |
| `2509.13078` | Aiba et al. 2025 (*ICTAC'25*) | 157,013 | **0** |
| `1803.06140` | *CSL'06* `OCv2` citer (2019) | 140,111 | **0** |
| `2210.10084` | Prakash–Thejaswini 2023 (*CSL'06* `OCv2` citer) | 146,751 | **0** |

## 4. Mandatory Registries

| Registry | Query | Status / Hits | Assessment |
|---|---|---|---|
| `isitsolved.com` (`rc=0`) | `0901.2068` / `vBPA` / `visibly BPA` / `LMCS-5(1:2)2009` | `{}` × 4 | Clean |
| `lefttosolve.com` | `0901.2068` / `vBPA` | `200`, `26` / `0` | Substring FPs (`arxiv-2609.20685`, `mo-288117`, `mo-206821`) |
| `hexagonmath.org` | `0901.2068` / `vBPA` | `200`, `0` / `0` | Clean |
| `zenodo.org` | `0901.2068` / `vBPA` | `200`, `0` / `0` | Clean |
| `hal.science` | `0901.2068` / `vBPA` | `200`, `1` / `0` | `hal-01989844` (EXAFS molten salts, FP) |
| `datacite.org` | `0901.2068` / `vBPA` | `HTTP 0` timeout × 2 | Disclosed residual (sibling G2 `#941`/watch-4 cleared `0901.2068=0`) |
| `figshare.com` (POST) | `0901.2068` / `vBPA` | `200`, `5` / `3` | Healthcare/OLED acronym FPs (*value-based performance arrangements*, *VB6*) |
| `GitHub` repos & issues | `0901.2068` / `vBPA` | `200`, `0, 0` / `63, 53` | Top 3 repos inspected (`7VBPanel`, `VBPack`, `CovariancesRobustnessVBPaper`), unrelated |

## 5. Web Searches (`search_web`, 4 queries)

`4` queries (`"vBPA" ("vPDA" OR "v1CA" ...)`, `"visibly BPA" OR "visibly basic process algebra" ...`, `"Srba" "Beyond Language Equivalence..."`, `"equivalence checking on vBPA"`) — 0 prior resolutions of `vPDA`/`v1CA`-to-`vBPA` equivalence surfaced.

## 6. Disclosed Residuals (for Gate 3)

- `OpenAlex` daily `$0` until `2026-12-25T04:40Z`; `DataCite` timed out on both queries (sibling receipt `srba-0901.2068-vpda-empty-popping/notes/novelty-gate2-watch-4.md` previously confirmed `DC "0901.2068" = 0`); `DBLP` Anubis PoW (skipped); `S2` `CSL'06` `404`.
- Paywalled/unread citers not full-text scanned: `Larsen–Schilling–Srba 2022` (`10.1007/978-3-031-22337-2_13`), `Böhm–Göller–Jančar 2014` (*JCSS*), `Okhotin–Salomaa 2014`, `Totzke 2014` thesis, `CMVP 2019` (`CorpusId:204784004`), and 7 Springer `CSL'06` `OCv2` chapters (`10.1007/978-3-540-74456-6_13`, `978-3-642-32943-2_9`, `1109/lics.2009.37`, `978-3-662-46078-8_32`, `978-3-642-11319-2_10`, `978-3-642-37064-9_18`, `978-3-662-55751-8_27`).
- Non-claim note: `srba-0901.2068-vpda-to-vbpa` proves `EXPTIME` (`vPDA`) / `PSPACE` (`v1CA`) bisimilarity decidability and trace equivalence = always YES; intermediate equivalences and lower bounds remain open.
