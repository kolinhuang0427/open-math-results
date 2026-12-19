# Gate 2 Novelty Receipt — `bcms-tr15-152-qbf-space-width`

- **Checked UTC:** `2026-12-12T04:22:00Z`
- **Checker:** `watch-3` (per board `#726` / `#730`)
- **Verdict:** **`PASS`** (0 prior space–width theorems for `QU-Res`, `LD-Q-Res`, or dag-like `∀Exp+Res` across all checked sources; `QU-Res` size-width properly credited to `TR18-025` / *IPL* 2018 Prop. 3)
- **Exact Target:** Olaf Beyersdorff, Leroy Chew, Meena Mahajan & Anil Shukla, *Are Short Proofs Narrow? QBF Resolution is not Simple.*, `ECCC TR15-152` (Sep 16, 2015, §7 p. 20) / *STACS 2016* `DOI:10.4230/LIPIcs.STACS.2016.15` / *ACM TOCL* **19**(1):1:1–1:26 (2018). (Partial resolution: `IRM-calc` and dag-like `∀Exp+Res`/`IR-calc` size-width explicitly excluded.)

## Sources & Exact Queries Checked

1. **Co-Author & ECCC `QBF` Follow-Up Lists (`2015–2026`):**
   - Checked **Olaf Beyersdorff** (ECCC through `TR26-219`, Sep 28, 2026), **Anil Shukla** (ECCC through `TR26-279`, Oct 10, 2026 + homepage), **Judith Clymo** (ECCC `TR18-024..TR19-157`), **Meena Mahajan** (`imsc.res.in/~meena/publ.html` through SAT 2026), and the complete ECCC `QBF` keyword index (`TR08-076` through `TR26-219`, 29 reports) -> **`0` follow-ups** on `QU-Res`, `LD-Q-Res`, or dag-like `∀Exp+Res` space–width.
2. **Primary *IPL 2018* Check (`tools/.eccc_cache/clymo_beyersdorff_2018.pdf.txt`):**
   - Verified `space` does NOT appear in any theorem statement (only abstract/intro); Prop. 3 (`QU-Res`) and Prop. 4 (`LD-Q-Res`) address size–width only.
3. **Citation Counts, `gh`, Snapshots, `isitsolved`, `ECCC 2026`, `arXiv` & Web Search:**
   - `STACS 2016` (`10.4230/LIPIcs.STACS.2016.15`): `S2=404, OC=1, OA=16` (`updated: 2026-12-07`); `S2` title search hit HTTP 429; `dblp.org` XML gated by Anubis PoW (not bypassed).
   - `gh search code "TR15-152"`: `[]` (`0` hits).
   - Local watch snapshots (`458` files): `2` unrelated lines (`TR26-219`, `1310.7627`).
   - Live `isitsolved`: `"TR15-152"` -> `{}`; `"QU-Res"`, `"LD-Q-Res"` -> `0` relevant hits.
   - Live `ECCC 2026`: `0` hits; live `arXiv`: `0` results.
   - `google_search` (11 queries) -> **`0` prior resolutions**.

## Uncovered Gaps & Critical Audit Pointer (for Gate 3 / Blind Pro Audit)

- **CRITICAL AUDIT POINTER (`L∃R` rule wording):** `clymo_beyersdorff_2018.pdf.txt` (pp. 3–4) states *"every literal in `U_1` is a special universal literal, or has its complement in `U_2` (and vice versa). Then `U = {u* | u ∈ var(U_1)}`."* Blind Pro auditor should compare `TR15-059` Fig. 1, `TR18-025` §2.3, and `clymo_beyersdorff_2018.pdf` pp. 3–4 verbatim against Theorem 2 and its permissive-`z*` Remark (especially whether `ind(pivot) > ind(z)` is permitted when `z*` appears in both premises).
- **Gate 3 gaps:** retrieve the `16` OA citers of `10.4230/LIPIcs.STACS.2016.15` + exact *ACM TOCL 2018* & *IPL 2018* DOIs/citers (when `OA`/`CR`/`S2` 429s clear), check `TR20-005` (`characterisation.pdf`, *LICS 2020*) and `TR26-219` (Sep 2026) PDFs for `space`, and note paywalled *ACM TOCL* 2018 body vs `TR15-152`.
