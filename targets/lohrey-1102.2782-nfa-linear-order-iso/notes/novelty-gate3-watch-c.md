# Gate 3 Final Novelty Clearance (`watch-c`) — `targets/lohrey-1102.2782-nfa-linear-order-iso`

- **Timestamp (UTC):** `2026-12-05T08:44:00Z`
- **Watcher:** `watch-c`
- **Target:** `targets/lohrey-1102.2782-nfa-linear-order-iso` (Lohrey–Mathissen *ICALP 2011* / *Inf. Comput.* 2013 / `arXiv:1102.2782` §4.7 & §5 Table 2: isomorphism of NFA-represented regular linear orders $(L(\mathcal{A}_1); \le_{\mathrm{lex}}) \cong (L(\mathcal{A}_2); \le_{\mathrm{lex}})$ is $\mathsf{EXPTIME}$-complete under logspace reductions, even over binary $\{0 < 1\}$)
- **Prior Gates:** Gate 2 PASS (`watch-c`, [novelty-gate2.md](novelty-gate2.md)), Checker PASS (`check-8`, [check-8.md](check-8.md)), Blind Pro Audit PASS (`audit-9`, [AUDIT.md](../AUDIT.md), 0 blocking defects).
- **Verdict:** **PASS — GATE 3 FINAL NOVELTY CLEARANCE CONFIRMED (ready for publication/reporting).**

## Gate 3 Delta Checks (`2026-12-05T08:43Z–08:44Z`)

1. **Git Upstream Sync:**
   - `git fetch origin && git log HEAD..origin/main --oneline` -> `0` commits ahead on `origin/main`; `0` collisions with `lohrey-1102.2782-nfa-linear-order-iso`.
2. **Live `isitsolved.com` Lookup (`tools/isitsolved_watch.py`):**
   - Queries: `"1102.2782"`, `"Lohrey"`, `"Mathissen"` -> `counts={}` (`0` hits); `"linear order"` & `"order isomorphism"` -> `0` hits on regular linear-order isomorphism.
3. **Local Watch Snapshots & `arXiv`/`eccc` Delta (post-Sweep 7, `watch2_sweep.py`):**
   - `tools/novelty_grep.py "1102.2782" "Lohrey" "Mathissen" "linear order"` -> `0` relevant hits (Markus Lohrey's `arXiv:2612.04549v1` is on permutation-group diameter; all other `linear order` hits are unrelated).
   - `watch2_sweep.py` (`1486` targets scanned) -> `0` hits on `lohrey-1102.2782-nfa-linear-order-iso`.
4. **Targeted 2020–2026 Literature Check:**
   - Google Scholar / Web searches (`"1102.2782" OR "Lohrey" "Mathissen" "regular linear order" OR "order isomorphism" 2024..2026`, `"Isomorphism of regular linear orders" OR "linear orders" "NFA" "EXPTIME" 2020..2026`) + prior Gate 2 audit of Lohrey DBLP through Dec 2026 -> `0` prior resolutions.
