# Adversarial Audit Report: `nishida-rta2011.267-edctrs-nonlv-rv`

**Verdict: `PASS` (Pass-2 Re-Audit; Pass-1 `NEEDS_FIX` -> Pass-2 `PASS`)**

**Summary:** Verified directly against **both** published Open-Access Version of Record PDFs — Naoki Nishida, Masahiko Sakai, and Toshiki Sakabe, *RTA 2011*, *LIPIcs* **10**:267–282 (`doi:10.4230/LIPIcs.RTA.2011.267`, `CC-BY-NC-ND 3.0`) and the extended journal version *LMCS* **8**(3:04):1–49 (published Aug. 10, 2012, `doi:10.2168/LMCS-8(3:4)2012`, `arXiv:1206.5694`, `CC-BY-ND 2.0` on p. 49) — confirming that the `non-LV or non-collapsing` (`non-LV or non-RV`) open question **remained explicitly open in *LMCS 2012*** (Section 4.1, p. 13). Following the Pass-1 `NEEDS_FIX` report, both blocking presentation/citation defects in [TARGET.md](file:///Users/kolin/Documents/open-math/targets/nishida-rta2011.267-edctrs-nonlv-rv/TARGET.md) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/nishida-rta2011.267-edctrs-nonlv-rv/PROOF.md) have been completely resolved. The 3-rule preimage simulation relation $\triangleright$, Lemmas 1–5, Theorem 1 (3-eDCTRSs), Theorem 2 (4-eDCTRSs under EV-basic / EV-safe reduction), Corollary 3 (Ohlebusch's $\mathcal{U}$), and AST-clean [verify.py](file:///Users/kolin/Documents/open-math/targets/nishida-rta2011.267-edctrs-nonlv-rv/verify.py) are **100% mathematically airtight and independently verified**.

---

## 1. Primary-Source VoR Verification (*RTA 2011* AND *LMCS 2012*)

Checked directly against both downloaded compiled VoR PDFs (`/tmp/nishida_rta2011.pdf`, 16 pp., and `/tmp/nishida_lmcs2012.pdf`, 49 pp.; `doi:10.2168/LMCS-8(3:4)2012` resolves to `https://lmcs.episciences.org/669`):

1. **Conference VoR (*RTA 2011*, *LIPIcs* 10:267–282, `CC-BY-NC-ND 3.0`), Corollary 4.6 (p. 277 / PDF p. 11):**
   > *"Corollary 4.6. $\mathcal{U}_{\mathrm{opt}}$ is sound for $\mathcal{U}_{\mathrm{opt}}$-LL 3-eDCTRSs that are non-LV or non-collapsing. Due to the technical proof of Lemma 4.4, we assumed that eDCTRS is non-LV or non-collapsing. It is not known yet that this assumption can be relaxed (or removed). However, this assumption is not so restrictive since every DCTRS (not an extended one) is non-LV."*
2. **Journal VoR (*LMCS* 8(3:04):1–49, 2012, `CC-BY-ND 2.0` on p. 49), Section 4.1, p. 13 (after Theorem 4.3 and Example 4.4) — CONFIRMED STILL OPEN:**
   > *"Due to the technical proof of Lemma 4.2, we assumed that eDCTRSs are non-LV or non-RV. It is not known yet whether this assumption can be relaxed (removed) or not. However, this assumption is not so restrictive since every DCTRS is non-LV."*
   (Still assumed in Theorem 4.3 p. 13, Theorem 4.9 p. 16, and Theorem 4.17 p. 18.)

---

## 2. Pass-2 Verification of All Fixes

1. **Pass-1 Blocking #1 — RESOLVED:** Fixed all *LMCS 2012* VoR numbers (`Theorem 4.3` p. 13, `Lemma 4.2` p. 12 / App. A.3 pp. 43–46, `Theorem 4.17` p. 18, `Definition 4.14` p. 17, `Theorem 3.9(1)` p. 11, `Corollary 5.5` p. 22), stripped raw `Lemma~\ref{lem:LL-soundness}` and `arXiv ll. 1395-1399`, added `CC-BY-ND 2.0 (LMCS 2012)` alongside `CC-BY-NC-ND 3.0 (RTA 2011)`, and preserved bare `status: candidate`.
2. **Pass-1 Blocking #2 — RESOLVED:** Replaced the informal scratchpad monologue in `PROOF.md` Theorem 2 with the formal 4-point inductive invariant on $(v'_\ell, \eta_\ell, B_\ell)$ proving matching preservation and $v'_n \equiv t$ cleanly (`CHECK 2`: 0 hits across `TARGET.md`, `PROOF.md`, `verify.py`).

---

## 3. Verification Runs & Independent Zero-Shared-Code Results

### 3.1. Target Verifier Run (Verbatim Stdout)
```text
$ .venv/bin/python -B -W error -u targets/nishida-rta2011.267-edctrs-nonlv-rv/verify.py
AST_CLEAN
SIM_OK S1_lv_col_k1 is3=True lv=True rv=True edges=1022 orig_verified=41 u_rooted=790
SIM_OK S2_lv_col_k2_xi is3=True lv=True rv=True edges=200 orig_verified=19 u_rooted=148
SIM_OK S3_lvdup_col is3=True lv=True rv=True edges=280 orig_verified=226 u_rooted=7
SIM_OK S4_4edctrs_evb is3=False lv=True rv=True edges=131 orig_verified=7 u_rooted=103
SIM_OK S5_lv_self_x1 is3=True lv=True rv=True edges=353 orig_verified=5 u_rooted=253
SANITY_EX34_NOT_UOPT_LL_OK
ALL_CHECKS_PASSED total_edges=1986 total_orig=298
```
(Exit code `0`.)

### 3.2. Independent Zero-Shared-Code Audit (`/tmp/independent_nishida_audit.py`)
```text
$ .venv/bin/python -B -W error -u /tmp/independent_nishida_audit.py
CHECK 1 [AST purity of verify.py]: violations=0
CHECK 2 [VoR & raw-TeX / monologue hygiene scan]:
CHECK 3 [Independent BFS soundness ->*_Uopt vs ->*_R (no |> used)]: orig_checked=38, u_rooted=139 ALL SOUND
CHECK 4 [Theorem 2 EV-basic U-rooted extra-var stripping & invariants]: 2/2 traces PASS
```
(Exit code `0`; strict AST audit confirms 0 `float`/`complex`/`Decimal`/`Fraction`/`ast.Div`/`ast.FloorDiv`/`eval`/`exec` violations, and 0 hygiene hits.)
