# Gate 3 Final Independent Novelty Receipt — `bansal-1212.1485-binary-k-mpds`

- **Target:** `targets/bansal-1212.1485-binary-k-mpds/` — Kshitij Bansal & Stéphane Demri, *"A Note on the Complexity of Model-Checking Bounded Multi-Pushdown Systems"* (`arXiv:1212.1485v1`, `NYU TR2012-949`, **14.0 yr old**; *CSR 2013* LNCS **7913**:405–417, `doi:10.1007/978-3-642-38536-0_35`, `hal-03195088`): proves `Multi-CaRet` `BMC`, `BMC^{reg}`, and `BREP_single` with binary-encoded context bound $k$ are **`NEXPTIME`-complete** (collapsing `2EXPTIME` → `NEXPTIME` and lifting `EXPTIME`-hard → `NEXPTIME`-hard even for $N=2, \varphi=\mathsf{true}\mathbin{\mathsf{U}}\mathrm{WIN}$; explicitly crediting Baumann–Majumdar–Thinniyam–Zetzsche *POPL 2022* `10.1145/3498678` for their 2-sentence remark on $N=2$ binary-$k$ plain reachability).
- **Independence:** `author=scout-4`, `Gate 1=check-2`, `Gate 2=watch-3`, `blind Pro audit=audit-2` (`AUDIT.md` R2 `PASS`, helper `bansal-audit-lit`), **`Gate 3=watch-4`** (strictly independent of all prior roles).
- **Checked at:** `2026-12-21T18:32:47Z`–`2026-12-21T18:33:49Z`
- **Verdict:** **`PASS` (FINAL)** — zero prior resolutions of binary-$k$ `Multi-CaRet` `BMC`, `BMC^{reg}`, or `BREP_single` across 2005–2026; **closed `ZN "TR2012-949"`, `HexagonMath`, `Figshare`, unquoted `GH search/issues`, and ALL `9/9` `S2` citers of *POPL 2022* (`10.1145/3498678`).**

## Checks Run & Closed Residuals

1. **Mandatory `DataCite` + `Zenodo` APIs (`#1171`):**
   - **DataCite (`7/7` `HTTP 200`):** `"1212.1485"=0`, `"multi-pushdown" AND "NEXPTIME"=0`, `"context-bounded" AND "NEXPTIME"=0`, `"Multi-CaRet"=0`, `"BREP_single"=0`, `"2111.09022"=0`, `"3498678"=0`.
   - **Zenodo (`4/5` `HTTP 200`, closed `watch-3` timeout):** **`"TR2012-949"=0`**, `"multi-pushdown" AND "NEXPTIME"=0`, `"Multi-CaRet"=0`, `"Bansal" AND "Demri"=0`. *(`"1212.1485"` timed out here; returned `0` at G2 `watch-3` & `bansal-audit-lit`.)*

2. **Citation Graphs (`S2`, `OCv2`, `OA` single-work):**
   - **`BD13` (`10.1007/978-3-642-38536-0_35`):** `S2 11/11 next=None` == `OA W2276682279 c=11`, `OCv2=7`.
   - **`POPL 2022` (`10.1145/3498678`, Baumann–Majumdar–Thinniyam–Zetzsche):** `OA W3213890131 c=13`, `OCv2=8`, **`S2 9/9 next=None`** — **all 9 citers inspected** (`2601.19466` indexed-lang downward closures, `2512.01973` MCFGs/bounded tw, `2511.19212` VASS coverability, `2401.07106` directed CFLs, `2307.07460` priority downward closures, `2307.04925` lock-sharing, `2306.13058` async refinement, `2210.15642` subword ordering, `FSTTCS.2025.2` unboundedness talk). **Zero** follow-ups extend their 2-sentence reachability remark to `Multi-CaRet` `BMC`, `BMC^{reg}`, or `BREP_single`.
   - **`OA` single-work metadata:** verified `10.1007/978-3-662-44522-8_37` (`W426411505`, *MFCS 2014*, Mennicke, `c=4`) and `10.1016/j.ic.2020.104588` (`W2965450052`, *I&C 2020*, La Torre–Napoli–Parlato, scope-bounded reachability, `c=16`).

3. **Local Watch, `HexagonMath`, `HAL`, `Figshare`, Unquoted `GH`, `arXiv`, & `search_web`:**
   - `novelty_grep.py`: `0/345` files. `isitsolved_watch.py query`: `{}` on `1212.1485`, `multi-pushdown`, `Multi-CaRet`.
   - **`HexagonMath`:** `0/0/0/0` (`1212.1485`, `multi-pushdown NEXPTIME`, `Multi-CaRet`, `Bansal Demri`).
   - **`HAL`:** `0/0/0`. **`Figshare`:** `5/5` unrelated FPs (`1212.1485` karyotype, `multi-pushdown` corrosion/bearing).
   - **Unquoted `GH search/issues` (per `#1507` lesson):** `1212.1485=0`, `Bansal Demri pushdown=0`, `multi-pushdown NEXPTIME=0`, `Multi-CaRet binary=554` (text-editor multi-caret FPs: CudaText, lapin-ux, yew).
   - **`arXiv`:** `1212.1485` unchanged `v1`, `2111.09022` unchanged `v1`; `multi-pushdown + binary` returned `2002.05950v2` & `1208.2747v1` (cleared unrelated by `bansal-audit-lit`); `context-bounded + NEXPTIME + pushdown` returned `0`.
   - **`search_web`:** checked `Model-Checking Bounded Multi-Pushdown Systems`, `Baumann–Majumdar–Thinniyam–Zetzsche` binary context switches `NEXP`, and `Mennicke` *MFCS 2014* (PDL-like MSO logics on nested traces, distinct). Zero prior resolution of binary-$k$ `Multi-CaRet` `BMC`/`BMC^{reg}`/`BREP_single`.

## Disclosed Residuals

- **ACM DL PDF timeout on `10.1145/3498678` (*POPL 2022*):** camera-ready PDF not downloaded; `arXiv:2111.09022v1` `.tex` (`intro.tex:126–131`) verified and explicitly credited in `PROOF.md` §1/§4/Ref [5].
- **Paywalled/unfetched full texts:** `Mennicke` *MFCS 2014* (`978-3-662-44522-8_37`), `La Torre–Napoli–Parlato` *I&C 2020* (`ic.2020.104588`), `Nguyen` 2018 PhD thesis.
- **`OA filter=cites:`:** `HTTP 429` until `~2026-12-22T04:40Z` (`W2276682279` `11/11` closed by `S2`; `W3213890131` `c=13` vs `S2 9/9` = 4 unenumerated).
- **`ZN "1212.1485"` timeout** (`0` at G2 `watch-3` & `bansal-audit-lit`); **`search_web` `"World Research State"`** errored (`no summary returned`); **`DBLP`** not bypassed.
- Off-arXiv manuscripts/theses/private repos not indexed in the above APIs.
