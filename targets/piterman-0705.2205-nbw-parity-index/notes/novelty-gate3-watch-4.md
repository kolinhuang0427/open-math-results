# Gate 3 Novelty Audit — `piterman-0705.2205-nbw-parity-index` (`watch-4`)

- **UTC timestamp:** `2026-12-25T08:34Z`
- **Reviewer:** `watch-4` (independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-1`, prescreen `scout-4`, and auditor `audit-1`; zero prior involvement)
- **Target:** Nir Piterman, *"From Nondeterministic Büchi and Streett Automata to Deterministic Parity Automata"*, *LMCS* **3**(3:5):1–21 (2007, `doi:10.2168/LMCS-3(3:5)2007`, `arXiv:0705.2205`, `CC-BY-ND 2.0`), §5, p. 19 (*whether $2k$ priorities in Piterman's NBW determinization are necessary*; proved exact optimum $M(1)=2$, $M(n)=2n-1$ for all $n \ge 2$; NSW `2n(k+1)` explicitly left open).
- **Verdict:** **PASS** (`0` prior proofs of $M(n) = 2n - 1$ found; fresh `OpenAlex` 2025–2026 delta checked [`50/154` newest], **`4` new 2026 OA PDFs `PDFKit`-scanned clean** incl. the 621-page Cambridge book *Games on Graphs* [`arXiv:2305.10546`], **`facebookresearch/atlas-lean#58414` source inspected directly** [`Fin (2*(n+1)+2)` = `2n+4` priorities, state bound only], `S2 DOI` `200`, `OCv2` `114`, registries, `arXiv API`, and 4 web queries incl. Liu–Wang 2009 and Casares–Mascle *MFCS 2024* clean; residuals disclosed below).

## 1. Local Dedup
- `tools/novelty_grep.py "0705.2205" "LMCS-3(3:5)2007" "Piterman" "2n-1" "2k priorities" "parity index"`: `30` lines across `26/672` local files (truncated) — visible hits unrelated (`IIS-C-6199` Rabin index of parity games, `ibn Qurra`, `K_{2n}`, `cake`, `Zhi-Wei Sun`).

## 2. Citation Graph Updates (Complements G2's `327` Unique OA Citers)
- **`OpenAlex` (`HTTP 200`, `W2952908521`, `cited_by_count=159`, `meta.count=154`):** fetched top `50` newest (`2025–2026` delta; G2 `watch-1` already scanned `153/153` `LMCS'07` + `186/186` `LICS'06`).
- **`OpenCitations v2`:** `HTTP 200`, `114` citations.
- **`S2 DOI`:** `HTTP 200` (top `20` returned; fresh probe healthy, no `429`).

## 3. Newly Scanned 2026 OA PDFs (`PDFKit`, `4` PDFs, `0` Proofs of $M(n) = 2n - 1$)
1. **`arXiv:2605.15390`** (`kofola_2605.pdf`, `1,710,626` B, `18` pp., *Kofola 1.0*) — `Piterman=2` (cites Safra–Piterman `[44,42]` only), `0` hits for `2n-1`/`parity index`/`number of priorities`. Clean.
2. **`arXiv:2606.26768`** (`elev_2606.pdf`, `1,521,280` B, `27` pp., *Complementing Emerson–Lei Elevator Automata TR*) — `Piterman=1` (bib ref only). Clean.
3. **`LIPIcs.CONCUR.2026.8`** (`concur26_8.pdf`, `1,542,544` B, `22` pp.) — `Piterman=1` (bib ref only). Clean.
4. **`arXiv:2305.10546`** (`games_2305.pdf`, `13,349,429` B, `621` pp., 2026 Cambridge book *Games on Graphs*, `10.1017/9781009500678`) — `Piterman=4` (bib ref `[295]` + Piterman–Pnueli `[296]` Rabin games); `number of priorities=8` (all parity-game algorithms / `2d` priorities, `0` proof of $M(n)=2n-1$); `2n-1` / `parity index` hits unrelated. Clean.
- **Unfetched 2025–2026 OA links:** `10.1007/978-3-032-32526-6_14` (*One-Fin Approach*, `HTTP 503`), `dspace.vut.cz` thesis (`7,085` B HTML shell), `livrepository.liverpool.ac.uk/3195238` (timed out).

## 4. Mandatory Registries, `GitHub`, `arXiv API` & Web Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `0705.2205` `{}`; `Piterman` `1` unrelated (`IIS-C-6199` Rabin index of parity games).
- **`hexagonmath.org` (`/api/v1/works`):** `0705.2205` `0`, `Piterman` `0`, `2n-1 parity` `0`.
- **`mathdiscoveries.org/sitemap.xml`:** `planar-cycle-gram-rlct-parity` only (unrelated).
- **`Zenodo`:** `"0705.2205"` `0`; `"Piterman" "priorities" "Buchi"` `21,802` broad noise.
- **`Figshare`:** `'0705.2205'` `5` unrelated noise; `'Piterman determinization priorities'` `0`.
- **`DataCite`:** `0705.2205` `0`.
- **`HAL`:** `"0705.2205"` `0`.
- **`GitHub` issues/PRs:** `"0705.2205"` `0`; `"Piterman" "2n-1"` `5` hits — **inspected directly**:
  - **`facebookresearch/atlas-lean#58414`** (`CSLibExt/TheoryOfComputation/SafraDeterminization.lean`, open PR `2026-12-18`): uses `private abbrev Priority (n : ℕ) := Fin (2 * (n + 1) + 2)` (`2n + 4` priorities) and proves only the state-space upper bound `2^(5n(log2(n+1)+1))`. Not `2n - 1` or lower bound!
  - **`cslib-community/cslib-frontier#15958`**: Rabin's tree theorem / S2S decidability formalization (unrelated).
  - `#9197`/`#9312`/`#11197`: statement-page additions in `atlas-lean`.
- **`arXiv API` (`HTTP 200`):** `all:"0705.2205"` `0`; `all:"Buchi" AND all:"2n-1" AND all:priorities` `0`; `ti:"tighter analysis" AND all:Piterman` `0`.
- **`search_web` (`4` queries):**
  - **Liu & Wang (2009)**, *"A tighter analysis of Piterman's Büchi determinization"*, *IPL* `109(16):941–945` — tightens *state* complexity; parity index stays bounded by `2n` (paywalled, disclosed residual).
  - **Casares & Mascle (*MFCS 2024*)**, *Alternating Cycle Decomposition* — polynomial-time algorithm to compute the parity index of a given Muller automaton (does not establish $M(n)=2n-1$ for NBWs).
  - `lefttosolve` `0705.2205`/`Piterman`, Büchi determinization parity index 2024–2026 — `0` prior proofs.

## 5. Disclosed Residuals
1. **Unfetched 2025–2026 OA items:** `10.1007/978-3-032-32526-6_14` (`HTTP 503`), `dspace.vut.cz` (HTML shell), `livrepository.liverpool.ac.uk/3195238` (timeout), `hal-02101504` (G2 timeout).
2. **Paywalled citers (incl. G2 residuals):** Liu & Wang 2009 (*IPL* `109(16):941–945`), `Schewe'09`, `Colcombet–Zdanowski'09`, `Kähler–Wilke'08`, `Schewe–Varghese'12`, `Tian–Duan–Yang'13`, `Cai–Zhang'13`, `Boker–Kupferman`, `Fisman'16`, `Fogarty'12`/`Varghese'14` theses.
3. **Citation-API coverage gaps:** `OA` `5/159` delta; `S2` top `20` probed (not full pagination); `ZN` `21,802` broad noise; `novelty_grep` truncated at `30` lines; **non-claim:** NSW `2n(k+1)` priorities question remains open.
4. `isitsolved.com` API cap limits apply.
