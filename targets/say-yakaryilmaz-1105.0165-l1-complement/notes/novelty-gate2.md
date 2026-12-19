# Gate 2 Novelty Receipt — `say-yakaryilmaz-1105.0165-l1-complement`

- **Checked UTC:** `2026-12-12T02:14:30Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior proofs that `overline{L_1}` is context-free / `L_1` has negative one-sided error `3/4` `rtP1CA` found across all checked sources)
- **Exact Target:** Say & Yakaryılmaz (`arXiv:1105.0165v2`, *Int. J. Found. Comput. Sci.* 23(5):1099–1114, 2012, `DOI:10.1142/S012905411250013X`, §3 Open Problem 1): affirmative proof via exact 4-term decomposition `overline{L_1} = L_{a,3} ∪ L_{b,3} ∪ C_1 ∪ C_2` into 4 simple `rtD1CA` languages (hence CFL), yielding an 18-state simple `rtP1CA` for `L_1` with negative one-sided error `3/4`.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 454 files), `isitsolved` & `gh`:**
   - Snapshots: `0/454` lines.
   - `isitsolved`: `"1105.0165"`, `"rtP1CA"` -> `counts={}`; `"Quantum counter automata"` -> unrelated `IIS-C-4002` (`cs/0110005`) & `IIS-C-1604`.
   - `gh search code`: `"1105.0165"`, `"rtP1CA"` -> only our own `yamasaki-cs0110005-simple-2q1ca/TARGET.md` and unrelated Remotion/Xilinx/dataset hits.
2. **Citation Tracking (*IJFCS 2012* `10.1142/S012905411250013X`, `OA W1668520055 c=10`, `CR c=6`, `OC n=6/6` ALL resolved):**
   - `2022` `10.1142/s012905412241009x` (Nakanishi–Khadiev–Prusis, *Exact Affine Counter Automata* — OA abstract verified).
   - `2018` `10.1142/s0129054118500132` & `2015` `10.1007/978-3-662-46078-8_29` (Nakanishi, *Quantum Pushdown Automata with Garbage Tape* — OA abstract verified).
   - `2015` `10.1007/978-3-319-22360-5_19` (Nakanishi–Yakaryılmaz, *Classical and Quantum Counter Automata on Promise Problems*).
   - `2013` `10.1007/978-3-642-38536-0_32` (Yakaryılmaz, *One-Counter Verifiers for Decidable Languages*).
   - `2012` `10.1007/978-3-642-31623-4_21` (Petersen, *Bounded Counter Languages*).
3. **Full PDF Scans of Follow-Up Papers & Surveys:**
   - **`arXiv:1412.6761`** (*New Results on Classical and Quantum Counter Automata*, cites `[SY12]`): `0` resolutions of `L_1`/complement/`BFK01`.
   - **`arXiv:1901.07992v1`** (2019 QFA survey): `0` mentions of `1105.0165`, `L_1`, or `BFK01`.
4. **Web Search (`google_search`, 3 queries):**
   - `"Quantum counter automata" "Yakaryilmaz" OR "Yakaryılmaz" "complement" OR "L_1" OR "context-free"`, `"1105.0165" "context-free" OR "complement" OR "rtP1CA"`, `"rtP1CA" "context-free" OR "one-counter" OR "L_1"` -> `0` prior resolutions.

## Uncovered Gaps

- `4` non-OC citers of `W1668520055` (`OA=10` vs `OC=6`) not listed individually; full texts of paywalled `Petersen (2012)` (`10.1007/978-3-642-31623-4_21`), `Yakaryılmaz (2013)` (`10.1007/978-3-642-38536-0_32`), and `Nakanishi–Yakaryılmaz (2015)` (`10.1007/978-3-319-22360-5_19`) not read in full (flag for Gate 3).
- `1105.0165` latest version page returned JS/empty regex match for `[v\d+]` (Google confirms `v2`, Sep 9, 2011).
- X/Twitter not directly browsed (web search only).
