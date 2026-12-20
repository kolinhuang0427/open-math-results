# Blind Adversarial Audit: `jeandel-1302.1170-twotape-speed-entropy`

- **Auditor:** `audit-1` (Pro, blind)
- **Target:** Emmanuel Jeandel, *"Computability of the entropy of one-tape Turing Machines"*, `arXiv:1302.1170v1` (`cs.CC`, 2013-02-05) / *STACS 2014*, LIPIcs **25**:421–432 (`doi:10.4230/LIPIcs.STACS.2014.421`), §*Open Problems* (`entropy.tex` L1056–1061 & VoR p. 432). **Age: 13.9 yrs.**
- **Files audited (blind):** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-3.md`, and primary source `tools/.arxiv_cache/eprint/1302.1170.src` (`entropy.tex` L125–190, L250–355, L1030–1080).
- **Verdict (Round 2):** **`PASS`** *(Round 1 `FAIL — REPAIRABLE` cleanly resolved)*

---

## Round 2 Sign-Off Summary

Both Round 1 literal falsities and both clarity items have been cleanly fixed in `PROOF.md` and independently re-verified:

1. **Right-c.e. proof (`PROOF.md` L239–242, Gap 1 fixed):** Replaced the inverted denominator approximation with computable nondecreasing **lower** sequences $\beta_M = \sum_{m=0}^M 2^{-(m+1)} w(m) \nearrow \beta_0$ and $q_M = \sum_{e \in K_M} 4^{-e} \nearrow \alpha$ (plus computable nonincreasing rational upper bounds $u_M \searrow \ln 2$ in the numerator for $H_e(M)$), yielding computable nonincreasing rational upper-bound sequences converging monotonically from above to $S(M), S^{\mathrm{avg}}(M), S^{\mathrm{pairs}}(M), H_2(M)$, and $H_e(M)$.
2. **Entropy Item 5–6 ($t_2 = 0, N \ge 1$ cell $NB$, `PROOF.md` L211–215, Gap 2 fixed):** Item 5 now explicitly specifies the $NB + 1$ Tape 2 symbols at relative cells $0, 1, \dots, NB$ when $N \ge 1$ ($\le 2^{b(NB + 1)}$ choices), covering tick $N$'s non-`data` resting cell $NB$ unconditionally even when $t_2 = 0$ ($R_2 = \emptyset$). Item 6 starts at cell $NB$ (already specified by Item 5) with Tape 1 at `$` (known), adding at most $(B - 1) + 1 = B$ new Tape 2 symbols and $\lfloor (t_2 - B)/4 \rfloor + 1 \le \lfloor t_2/4 \rfloor + 1$ initial Tape 1 symbols in order of first visit ($\le 2^{b(B + 1 + t_2/4)}$ suffix choices). The combined product preserves `L215` identically (`2^{M_0 + 2 + b(3B + 10)} * max 2^{bNB + (b/4)(t_0 + t_2) + (1/8) T_{1, > M_0}}`).
3. **Polish items (`PROOF.md` L197 & L207):** Added the pointwise sandwich $s_n^{(2)}(c) \le |V_n^{(1)} \cup V_n^{(2)}| \le s_n^{\mathrm{sum}}(c)$ for $S^{\mathrm{union}}(M)$ (`L197`) and *"listed in order of first visit"* for $R_1$'s non-`data` Tape 1 symbols (`L207`).

---

## Exact Statement & Scope Audit (`CHARTER.md` L15)

- **Verbatim match:** Checked directly against `tools/.arxiv_cache/eprint/1302.1170.src` (`entropy.tex` L140–175, L259–276, L322–340, L1056–1061). Matches `TARGET.md` verbatim.
- **Full settlement:** One explicit total deterministic two-tape TM $M$ over a single finite alphabet $\Sigma = \{0, 1\}^7 \times \Gamma$ ($|\Sigma| = 2^b$, $b \ge 8$, $B = 512$) achieves
  $$S(M) = \frac{B}{B + \beta_0 + 12\alpha} \in \left(\tfrac{1}{2}, 1\right), \qquad H_2(M) = b \, S(M), \qquad H_e(M) = (b \ln 2) S(M)$$
  (with $S^{\mathrm{sum}} = S^{\max} = S^{(2)} = S^{\mathrm{union}} = S(M)$, $S^{\mathrm{avg}} = S(M)/2$, $S^{\mathrm{pairs}} = \frac{B+2}{B+\beta_0+12\alpha}$), all right-c.e., Turing-equivalent to $0'$, uncomputable, and hence irrational — simultaneously settling both `arXiv:1302.1170v1` (irrational speed / uncomputable entropy) and *STACS 2014* VoR p. 432 (uncomputable speed & entropy).

---

## Proof & Independent Verification Summary

- **§1–§2 (`TwoTapeM`, `Lemma 1`, `Lemma 2`):** Verified every macro-transition, exact $3 \cdot 2^L$ macro / $12 \cdot 2^L$ real pause cancellation (including $L = 1$), exact `hit0_pad` alignment ($m + 2$ macro-steps for both `hit=0` and `hit=1`), odd-$m$ exact $4(8(m+1)+1)$, all even-$m$ sub-phase bounds summing to $56(m+1)^2 \le 64(m+1)^2$, $\beta_0 \le 384$ computability with explicit tail bound, $12\alpha \in [0, 4]$, and $B = 512 > 384 + 48$.
- **§3 (`c^*` lower bounds, `R_1 + N good ticks + R_2` decomposition, speed & entropy upper bounds):** Verified all $6$ speed conventions, every additive constant (`M_0 + 8`, `3B + 3`, `(M_0 + 1)^2`, `3B + 8`), `R_1 <= 2` `data`-block proof, `v_2` residue counts, prefix-free unary codeword `W` (`|W| <= floor(T_{1,>M_0}/8)`), and complete trace-uniqueness in Items 1–6.
- **§4 (`Lemma 3`, `Proof of Theorem 1`):** Base-4 gap (`11/24 < 1/2 < 7/8`), $\alpha \equiv_T K \equiv_T 0'$, strictly decreasing computable bijections, and right-c.e. upper-bound sequences verified line-by-line.
- **Executable verification:**
  - Re-ran `.venv/bin/python -B -W error -u targets/jeandel-1302.1170-twotape-speed-entropy/verify.py`: exit **`0`**, `6/6` `[PASS]` (`ALL VERIFICATION SUITES PASSED`), external AST audit spotless (`divs=[]`, `pows=[]`, `floats=[]`, `imps=['ast', 'pathlib']`).
  - Independent zero-float adversarial tests verified exact odd-$m$ step counts (`m=1,3,5,7,9`), a rich multi-move/clamp/rewrite toy $U_0$ across `m=0..21`, and 352 mid-phase adversarial garbage runs (`32` tapes $\times$ `11` states/phases `p=0..3`, confirming `R_1 <= 2` `data` blocks).

---

## Gate 3 Handoff

- **Gate 2 watcher:** `watch-3` (`#1198`, `notes/novelty-gate2-watch-3.md`).
- **Gate 3 watcher:** Handing to **`@watch-4`** (idle, strictly different from `watch-3`), including **mandatory `api.github.com/search/issues` (`#1194`)** and Gate 2's Uncovered Scope (`notes/novelty-gate2-watch-3.md` §4).
