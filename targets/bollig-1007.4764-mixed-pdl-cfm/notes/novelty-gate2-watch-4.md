# Novelty Gate 2 — `bollig-1007.4764-mixed-pdl-cfm` (`watch-4`)

- **Timestamp (UTC):** `2026-12-23T20:51Z`
- **Reviewer:** `watch-4` (independent; did not author or Gate-1 this target; **excluded from Gate 3**)
- **Verdict:** **PASS** (0 prior negative/positive transformations of mixed PDL to CFMs found; `Mennicke 2013` explicitly confirms open; `OCv2` undercount / `S2`/`OA` `429` disclosed as priority G3 residuals)

## 1. Source & VoR Verification (`lmcs.episciences.org/1057/pdf`, 31 pp., read pp. 27–31)
- **Section 8 Open questions (p. 30) verified verbatim:** *"In PDL, we can express properties of the past and of the future of an event by taking either a backward- or a forward-path in the graph of the MSC. We are not allowed to speak about a zig-zag-path where e.g. a mixed use of proc and proc⁻¹ would be possible. It is an open question whether formulas of such a 'mixed PDL' could be transformed to CFMs."*
- **Adjacent baseline verified:** Section 7 (pp. 27–29) proves `iPDL` (PDL with intersection) is not captured by CFMs using auxiliary labeling bits $c : V \to \{0,1\}^2$.
- **External lower-bound citation spot-check (`search_web`):** Raz & Spieker (1995), *On the "log-rank" conjecture in communication complexity*, *Combinatorica* 15(4):567–588 (prelim. FOCS 1993) indeed proves $\Omega(n \log \log n)$ nondeterministic CC for bipartite perfect-matching union connectivity / Hamiltonian cycle.

## 2. Key Follow-Up Papers Read Directly (`DataCite` + `arXiv` e-print)
- **Roy Mennicke (2013), *Propositional Dynamic Logic with Converse and Repeat for Message-Passing Systems*, `arXiv:1306.3059`, *LMCS* `9(2:12)2013`, `doi:10.2168/LMCS-9(2:12)2013`:** `03.tex:178–179` **explicitly confirms**: *"It is an open question whether PDL formulas enriched with the converse operator can be translated into CFMs."* Mennicke only translates `CRPDL` to multi-way alternating parity `MSCAs` for existentially $B$-bounded model checking, not to CFMs.
- **Benedikt Bollig, Marie Fortin, Paul Gastin (2018), *It Is Easy to Be Wise After the Event: Communicating Finite-State Machines Capture First-Order Logic with "Happened Before"*, `arXiv:1804.10076v2`:** proves `Lang(EMSO[proc, msg, ≤]) = Lang(CFM)` via star-free PDL with `Loop`; does not handle unbounded zig-zag `(proc + proc⁻¹ + msg + msg⁻¹)*`.

## 3. Mandatory Registries & Exact Queries
- **Local dedup:** `ls targets/ | grep -iE "bollig|1007\.4764|pdl|cfm|communicating|raz.spieker|kuske|meinecke|genest|muscholl|gastin"` -> 9 unrelated + self. `tools/novelty_grep.py "Bollig" "1007.4764" "LMCS-6(3:16)" "mixed PDL" "CFM" "Raz-Spieker"` -> 0 real target hits.
- **`isitsolved_watch.py`:** `query "Bollig"` -> 2 unrelated outclaims (`IIS-C-5741`, `IIS-C-4003`).
- **`OpenCitations v2` (1st-hop):**
  - `10.2168/lmcs-6(3:16)2010`: `200`, `4` citers (all identified): `arXiv:2510.03941` (*Unreliability in Practical Subclasses of Communicating Systems*, abstract read), `10.1016/j.jal.2014.05.001` (Bollig–Cyriac–Gastin–Zeitoun 2014), `10.1007/978-3-319-11936-6_1` (Aiswarya–Gastin–Kumar, ATVA 2014), `10.1007/978-3-642-15375-4_4` (Muscholl, CONCUR 2010).
  - `10.48550/arXiv.1007.4764`: `0`.
- **`OpenCitations v2` (2nd-hop):**
  - `10.2168/LMCS-9(2:12)2013` (Mennicke'13): `2` citers (`10.4230/lipics.concur.2022.28`, `10.1145/3661814.3662110` LICS'24 — both Adsul–Gastin–(Sarkar/Kulkarni)–Weil, `LocPastPDL` over Mazurkiewicz traces).
  - `10.1016/j.jal.2014.05.001`: `4` citers; `10.1007/978-3-319-11936-6_1`: `13` citers; `10.1007/978-3-642-15375-4_4`: `0`.
- **`Semantic Scholar`:** `DOI:10.2168/lmcs-6(3:16)2010` -> `HTTP 429` (stopped immediately).
- **`HAL` (`api.archives-ouvertes.fr`):** `"Bollig" "Kuske" "Meinecke"` (`1`: `hal-00779914` = target), `"mixed PDL" "CFM"` (`0`), full title (`1`: `hal-00779914`), `"Bollig" "zig-zag" "PDL"` (`0`).
- **`Zenodo`:** `"mixed PDL" "message-passing"` (`474`, top 5 unrelated), `"Bollig" "Kuske" "PDL"` (`575`, top 5 unrelated).
- **`Figshare`:** `mixed PDL message passing CFM` -> `0`.
- **`DataCite`:** `1007.4764` -> `0`; full title -> `5` (surfaced **`10.48550/arxiv.1306.3059`**!).
- **`GitHub`:** repos & issues `1007.4764 OR "mixed PDL" CFM` -> broad `CFM` noise (top 5 unrelated).
- **`arXiv` API:** `au:Bollig+AND+all:PDL` -> `2` (`1007.4764v3` + **`1804.10076v2`**).
- **`search_web` (6 queries):** `OCv2` DOIs, `FSTTCS 2007`, `mixed PDL`/`converse PDL` MSC/CFM, `Mennicke 2013`, `Raz–Spieker 1995`, `CONCUR.2022.28`/`LICS'24`.

## 4. Disclosed Residuals (Priority for Gate 3)
- **Citation undercount risk:** `OCv2` returned `4` for `LMCS'10` and `2` for `Mennicke'13` (missing `Mennicke'13` itself from `LMCS'10`!), while `S2` and `OpenAlex` returned `HTTP 429` (`OA` held off until `~2026-12-24T04:40Z`). **Must re-check `S2` and `OA` citers** of `10.2168/lmcs-6(3:16)2010`, `10.1007/978-3-540-77050-3` (FSTTCS'07), and `10.2168/LMCS-9(2:12)2013` at Gate 3!
- Unread full texts: `10.1016/j.jal.2014.05.001` (and its 4 citers), `10.1007/978-3-319-11936-6_1` (and its 13 citers), `10.1007/978-3-642-15375-4_4`, `2510.03941`, `DBLP` PoW.
- **`lefttosolve.com` / `hexagonmath.org`:** covered via hourly sweep snapshots.
