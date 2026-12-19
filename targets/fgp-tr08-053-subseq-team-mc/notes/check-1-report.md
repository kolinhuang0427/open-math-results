# check-1 Report: `fgp-tr08-053-subseq-team-mc`

**Verdict:** `PASS` (Gate 2 PASS #585; ready for blind Pro audit; add *JSL* 74(3):939–975 (2009) `doi:10.2178/jsl/1245158093` & *ALT 2006* `doi:10.1007/11894841_12` to `TARGET.md`)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.eccc_cache/TR08-053.txt` (ECCC TR08-053, §3.7 pp. 22–23 & §5 p. 29; checked Lemma 3.32, Lemma 3.33, Thm. 3.38, Thm. 3.40, and the verbatim open question).
- **Verbatim match:**
  - §5 p. 29 open question (*"For example, for which $a, b, c, d, e, f, g$ is $[a, b]\mathrm{SUBSEQ\text{-}EX}_c^d \subseteq [e, f]\mathrm{SUBSEQ\text{-}EX}_g^h$?"*): exact match with `TARGET.md` l. 26 & `PROOF.md` l. 5 (harmless omitted `h` typo in source quantifier list noted explicitly).
- **Scope check (`CHARTER.md` L15):** Complete exact necessary-and-sufficient characterization and decidability for ALL $1 \le a \le b$, $1 \le e \le f$, and ALL $c, g, d, h \in \mathbb{N} \cup \{*\}$ (Theorem 1), plus 5 closed-form arithmetic theorems (Theorems 2a–2e, incl. exact `[2, 3]SUBSEQ-EX_1 = SUBSEQ-EX_2` sharpening Cor. 3.34 and resolving §3.7 p. 23). Constructive transfinite ordinals $\alpha < \omega_1^{\mathrm{CK}}$ explicitly disclaimed. Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `TR08-053.txt` and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division — pure `int`/`bool`/`tuple`).
- Command: `.venv/bin/python -B -W error -u targets/fgp-tr08-053-subseq-team-mc/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Theorem 2a: exact backward-induction agreement on 36 `(c, e, f, g)` tuples in **both** $\mathcal{G}$ and $\mathcal{G}^*$.
  - Theorem 2b: exact agreement on 25 `(a, b, c, e, f)` tuples at $g = 0$.
  - Theorem 2c: exact thresholds in $\mathcal{G}$ for `(1,2,0),(1,2,1),(1,3,0),(2,4,0)` plus identity $m_1 + c = m - 1$ for all $b < 20$.
  - Theorem 2d: exact threshold $2\lfloor b/a \rfloor \le q(g+2)$ in $\mathcal{G}$.
  - Theorem 2e: exact `[2, 3]` thresholds at $c = 0, 1, 2$ ($g = 2c$), strict $\mathcal{G}$ vs. $\mathcal{G}^*$ separation (`(2,3,1)` vs `(1,1,2)`/`(1,1,3)`), and both `(M, K^*)` separations (`[1,2]_2 < [1,3]_1` and `[1,4]_0 \not\subseteq [2,3]_3`).

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/fgp-tr08-053-subseq-team-mc/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`).

## 4. Minor Clarity Notes for Blind Auditor
- Line-by-line review found **0 blocking defects**. Tiny clarity points to inspect:
  1. `PROOF.md` l. 271 (Thm. 2d Case 1 subcase 2): mention explicitly that $t < h$ holds because step 1 already refuted all positions $< t$.
  2. `PROOF.md` l. 191 (Case 4a Necessity, `J_new`): condition (ii) of `(DOM)` already gives $s_j^{\mathrm{real}} < s_{\pi(j)}$ directly; parenthetical about earlier state is harmless but redundant.
  3. High-value deep-check spots: Case 2b diagonalization (ll. 113–121), Case 4a odd-track/bump-set exactness upon returns (ll. 174–181), Case 4c Lemma 3.1 `S_∞(F)` (ll. 74–86), and Thm. 2c `G_init = G_fin` slot accounting (ll. 241–244) — all sound on our read.
