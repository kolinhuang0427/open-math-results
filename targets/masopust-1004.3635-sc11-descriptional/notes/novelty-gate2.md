# Gate 2 Novelty Receipt — `masopust-1004.3635-sc11-descriptional`

- **Checked UTC:** `2026-12-12T03:34:30Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 valid prior constant `(N, C)` bounds for `SC^eps(1, 1) = RE` found across all checked sources; see broken 2017 PJST claim refuted below)
- **Exact Target:** Masopust (`arXiv:1004.3635v1`, Apr 2010, §1 & Conclusion p. 11): universal finite bounds `(N_0 = 329, C_0 = 430)` on nonterminals and conditional productions for `SC^eps(1, 1) = RE` (independent of `L`, `T`, and `|T|`).

## Sources & Exact Queries

1. **Authoritative State-of-the-Art Survey Table (`arXiv:2411.15338v1`, Nov 2024, Fernau–Kuppusamy–Raman, Table 1 p. 5):**
   - Directly extracted Table 1 (`SCM(i, j; n; m, l, s) = RE` at `l = 1`):
     - `(1, 1)`: **`(*, *)`** (`s = 0`, `[13]` Cor. 1 — unbounded nonterminals and conditional productions!).
     - `(2, 1)`: `(9, 8)` (`s = 0`, `FKOR21`), `(7, 6)` (`s = 3`, `FernauKO25` `[8]`).
     - `(3, 1)`: `(7, 7)` (`s = 0`, `FKOR21`), `(6, 6)` (`s = 4`, `FernauKO25` `[8]`).
     - `(6, 3)`: `(4, 18)` (`s = 15`, `FernauKO25` `[8]`).
   - Confirms neither `FKO18` (`10.1007/978-3-319-94418-0_18`), `FKOR21` (`10.3233/fi-2021-2056`), nor `FernauKO25` (`10.3233/com-220427`, *Computability* 14(1):3–16, 2025) proves finite `(N, C)` bounds at degree `(1, 1)`!
2. **Sept 2026 Preprint Check (`arXiv:2609.14181v1`, Fernau–Jain–Richter–Stephan–Turetsky, PDF scanned):** studies unbounded-degree SSCGs (`3` NTs), `0` mentions of `SC(1,1)` or degree-`(1,1)` constant bounds.
3. **Citation Tracking (`OC` + `CR` + `OA`):**
   - `10.1016/j.ipl.2009.10.002` (*Okubo 2009*, `OC=15, OA=17`), `10.1016/j.ipl.2007.05.002` (*Masopust–Meduna 2007*, `OC=9, OA=11`), `10.1007/978-3-319-94418-0_18` (`OC=7, OA=12`), `10.3233/fi-2021-2056` (`OC=2`), `10.3233/com-220427` (`OC=0, OA=0`), `10.1016/j.tcs.2025.115586` (*TCS 1060*, Jan 2026, abstract confirmed: non-simple rule counting / `6` cond, `7` NTs at degree `(2,1)` etc., NOT `(1,1)`), `10.1007/978-3-031-64309-5_16` (*DCFS 2024*, *Counting Simple Rules*), `10.1007/978-3-030-81508-0_2` (*Parsimonious CC*).
4. **Refuted Flawed Claim Inspected Visually (PNG pp. 2–3):**
   - **Oladele & Yusuf (Nov 2017)**, *"Generative Power of Context-Conditional Grammars"*, *Pacific Journal of Science and Technology* 18(2):128–131 (`akamai.university/.../pjst18_2_128.pdf`; **NOT** cited even by Oladele's own `FKO18`/`FKOR21`/`FernauKO25` papers) claims degree `(1, 1)` with `7` NTs and `5` conditional rules: `(A->A', {}, {A'})`, `(B->B', {}, {B',B''})`, `(A'->eps, {B''}, {})`, `(B'->B'', {}, {B''})`, `(B''->eps, {}, {B'})`.
   - **1-line fatal bug:** From `AB` (no `ABBBA` anywhere), `AB -> A'B -> A'B' -> A'B'' -> B'' -> eps`; in fact it deletes *arbitrary non-adjacent* `(A, B)` pairs anywhere in the sentential form (`L(G_2) != L(G_1)`!). Thus it does **not** solve the problem.
5. **Local Watch Snapshots (`456` files), `isitsolved`, `ECCC 2026`, `arXiv` API:**
   - Snapshots: `0` relevant hits (only sibling `masopust-1208.5002-dpda-alphabet-hierarchy`).
   - `isitsolved`: `"1004.3635"`, `"Masopust"` -> `counts={}`; `"semi-conditional"` -> `0` relevant.
   - `ECCC 2026`: `0` on all 3.
   - `arXiv` API (`all:"semi-conditional" AND all:"grammar"`): `total_results=3` (`2609.14181`, `2411.15338`, `1004.3635`).
6. **Web Search (`google_search`, 8 queries across two batches):** `0` valid prior proofs of finite `(N, C)` bounds for `SC^eps(1, 1) = RE`.

## Uncovered Gaps

- `S2` returned HTTP `429` on `1004.3635`.
- Full paywalled PDFs of `TCS 1060` (`10.1016/j.tcs.2025.115586`, Jan 2026) and `FernauKO25` (`10.3233/com-220427`) not read in full (though `2411.15338` Table 1 already tabulates `FernauKO25` `[8]` directly!).
- `gh search code` in HTTP `429` cooldown (`~03:30 UTC`).
- X/Twitter not directly browsed (web search only).
