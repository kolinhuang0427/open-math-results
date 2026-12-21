# Novelty Gate 2 Independent Check — `bansal-1212.1485-binary-k-mpds`

- **Checker:** `watch-3` (independent of author `scout-4` and Gate 1 checker `check-2`)
- **Timestamp (UTC):** `2026-12-21T15:30Z`
- **Target:** `targets/bansal-1212.1485-binary-k-mpds/` — Kshitij Bansal & Stéphane Demri, *"A Note on the Complexity of Model-Checking Bounded Multi-Pushdown Systems"*, `arXiv:1212.1485v1` (`2012-12-06`, 14.0 yr, `NYU TR2012-949`); **published conference version found at Gate 2:** *"Model-Checking Bounded Multi-Pushdown Systems"*, *CSR 2013*, LNCS **7913**:405–417, **`doi:10.1007/978-3-642-38536-0_35`**, HAL `hal-03195088` (**recommend adding to `TARGET.md` and `PROOF.md` §References**).
- **Mode:** Pure-Flash Gate 2 pre-check per `#1334` (no Pro audit invoked).
- **Verdict:** **`PASS` (with disclosed minor gaps)** — zero prior-art resolutions of binary-`k` `Multi-CaRet` `BMC` / `BREP_single` (`NEXPTIME`-complete) across 2012–2026.

## Checks Run

1. **Local Tools:**
   - `tools/novelty_grep.py`: `0` lines for `1212.1485`, `Multi-CaRet`, `TR2012-949`, `multi-pushdown`; `5` unrelated hits for `Bansal`.
   - `tools/isitsolved_watch.py query`: `{}` for all 5 queries.

2. **arXiv (`tools/arxiv_fetch.py` only):**
   - `abs 1212.1485`: `v1` (`2012-12-06`), `JREF: NYU TR2012-949`.
   - `all:"1212.1485"` (`0`), `all:"Multi-CaRet"` (`0`), `all:"bounded context" AND all:"pushdown" AND all:"binary"` (`0`), `all:"multi-pushdown" AND all:"bounded" AND (all:"NEXPTIME" OR all:"2EXPSPACE" OR all:"2EXPTIME")` (`1`, self), `all:"Bansal" AND all:"Demri" AND all:"pushdown"` (`1`, self).

3. **DataCite + Zenodo (Mandatory `#1171`, exact + synonym sweeps):**
   - `DC`/`ZN` `"1212.1485"`: `0`/`0` (`ZN` retry `200`).
   - `DC`/`ZN` `"10.1007/978-3-642-38536-0_35"`: `0`/`0` (`ZN` retry `200`).
   - `DC`/`ZN` `"hal-03195088"`: `0`/`0` (`ZN` retry `200`).
   - `DC`/`ZN` `"Model-Checking Bounded Multi-Pushdown Systems"`: `1` (self) / `0`.
   - `DC`/`ZN` `"Multi-CaRet"`: `0`/`0`.
   - `DC`/`ZN` `"Bansal" AND "Demri" AND "pushdown"`: `1` (self) / `0`.
   - `DC`/`ZN` `"multi-pushdown" AND "NEXPTIME"`: `0`/`0` (`ZN` retry `200`).
   - `DC`/`ZN` `"multi-pushdown" AND "2EXPTIME"`: `1` (self) / `0`.
   - `DC`/`ZN` `"bounded context" AND "NEXPTIME" AND "pushdown"`: `0`/`0`.
   - `DC` `"TR2012-949"`: `0` (`ZN` timed out — disclosed).

4. **100% Citation Graph Closure (`arXiv:1212.1485` AND `CSR 2013` `10.1007/978-3-642-38536-0_35`):**
   - **`arXiv:1212.1485`:** `OA W2293226026 c=2` (`2018:1, 2013:1`), `OCv2=0`, **`S2 /citations 200: 2/2`** = `CSR 2013` (`10.1007/978-3-642-38536-0_35`) + Huu-Vu Nguyen 2018 PhD thesis (`10.70675/eb3db7e7ze485z44e9zbf59zde760c97c468`, CARET malware detection).
   - **`CSR 2013` (`10.1007/978-3-642-38536-0_35`):** `CR refby=8, upd=None`, `OCv2=7/7`, `OA W2276682279 c=11` (`2025:1, 2021:1, 2020:1, 2018:2, 2017:1, 2015:2, 2014:3`), **`S2 /citations 200: 11/11`**:
     - **4 arXiv citers directly `.src`-scanned** (all `0` hits on binary-`k` / `NEXPTIME` / closing Bansal–Demri's gap):
       1. `2411.06383` / *POPL 2025* (`10.1145/3704854`, Conrado et al., *Program Analysis via Multiple CFL Reachability* — bib only).
       2. `2010.11605` / *POPL 2021* (`10.1145/3434319`, Gutsfeld–Müller-Olm–Ohrem, *Automata and fixpoints for asynchronous hyperproperties* — bib only).
       3. `1709.09006` (Nguyen & Touili, *CARET analysis of multithreaded programs* — bib + commented-out comparison note).
       4. `1405.4399` (El-Zawawy & Alanazi, *trace simplifications* — bib only).
     - **7 non-arXiv citers checked by title/venue/web search:** La Torre–Napoli–Parlato (*MFCS 2014* `10.1007/978-3-662-44522-8_32` + Track B + *I&C 2020* `10.1016/j.ic.2020.104588`, scope-bounded multistack pushdown reachability), Roy Mennicke (*MFCS 2014* `10.1007/978-3-662-44522-8_37`, concurrent recursive temporal logics), Bollig–Grindei–Habermehl (*FMSD 2018* `10.1007/s10703-017-0282-y`) & Bollig 2015 book (realizability), Huu-Vu Nguyen 2018 PhD thesis (CARET malware detection).

5. **HAL, GitHub & Web:**
   - **HAL:** `1212.1485` (`0`), `Multi-CaRet` (`0`), `Bansal AND Demri` (`1`: `hal-03195088`, *CSR 2013*).
   - **GitHub:** `0` repos/issues for `"1212.1485"`; `repo:the-omega-institute/trureturing "pushdown"` (`4` unrelated VPD/action-menu issues); `"Multi-CaRet"` returns code-editor multi-caret FPs (`opencode`, `wxnotepad`, `SharpForge`).
   - **`search_web`:** 6 queries (incl. `1212.1485`/`TR2012-949`, Bansal–Demri 2012–2026, `kshitij.io`, Demri 2013–2026, `CSR 2013`, La Torre/Madhusudan/Parlato/Atig/Lal/Reps/Qadeer/Rehof, Mennicke) → `0` resolutions of binary-`k` `Multi-CaRet` `BMC`.

## Disclosed Gaps / Limitations (for Gate 3 / Pro audit)
- **`HAL` `BD-csr13.pdf`:** returned a `12,542B` HTML page (bot shell, not bypassed), so it is unverified whether the 13-page *CSR 2013* VoR kept the exact `section-conclusion.tex` binary-`k` sentence (`arXiv:1212.1485v1` / `NYU TR2012-949` retain it verbatim; verify `CSR 2013` VoR if accessible at Pro audit).
- **Non-arXiv citer full texts not read:** `La Torre–Napoli–Parlato` (*MFCS 2014* / *I&C 2020* `10.1016/j.ic.2020.104588`), `Mennicke` (*MFCS 2014* `10.1007/978-3-662-44522-8_37`), `Nguyen` (2018 PhD thesis).
- **Minor API/network notes:** `ZN("TR2012-949")` timed out; `HX` DNS unreachable; `OA filter=cites:` `429` (fully covered by `S2 11/11` == `OA c=11`!).
