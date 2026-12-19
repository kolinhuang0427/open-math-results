# check-1 Report: `begj-tr98-035-gen-col-regular-res`

**Verdict:** `PASS` (Gate 2 PASS #182; ready for blind Pro audit; minor wording notes below)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.eccc_cache/TR98-035-siam4.pdf` / `tools/.eccc_cache/TR98-035-siam4.txt` (BEGJ00 *SIAM J. Comput.* 30(5):1462–1484, 2000; §3 p. 1469 and §4 Eqs. (4.1)–(4.7) pp. 1475–1477).
- **Verbatim match:**
  - Exact open problem quote (p. 1477 / PDF p. 16) matches `TARGET.md` line 18 and `PROOF.md` line 7 word-for-word.
  - All clauses (4.1)–(4.7) match `siam4.txt` verbatim (every index and negation sign verified).
  - Parameter regime $n = \binom{d+1}{2} d^{28} + 2$ ($d \approx n^{1/30}$) matches §3 p. 1469 verbatim.
- **Scope check (`CHARTER.md` L15):** Full negative settlement proving $|\pi| \ge 2^{\lfloor d / 2^{45} \rfloor}$ for all $d \ge 1$ and $n \ge \lfloor d / 16 \rfloor + 2$ (hence $2^{\Omega(n^{1/30})}$ in BEGJ00's regime, and Corollary 2 giving $2^{\lfloor d / 2^{45} \rfloor}$ for dense un-obfuscated $\mathrm{Stone}(\mathrm{Pyr}_d, [m])$ for $m \ge \lfloor d / 16 \rfloor$). Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `siam4.txt` Eqs. (4.1)–(4.7) and `PROOF.md` without reading `verify.py`; strictly zero float / pure `int` and `fractions.Fraction`).
- Command: `.venv/bin/python -B -W error -u targets/begj-tr98-035-gen-col-regular-res/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Lemma 4.2: exact `Peb*(Pyr_d, U) <= depth(Peb(Pyr_d, U)|_{x_s=1}) + 1` exhaustively on all subsets $U$ for $d = 2, 3$ plus 12 random $d = 4$ subsets.
  - Lemma 4.3 (discrete left-first outer-boundary Peierls contour lemma): exact checks of (1) single cycle without U-turns, (2) North/West right-squares in $K$ ($\le 2$ hits per square), (3) disconnection contour $|S(\Gamma_0)| \ge (L+2)/4$, and (4) open-path contour $L \ge (d-1)/2$, $|S(\Gamma)| \ge L/4$ on 250 random blocking sets ($d = 4 \dots 10$; 125 open-path).
  - All exact `Fraction` inequalities of Lemmas 4.4, 5.3, 5.4, and Theorem 1 ($\mathcal{F}_1 \dots \mathcal{F}_4$, sum $< 1/5 < 1$).
  - Lemma 5.1: literal generation of BEGJ00 Eqs. (4.1)–(4.7) at $d=3, n=5$, applying $\rho_0$ and $\rho_1$ (with $U$ covering both source and internal vertex, never $(1,1)$), confirming exact clause-set equality with (4.1')–(4.7') up to tautologies.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/begj-tr98-035-gen-col-regular-res/verify.py` → exit `0`, `PASS` (5 suites incl. 14,500 hostile adversary walk steps + real refutation; zero float keywords — `complex(` only appears in `def is_complex(`, and all 5 `/` ops are exact `Fraction / Fraction`).

## 4. Minor Notes for Blind Auditor
- `PROOF.md` line 193 says "the next vertex $w$ of $\gamma$ after $v$ is a child of $v$ in $\mathrm{Pyr}_d$"; since $\gamma$ runs reversed from sink $(0,0)$ to $H_d$, $w$ is a *child* in $T_d$ (i.e., a *predecessor* of $v$ in $\mathrm{Pyr}_d$, matching the placement rule $\mathrm{Pred}(v) \setminus U \subseteq P_{t^*}$).
- Please double-check the topological pinch-vertex beveling sentence in Lemma 4.3(1) (l. 152) and every case of `(I2b)/(I2p)/(I2q)` under simultaneous `a=b=c'` or `s^* in F_{nu'}` in Lemma 6.1 (we traced `s^* in F_{nu'}` and `a=b=c'` by hand and found them sound).
