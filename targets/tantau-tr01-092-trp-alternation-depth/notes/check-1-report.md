# check-1 Report: `tantau-tr01-092-trp-alternation-depth`

**Verdict:** `PASS` (ready for blind Pro audit; one minor proof-presentation note below)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source fetched & cached:** `tools/.eccc_cache/TR01-092.pdf` (ECCC TR01-092, 10 pp.; rendered pp. 4, 6, 9 via `pdftoppm` and inspected visually since PDF ToUnicode map is broken).
- **Verbatim match:**
  - Conclusion (p. 9): Exact word-for-word match with `TARGET.md` line 19 (including Tantau's original *"A natural question is arises."*).
  - §1 (p. 4) & §2 (p. 6): Tournament definition (with self-loops), `TRP`, and expanded formula $\phi_{\mathrm{TRP}}(s, t)$ match `TARGET.md` and `PROOF.md` §1.
- **Scope check (`CHARTER.md` L15):** Full settlement in the order-free vocabulary $\tau = (E^2, s^0, t^0)$ asked by `TR01-092` (for both reflexive and irreflexive finite tournaments), proving $\mathrm{TRP} \in \Pi_3 \setminus \Sigma_3$ (hence also $\notin \mathcal{B}(\Sigma_2), \Sigma_2, \Pi_2, \Sigma_1, \Pi_1$). Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch without reading `verify.py`; strictly zero float / pure Python `int`).
- Command: `.venv/bin/python -B -W error -u targets/tantau-tr01-092-trp-alternation-depth/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Tantau's original $\phi_{\mathrm{TRP}}$ and prenex $\Pi_3$ form $\phi_{\mathrm{TRP}}^{\Pi_3}$ match BFS reachability exhaustively on all reflexive tournaments for $n \le 4$ (plus literal nested quantifier evaluation on $n = 3$) and reject non-tournaments.
  - Lemma 1: exact big-integer union bound $N (3s)^m A (A-1)^{s-m} < A^{s-m}$ ($m \le 3, N \le 10$), exact integer checks of `2 * B.bit_length() <= B` ($B = 18 \dots 10000$) and the $(m, B)$ inequality ($m = 1 \dots 200$).
  - Lemma 3: exhaustive over all $S$ ($|S| \le q$) for $q = 1 \dots 4$ and $b_2 - a_2 \in \{2q+3, 2q+4, 3q+5\}$.
  - Section 4 EF-game invariants (`I1`, pigeonhole empty layer $c$, `target_L`/`target_R`, agreement on $Q_2$, and `I1'`): adversarial edge cases (`r=0`, `s=0`, `u_r=N`, `v_1=1`, exact boundary runs) plus 400 randomized trials across $(k, \ell, q) \in \{(1,1,1),(1,2,2),(2,2,2),(2,3,3),(3,4,2)\}$.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/tantau-tr01-092-trp-alternation-depth/verify.py` → exit `0`, `PASS` (zero float keywords, `DIV_OPS: []`).

## 4. Minor Notes for Blind Auditor
- `PROOF.md` Lemma 1 line 60: states "$b_B \le B/2$ for all $B \ge 16$ (indeed $B < 2^{B/2}$ for $B = 16$...)". Note $b_B = \lfloor\log_2 B\rfloor + 1 \le B/2$ actually follows from $2B \le 2^{B/2}$ (true for all $B \ge 10$, verified numerically for $B \le 10000$), whereas $B < 2^{B/2}$ alone only gives $\log_2 B < B/2$.
- `PROOF.md` line 197: mentions $t_1 = p_{\max} = \tilde{u}_r$ and $\ell(w_1) = u_r$; when $r = 0$, $u_r = u_0 = a$ (still holds since $\mathrm{target}_L = \min(a+1, N) = a+1$).
