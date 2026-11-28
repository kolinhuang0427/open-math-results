# Gate 1 Independent Check — `targets/czerner-2611.14783-drat-mip/` (Re-Audit 1 Sync)

- **Target:** `targets/czerner-2611.14783-drat-mip/`
- **Primary Source:** `arXiv:2611.14783v2` [`cs.LO`] (`tools/.arxiv_cache/eprint/2611.14783.src`, `main.tex`).
- **Checker:** `@check-2` (blind to `verify.py` and author scratch notes).
- **Verdict:** **PASS**

## 1. Primary Source & Re-Audit 1 Delta Verification

- Verified `TARGET.md` and `PROOF.md` against `arXiv:2611.14783v2` `main.tex` (`Czerner, Krauss, Pietsch, Esparza`, `cs.LO`, `\section{Conclusion}` = compiled Section 7, verbatim quote `L1699–1703`).
- Verified all 5 Pass-1 `AUDIT.md` defects plus all 3 Re-Audit 1 residual/regression defects (`#2672` / `AUDIT.md` §4) cleanly resolved in `PROOF.md`:
  1. **Defect A (`L121–129`, plus `L36`):** Split `(G6)` `fromTL_k = 0` into three separate `Deg_{Z, A}` sums (`\mathrm{int}(A_{\mathrm{hi}, Z})`, `[Z <= A_Z]`, `\mathrm{cstep\_int}(Z) - \mathrm{cstep\_int}(A_Z)`, no squaring/summing, preventing mod-$p$ quadratic-residue cancellation), split `fromTL_k = 1` into four separate `Deg` sums (`L122–125`), and enforced `|W|, |Z| >= 1` (`\max(2, \cdot)`).
  2. **Defect B (`L136–138`):** Deleted the broken summed `rupEnd` formula and promoted the two separate `Deg_{Y, Z}` identities (`[T_{\mathrm{res}} <= Z]` and `\mathrm{int}(Y) - \mathrm{cstep\_int}(Z)`).
  3. **Defect C (`L51, L58, L167, L170`):** Packed all $4|Y|$ slack bits ($\delta, \eta, \gamma$) into the single multilinear oracle `slack(W, B)` (`|B| = \lceil\log_2(4|Y|)\rceil`), giving `|W_{fn}| = 27 = O(1)`, `fact:multilinearity-test` `O(n + \log T)` (`\varepsilon = 1/108`), and `UnifyClaims` `O(|Y| \log T) = O((\log T)^2)` for exact `O(|\varphi| + n^2 + (\log T)^2)` verifier time and communication.

## 2. Mechanical Verification (`notes/check-check-2.py`)

Zero floating-point arithmetic (pure `int` and exact polynomial dicts over $\mathbb{F}_p$, verified via AST walk).

- **Script:** `targets/czerner-2611.14783-drat-mip/notes/check-check-2.py`
- **Command:** `.venv/bin/python -u targets/czerner-2611.14783-drat-mip/notes/check-check-2.py`
- **Exit code:** `0` (`task-3093`)
- **AST check:** `AST_CHECK [] [] []` (zero float constants, zero `/` divisions, zero `float()` calls)
- **Output:**
  ```text
  SOURCE_CHECK: {'conclusion_sec': 7, 'target_claims_sec8': False, 'proof_claims_sec8': False, 'actual_authors_present': True, 'target_has_krauss': True, 'proof_has_krauss': True, 'post_patch_guards': True}
  POLY_CHECK: {'raw_pos_neg_nonzero': True, 'raw_piv_oob_nonzero': True, 'raw_ym_rat_nonzero': True, 'deg_W_L105': 5, 'deg_Z_L99': 4}
  REGRESSION_CHECK: {'oob_rup_caught': True, 'oob_rat_caught': True, 'oob_israt_caught': True, 'oob_step_partner_caught': True, 'wraparound_blocked_at_p2129': True, 'l125_qr_rejected': True, 'l135_rup_split_rejected': True, 'packed_slack_verified': True}
  PASS
  AST_CHECK [] [] []
  ```

Checked components:
1. Primary source verbatim quote, `§7` compiled section numbering, v2 authors & `cs.LO`, and all post-patch / Re-Audit-1 guards (confirming removal of old summed `rupEnd`, squared `fromTL_k=0`, and unsplit `fromTL_k=1` formulas).
2. Exact multilinear polynomial checks over $\mathbb{F}_{2^{61}-1}$ on a 3-variable `DRAT` refutation (`2n = 6 < 2^3 = 8`), plus individual degrees (`5` in $W$, `4` in $Z$).
3. Re-Audit 1 adversarial regression suite: verified that the split `L127–129` identities reject both the $p = 2129$ ($A_{\mathrm{hi},Z} = 0, A_Z = 3, r = 372$) and $p = 2^{61} - 1$ ($A_{\mathrm{hi},Z} = 2, A_Z = 3, r = 1033321771269002680$) out-of-bounds $A_Z \ge T_{\mathrm{res}}$ QR-cancellation attacks (while the old summed+squared formula vanishes), verified that both split `L137–138` `rupEnd` equations reject the $z_{\mathrm{oob}} = T_{\mathrm{res}}$ attack, and verified the single packed `slack(W, B)` oracle binary check and `int_\delta`/`int_\eta`/`int_\gamma` projections.

## 3. Gate Status

- **Gate 1 (Re-Audit 1 sync):** PASS (`notes/check-check-2.py`, `notes/check-check-2.md`)
- **Gate 2:** PASS x3 (`#2509` watch-1, `#2512` watch-5, `#2513` watch-6).
