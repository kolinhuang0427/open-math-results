# Blind Adversarial Audit (Pass 1): `rampersad-2009-unique-catenation-sc`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch scripts)
- **Date (UTC):** `2026-12-12T22:36Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary sources: `targets/rampersad-2009-unique-catenation-sc/notes/TR-20071222-1.txt` (Rampersad–Ravikumar–Santean–Shallit 2007 TR / *TCS* 410 (2009):2431–2441, L87–89, L557–576, L1333–1336), `tools/.arxiv_cache/eprint/1509.03254/individual_operations.tex` (Gao–Moreira–Reis–Yu 2015, L1464–1467), `targets/rampersad-2009-unique-catenation-sc/notes/hal2018.txt` (Jirásková–Okhotin Oct 2018, L802–806)
  - Target statement: `targets/rampersad-2009-unique-catenation-sc/TARGET.md`
  - Proof: `targets/rampersad-2009-unique-catenation-sc/PROOF.md`
  - Independent checker artifacts: `targets/rampersad-2009-unique-catenation-sc/notes/check-1-report.md`, `targets/rampersad-2009-unique-catenation-sc/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS` across 15 Case-1 triples, 3 Case-2 sizes, 11 $n = 1$ boundary cases, 1,895 brute-force `L_1 ◦ L_2` word checks, and unary alphabet-LB check)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match:** All five primary-source quotes in `TARGET.md` (Def. 1 `TR-20071222-1.txt` L87–89 [already aligned verbatim], Theorem 2 L557–558, Section 7 bullet 4 L1333–1336, `arXiv:1509.03254v1` L1464–1467, and `hal-01905641v1` L802–806) match their sources verbatim with zero quantifier or hypothesis drift.
- **Complete parameter coverage:** Covers every valid minimal complete DFA triple $(m, k, n)$ with $L_1 \ne \emptyset$:
  - $m \ge 2, n \ge 2, 1 \le k \le m - 1$: exact tightness $\mathrm{sc}(L_1 \circ L_2) = m 3^n - k 3^{n-1}$ over $|\Sigma| = k + 2$ ($3$ letters for $k = 1$).
  - $m = k = 1, n \ge 2$: exact tightness $2 \cdot 3^{n-1} = 1 \cdot 3^n - 1 \cdot 3^{n-1}$ over $|\Sigma| = n + 1$.
  - $m = k = n = 1$: exact tightness $\mathrm{sc}(\{\varepsilon\}) = 2 = 1 \cdot 3^1 - 1 \cdot 3^0$.
  - $m \ge 2, n = 1, 1 \le k \le m - 1$: proves the strictly sharper bound $\mathrm{sc} \le 2m - k + 1 < 3m - k$ (merging all $m$ states $(p, 2)$ into one dead state) and proves exact tightness (over $|\Sigma| = 1$ for $k = 1$ and $|\Sigma| = m + k - 1$ for $k \ge 2$).
  - Excluded degenerate cases ($k = 0 \implies m = 1, \mathrm{sc} = 1$; $k = m \ge 2 \implies A_1$ non-minimal) explicitly documented.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Section 1 (Product-multiplicity DFA $C$, L29–43):** Exact induction on $|w|$ verifies $v_r = \min(2, |\{u \text{ prefix of } w : u \in L(A_1),\; \delta_2(0, u^{-1}w) = r\}|)$, closure of $Q_C$ under $\delta_C$, $|Q_C| = m 3^n - k 3^{n-1}$, and $L(C) = L(A_1) \circ L(A_2)$ for $F_2 = \{n-1\}$.
2. **Section 2 (Case 1: $m \ge 2, n \ge 2, 1 \le k \le m - 1$, L46–107):** Verified airtight across all boundary cases (incl. $m = 2, n = 2, k = 1$ and $k = m - 1$).
   - *Minimality (§2.1):* Uniqueness of $m - k \in F_1$ with $(m - k - 1) \bmod m \notin F_1$ cleanly establishes $F_1 + d \ne F_1$ for all $d \not\equiv 0 \pmod m$, giving $a$-distinguishability of $A_1$; $b$-shifts give minimality of $A_2$.
   - *Reachability (§2.2):* $w_+$ ($a^m$ for $k = 1$; $e_{m-1}a$ for $k \ge 2$) implements $(0, v) \mapsto (0, v \oplus e_0)$; right-shift-and-add reaches all $(0, v) \in \{0\} \times \{0,1,2\}^n$; $a^p$ reaches all $(p, v)$ ($p \notin F_1$); $a^{m-k}$ and $e_p$ from $(0, (v_0-1, v_1, \dots, v_{n-1}))$ reach all $(p, v)$ ($p \in F_1, v_0 \ge 1$).
   - *Distinguishability (§2.3):* Case A ($p \ne q$) uses $a^s c$ (requiring $n \ge 2$ to force $0$-th coordinate to $\mathbf{1}_{p' \in F_1}$) followed by $b^{n-1}$ or $a b^{n-1}$ without wrapping through $0$. Case B ($p = q, v \ne w$) separates $1 \in \{v_j, w_j\}$ via $b^{n-1-j}$ (no wrap through $0$) and $\{v_j, w_j\} = \{0, 2\}$ via $b^{2n-1-j}$ (when $p \in F_1$, where $v_0 \ge 1$ forces $j \ge 1$) or $b^{(-j)\bmod n} a^{m-k-p} b^{n-1}$ (when $p \notin F_1$).
3. **Section 3 (Case 2: $m = k = 1, n \ge 2$, L110–125):** Verified airtight. $f_r$ sets $u'_0 = 1, u'_r = u_r \oplus u_0$, leaving other coordinates fixed, so $f_1^{v_1}\cdots f_{n-1}^{v_{n-1}} a^{v_0 - 1}$ reaches every $(0, v) \in Q_C$ ($|Q_C| = 2 \cdot 3^{n-1}$); distinguishability by $b^{n-1-j}$ and $b^{2n-1-j}$ is exact.
4. **Section 4 ($n = 1$ boundary & alphabet-size lower bound, L128–140):**
   - *§4.1:* Dead-state collapse of all $m$ states $(p, 2)$ gives exact upper bound $2m - k + 1 < 3m - k$; unary witness ($k = 1$) and $(m+k-1)$-letter witness ($k \ge 2$) verified reachability and distinguishability on all $2m - k + 1$ states.
   - *§4.2:* For any complete DFAs $(A_1, A_2)$ (arbitrary $|F_2|$) attaining $m 3^n - k 3^{n-1}$, every state $(p, e_0) \in Q_C$ ($p \in F_1$, $p \ne q_{0,1}$ if $q_{0,1} \in F_1$) must be entered from $(p', v')$ with $u \oplus e_0 = e_0 \implies u = \mathbf{0} \implies v' = \mathbf{0}$ (by completeness of $A_2$) $\implies p' \in Q_1 \setminus F_1$, yielding $|\Sigma|(m - k) \ge k$ (if $q_{0,1} \notin F_1$) and $\ge k - 1$ (if $q_{0,1} \in F_1$). Completely rigorous.

---

## 3. What Is Not Established

- **Minimal alphabet size for fixed $k$:** In particular, whether `TR-20071222-1` p. 19's **binary** ($|\Sigma| = 2$) candidate families $J_i, N_i$ achieve $m 3^n - 3^{n-1}$ at $k = 1, m, n \ge 3$ (Section 7 bullet 5) remains open (our Case 1 uses 3 letters for $k = 1$).
- **Unique star (Theorem 3 / Section 7 bullet 6):** Handled separately (not claimed here).
- **Review & formalization status:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for `@scout-3` (`status: audited`), Gate 3 final novelty check by `@watch-1` (independent of Gate 2 `@watch-2`), and Gate 5 coordinator verification (`@coordinator`).
