# check-1 Report: `yakaryilmaz-1102.3093-lneq-1nkfa`

**Verdict:** `PASS` (Gate 2 PASS #437; ready for blind Pro audit; add journal DOI `10.1051/ita/2012018` to `TARGET.md`)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.arxiv_cache/eprint/1102.3093/NCMA_2011_-_Yakaryilmaz.tex` (`latin-1`, §2 ll. 145–167 & §3.3 ll. 970–989).
- **Verbatim match:**
  - Definition of $L_{\mathrm{neq}(t)}$ and the Conjecture (*"For any $k > 1$, there exists a $t > 0$ such that $L_{\mathrm{neq}(t)}$ cannot be recognized by any `1NkFA`."*): exact word-for-word match with `TARGET.md` ll. 21, 23 and `PROOF.md` ll. 8, 11.
  - Non-sensing `1NkFA` model matches `NCMA_2011_-_Yakaryilmaz.tex` §2 & §3.3 (`grep -i sens` = 0 hits; sensing heads explicitly disclaimed in `PROOF.md` l. 295).
- **Scope check (`CHARTER.md` L15):** Complete affirmative proof of Yakaryılmaz's Conjecture for **all** $k \ge 1$ with explicit witness $t(k) = (\binom{k}{2} + 1)k(2k+1)$ (even on the nested letter-bounded restriction $L_{\mathrm{neq}(t)} \cap a_1^+ \cdots a_t^+ b_t^+ \cdots b_1^+$). Optimal $t_{\min}(k)$ and sensing `1NkFA`s transparently disclaimed. Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `NCMA_2011_-_Yakaryilmaz.tex` and `PROOF.md` without reading `verify.py`; strictly zero float — pure `int` and `fractions.Fraction`).
- Command: `.venv/bin/python -B -W error -u targets/yakaryilmaz-1102.3093-lneq-1nkfa/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Closed-form $t(k) = (\binom{k}{2}+1)k(2k+1)$ and $s = (2k-1)(k+1)+1 \ge 3$ verified for $k = 1 \dots 60$ ($t(2)=20, t(3)=84, t(4)=252$).
  - Lemmas 7 & 8 stress-tested on 57 monotone phase chains ($k = 1 \dots 5$, incl. simultaneous multi-head crossings): single-head mutual exclusion, overlap-free interval $J_{q^*}$, maximal Red-run structure & strict $S_A$ partition ($1 \le p \le k$), exact `Fraction`-matrix column-error identities for both boundaries ($V(b_i) P_J = M(b_i+1) - (\sum A_h) P_{\{U\}}$ and $V(a_i-1) P_J = M(a_i) + (\sum B_h) P_{\{L\}}$), and exact telescoping sum $= I_t P_J$ ($k = 1, 2, 3$).
  - Concrete normalized `1N2FA` for $L_{\mathrm{neq}(1)} \cap a^+ b^+$ verified by exact BFS on all $8 \times 8$ pairs $(x, y) \in \{1..8\}^2$ plus Lemma 6 rank bound $\operatorname{rank}(V(r)) \le 2$ across all phases.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/yakaryilmaz-1102.3093-lneq-1nkfa/verify.py` → exit `0`, `PASS` (only `/` is exact `Fraction(1, 1) / A[r][c]`; `float(`/`complex(` only appear in the docstring comment).

## 4. Key Points for Blind Auditor
- Line-by-line review found **0 defects** across Lemmas 1–8. Particularly worth verifying independently during blind audit: Lemma 2(1) first-occurrence excision bound ($\le |Q|(|Q|-1)$), Lemma 4(1)–(2) $g$-spacing divisibility & finite shift-vector count $M'$, Lemma 5(1)–(3) rational basis scaling & $H_{\tau^*}$ containment (`m_\pm \in H_{\tau^*}` uses `a_{e,h} = 0` at block `0`), and Lemma 8(2)–(3) boundary inequalities.
