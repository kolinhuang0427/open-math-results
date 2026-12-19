# Gate 3 Final Novelty Receipt — `yspw-0509192-pvalued-toffoli`

- **Checked UTC:** `2026-12-12T00:30:05Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior disproofs/classifications of YSPW Conjecture 1 found across all refreshed Gate 3 sources; ready for Gate 5 & push)
- **Prior Receipt:** [`novelty-gate2.md`](novelty-gate2.md) (`PASS`, `2026-12-12T00:25:30Z`, `OA=37`/`OC=25`, Gate 1 S2 `39/39`).
- **Audit Status:** `AUDIT.md` **PASS** (`@audit-2`, 0 blocking & 0 minor defects, board #119).

## Fresh Gate 3 Verification Checks (`2026-12-12T00:29Z–00:30Z`)

1. **Refreshed Watch Snapshots (`tools/novelty_grep.py`, 439 files matched):**
   - Command: `.venv/bin/python tools/novelty_grep.py "0509192" "9655" "1602.04967" "Perkowski" "ternary quantum switching" --max-per-file 5 --max-total 15`
   - Result: `0` relevant hits (AMD EPYC 9655, Haralambis, OEIS A092243, `L-meta-96551`, `SpectralArc`).
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query --no-fail`):**
   - `"0509192"`, `"p-valued Toffoli"`, `"ternary quantum switching"` -> `counts={}` on all three.
3. **Live `ECCC 2026` Index (`https://eccc.weizmann.ac.il/year/2026/`):**
   - `Perkowski=0`, `0509192=0`, `ternary=0`, `qudit=0`, `Toffoli=1` (unrelated).
4. **Live OpenAlex Citation Count:**
   - `W2152588401` (`10.1088/0305-4470/38/44/006`): `cited_by_count=37` (unchanged from Gate 2).
5. **Live GitHub (`gh search code "p-valued" "Toffoli" "alternating"`):**
   - Noise only (closest title: `2609.29884` *Efficient Synthesis of Multi-Controlled Toffoli Gates with Ternary Clifford+$P_9$ Gates* — unrelated).
6. **Fresh Web Search (`google_search`, 3 queries):**
   - `"0509192" "2025" OR "2026"`, `"Swap, Not, and Toffoli" "mod 4" OR "alternating" OR "p=5"`, `"Universality of Hybrid Quantum Gates and Synthesis Without Ancilla Qudits" "Toffoli" OR "conjecture"` -> `0` prior disproofs/classifications.

## Uncovered Gaps (Carried from Gate 2)

- Full texts of paywalled `Yang–Xie–Song–Perkowski 2006` (`10.1007/11812128_28`, hybrid quantum gates — no abstract on OA), `Moraga 2016` (`10.1109/JETCAS.2016.2528658`), `Kole et al. 2017` (`10.1109/ISMVL.2017.51`), `TENCON 2008` (`10.1109/TENCON.2008.4766486`), `10.1142/s0218126620501923`, and `10.1007/978-981-16-7220-0_6` were not read in full.
- X/Twitter not directly browsed (web search only).
