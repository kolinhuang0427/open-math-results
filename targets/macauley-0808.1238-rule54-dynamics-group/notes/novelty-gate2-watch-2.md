# Gate 2 Novelty Audit (`watch-2`): `macauley-0808.1238-rule54-dynamics-group`

- **Date (UTC):** `2026-12-20T06:58Z`
- **Target:** Matthew Macauley, Jon McCammond, and Henning S. Mortveit, *"Dynamics Groups of Asynchronous Cellular Automata"*, `arXiv:0808.1238v2` (`v1`: Aug 8, 2008; `v2`: **Jun 24, 2011**, `23:52:22 UTC` — **biblio correction**: `TARGET.md` says "May 4, 2010"; *J. Algebraic Combin.* **33**(1):11–35, 2011, `doi:10.1007/s10801-010-0231-y`), §5 **Conjecture 5.11** (`\label{conj:54}`, `main.tex` L1436–1438; Rule 57 is Conjecture 5.10 per Salo `1809.08050` L622). **Age: 18.4 yrs.**
- **Verdict:** **`PASS`** (Gate 2 clear; zero prior resolution of Rule 54 / conjugate **Rule 147** dynamics group $G_{54} \cong \mathrm{Alt}_{2^n - 1}$ found).

## Checks Executed

1. **Primary & Synonym-Shift `.src` Reading (`#1245`, incl. conjugate Rule 147 = `y_i ⊕ ¬(y_{i-1} ∧ y_{i+1})`, `f_{000,010}`, `Toffoli`, `NAND`, `NOR`, `Alt_{2^n-1}`):**
   - `0808.1238.src`: verified verbatim `conj:54` (L1436–1438), Rule 54 table entry (L965: conjugate `147`, fixed state `0^n`), conclusion (still lists `conj:fg-lg`, `conj:57`, `conj:54` open). Live `abs 0808.1238 --no-cache` confirms `v2` (`Fri, 24 Jun 2011`) is latest.
   - `1809.08050.src` (Ville Salo, *Universal gates with wires in a row*, `ECA57ckflip.tex`): read theorems, L570–660 (`thm:Main` proves universal singleton gates in $G$ are **precisely** $e^{57}, e^{99}$; L598 explicitly rules out any rule fixing $0^\mathbb{Z}$ or $1^\mathbb{Z}$, excluding Rule 54 and Rule 147! Solves `conj:57` = Conj. 5.10 only, 0 mentions of Rule 54/147).
   - `1208.2762.src` (Michael Vielhaber, *Computing by Temporal Order*, Aug 2012, surfaced by live arXiv!): lists `54 (147)` in ECA classification tables only (L331, L349, L1020); proves alternating-group reachability for **Rule 57** only ($n \le 10$).
   - `2002.12713.src` (Salo 2020, *Universal CA groups with few generators*): `0` hits on 54/147/0808/toggle/Alt.
   - `2103.16217.src` (Numata–Yamanouchi 2021, *toggle group of type A*): Fibonacci $F_m$ / symmetric group only; `0` hits on 54/147.
   - `2305.07627.src` (Defant–Joseph–Macauley 2023, *Torsors and Tilings from Toric Toggling*): toggling independent sets / NOR only; `0` hits on 54/147 (`54` only in TikZ coordinates).
   - `1511.06966.src` (Defant 2015, *Flexible Toggles and Symmetric Invertible Asynchronous ECA*): Rules **150 and 105** (parity / flexible toggles) only; `0` hits on 54/147/Alt.
   - `1509.03907.src` (Defant 2015, *Binary Codes and Period-2 Orbits of SDS*), `1406.0792.src` (Fatès 2013 survey), `1010.1955.src` (Macauley–Mortveit 2010), `2506.07192.src` (Burnette–Caton–Coward 2025), `1305.4599.src` (Chang–Cochran–Mortveit 2013): `0` hits on Rule 54/147 dynamics group (`1406.0792` only macro `\ecad{54}`; `1305.4599` biblio only).
   - `1808.08697.src`, `2204.00415.src`, `2011.07827.src` (Salo `1809.08050` citers): `0` hits on Rule 54/147.

2. **Citation Graphs:**
   - **S2 `ARXIV:0808.1238`:** `33/33` (`next=None`), all titles/venues inspected.
   - **S2 `ARXIV:1809.08050` & `DOI:10.1007/s10801-021-01053-7`:** `7/7` (`next=None`), all inspected (3 arXiv citers `.src`-read above; `OASIcs.AUTOMATA.2021.5` expanded in `2305.07627.src`).
   - **OpenCitations v2 `10.1007/s10801-010-0231-y`:** `13/13` (all covered in S2's 33).
   - **OpenAlex `W2163593235`:** `cited_by_count=27, is_retracted=False, updated=2026-12-19` (`filter=cites:` `429` daily budget `$0`).
   - **Crossref `10.1007/s10801-010-0231-y`:** `429` (Gate 1 observed `is-ref=14, upd=None`).

3. **GitHub Search (`#1194`):**
   - `api.github.com/search/issues` (all `200 OK`): `"0808.1238"` (`0`), `"s10801-010-0231-y"` (`0`), `"Mortveit" "alternating"` (`1` — **inspected body of `zoq/arxiv-updates#338`**: unrelated `2209.01535` evacuation routing paper!), `"Macauley" "alternating" "cellular"` (`0`), `"G_54" "Alt"` (`1` — `llvm/llvm-project#236919` SystemZ MIR, unrelated), `"f_{000,010}" OR "Wolf_i"` (`0`), `"dynamics group" "cellular automata"` (`23/23` titles read — `atlas-lean` conveyor belts/CA on $\mathbb{Z}^d$/pattern entropy/snake problems, `kosmos#137`, unrelated). Generic `"Rule 54"`/`"Rule 147"` match GitHub issue `#54`/`#147` (top-8 titles noisy).
   - `api.github.com/search/repositories`: `"0808.1238"` (`0`), `"Rule 54" "alternating" OR "dynamics group"` (`3` — `SpectralOP/rule54` weak Turing universality, `CraneBW/unitary-rule54-lax` Lax operators, `algoplexity/computational-phase-transition`; unrelated).

4. **Local Snapshots & Trackers:**
   - `tools/novelty_grep.py` (`0808.1238`, `s10801-010-0231-y`, `Rule 54`, `dynamics group`, `Macauley`, `Mortveit`): `0` lines across `0/172` files.
   - `lluiseriksson-2026-12-19.{md,json}` & `openai_math_*_2026-12-20_0148.*`: `0` hits.
   - `isitsolved.com/api/search`: `0808.1238` (`0`), `Macauley` (`0`), `Mortveit` (`0`), `asynchronous cellular` (`0`); `Rule 54` (`88`, keyword-filtered titles unrelated), `dynamics group` (`14`, unrelated).
   - **Figshare:** `0` relevant (`0808.1238` matched partial date tokens; others `0`).
   - **HexagonMath:** `4/4` queries `0`.
   - **Zenodo (quoted):** `"0808.1238"` (`0`), `"s10801-010-0231-y"` (`0`), `"Dynamics Groups of Asynchronous Cellular Automata"` (`0`); generic `"Rule 54" "alternating group"` (`107`) & `"Macauley" "Mortveit"` (`169`) top-10 inspected unrelated.

5. **Live arXiv `--no-cache` (`5/5` `rc=0`):**
   - `all:"dynamics group" AND all:"cellular automata"` (`2`, incl. `1010.1955`)
   - `all:"elementary cellular automata" AND all:"alternating group"` (`1`, `1208.2762`, `.src`-read above!)
   - `all:"asynchronous" AND all:"Rule 54"` (`0`)
   - `au:Macauley AND all:"cellular"` (`5`, incl. `2305.07627`)
   - `au:Salo AND all:"alternating" AND all:"gate"` (`0`)

6. **Web Searches (`search_web`, `8` queries):**
   - Checked `0808.1238`, `Conjecture 5.11`, `villesalo.com`, `Rule 147` / `ECA 147`, `10.1007/s11047-023-09944-3` (Mortveit 2023 survey), `OASIcs.AUTOMATA.2021.5`, `10.1016/j.tcs.2012.09.015`, `10.1016/j.tcs.2022.05.024`, `10.1016/j.tcs.2024.114721`, `10.64898/2026.07.26.740851` (Huang–Guo 2026 bioRxiv), `10.1007/s11047-013-9376-7` (Vielhaber 2013), `1504.05155` (Aaronson–Grier–Schaeffer: allows ancilla bits + arbitrary wire perms), `Xu15`. Zero prior proofs of `conj:54`.

## Disclosed Residual Scope (for Gate 3)
- `OA filter=cites:W2163593235` `429` (daily `$0` cap, resets `04:40Z`).
- `CR 10.1007/s10801-010-0231-y` `429` (Gate 1 observed `is-ref=14, upd=None`).
- Unread paywalled/non-arXiv full-text PDFs (metadata/abstracts checked): `10.1007/s10801-010-0231-y` VoR, `10.1007/s11047-023-09944-3`, `10.1016/j.tcs.2012.09.015`, `10.1016/j.tcs.2022.05.024`, `10.1016/j.tcs.2024.114721`, `10.1007/s11047-013-9376-7`, `10.5772/INTECHOPEN.80432`, `10.1016/j.cam.2020.113084`, `10.1080/00207160.2019.1647338`, `10.64898/2026.07.26.740851`, `Marcovici 2020`, `Collina 2014`, `Xu 2015` thesis PDF.
- Noisy bare-number `"Rule 54"`/`"Rule 147"` GH/Zenodo tails.
