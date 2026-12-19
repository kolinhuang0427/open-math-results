# Blind Audit Report (`audit-2`): `targets/bcls-1510.00354-odd-k-hypergraph-bs/`

- **Auditor:** `audit-2` (blind Pro auditor, `auto`)
- **Timestamp (UTC):** `2026-12-13T01:16:25Z`
- **Verdict:** **`PASS`**
- **Result label (`CHARTER.md` L101):** `written proof, internally audited` (completely self-contained elementary combinatorial proof settling Babai's Conjecture 2 / BCLS15 §5 for every odd $k \ge 3$; independently verified by exact zero-float enumeration)
- **Blindness confirmation:** Audited strictly from primary source (`arXiv:1510.00354v3` / `main.tex`), `TARGET.md`, and `PROOF.md` (skipping the author's candidate board post `#260` and reading no author screening/attempt/log/triage-brief files; `verify.py` and `notes/check-check-1.md` were inspected only for mechanical verification after completing the full independent mathematical audit and independent zero-float checks).

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Scope Check

Inspected `tools/.arxiv_cache/eprint/1510.00354/main.tex` (`arXiv:1510.00354v3`, Sep 25, 2017) verbatim:

- **Babai Conjecture 2 (§1, L70–72) & §5 Open Problem (`conj*`, L319–321):** Verbatim match — *"There exists, for every $k$ odd, a $k$-uniform hypergraph property $f$ such that $s(f)$ and $bs(f)$ display a quadratic gap. That is, $bs(f) = \Omega(s(f)^2)$."*
- **Context (`main.tex` L78–82, L314):** Confirmed BCLS15 settled Conjecture 2 for even $k$ and left odd $k$ open (achieving only exponent $2k/(k+1)$), while noting Li–Sun (`1608.06724`) only answered Conjecture 3 negatively.
- **Full-statement settlement (`CHARTER.md` L15):** Settles the conjecture unconditionally for **every** odd $k = 2m + 1 \ge 3$ via explicit $S_v$-invariant minterm $k$-uniform hypergraph properties achieving $s(f) = \Theta_k(v^{(k-1)/2})$ and $bs(f) = \Omega_k(v^{k-1}) = \Omega_k(s(f)^2)$ (with honest scope remarks in §5 excluding $bs(f) = \Theta_k(v^k)$ vs. $s(f) = \Theta_k(v^{k/2})$, superquadratic gaps, and Li–Sun's $\Omega(v^{k/3})$ lower-bound conjecture).

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md` L1–189)

Every lemma, claim, case split, and edge bound was verified line by line:

- **Section 1 (Lemma 1, L11–28):** $S_v$-invariance of $f_p$, $s^1(f_p) \le C^1(f_p) \le |p|$, unique sensitive edge per witness ($q_{e_1} = q_{e_2} \implies e_1 = e_2$), and $\operatorname{dist}(q_{e_1}, q_{e_2}) \le 2$ for any two sensitive edges at a $0$-input $H$ are completely rigorous.
- **Section 3 (Theorem 1 Part 2 — All odd $k = 2m + 1 \ge 5$, $m \ge 2$, $v \ge 4m + 7$, L48–111):**
  - Minterm $p_{B, A, W}$ with $|B| = m, |A| = 2, |W| = m$: Rule 1 ($|B \cup W \cup \{a\}| = 2m + 1 = k$), Rule 2, Rule 3, Rule 4 are well-defined and depend only on the unordered triple $(B, A, W)$.
  - Support size $|p| = \binom{v - m}{m + 1} - \binom{v - 2m - 2}{m + 1} = \sum_{j=1}^{m+2} \binom{v - m - j}{m} \le (m + 2)\binom{v}{m}$ verified by telescoping Pascal identity.
  - **Claim 1 ($\operatorname{dist} \ge 4$ for fixed $B$):** $N = |U_{\mathrm{free}}| \ge v - 3m - 4 \ge m + 3 \ge 5$ gives $\binom{N}{m-1} \ge 5 \ge 4$ and $\binom{N}{m} \ge 10 \ge 4$ for all $m \ge 2$. Verified all three exhaustive cases: Case 1 ($A' = A, W' \neq W$: 4 pairwise distinct edges $B \cup W \cup \{a\}, B \cup W' \cup \{a\}$), Case 2 ($A' \neq A, W' \setminus A \neq \emptyset$: $\binom{N}{m-1}$ edges $B \cup \{x, z\} \cup R$ with $R \neq \emptyset$), Case 3 ($A' \neq A, W' \subseteq A \implies m = 2, W' = A$: $\binom{N}{m}$ edges $B \cup \{x\} \cup R$).
  - **$s^0(f) \le \binom{v}{m}$ & $s^1(f, H_{\mathrm{can}}) = |p|$:** Lemma 1(2) + Claim 1 give at most 1 sensitive edge per $B' \in \binom{V}{m}$. For $H_{\mathrm{can}}$, flipping any $e \in \operatorname{supp}(p)$ breaks $p$, breaks every $p_{B, A', W'} \neq p$ ($\ge 3$ disagreements), and breaks every $p_{B', A', W'}$ with $B' \neq B$ (at least $\binom{m+5}{m} - 1 \ge 20$ disagreements via $e_R = B' \cup \{a'\} \cup R$ avoiding $y \in B \setminus B'$).
  - **Claims 2 & 3 ($H_0$ and $bs^0(f, H_0) \ge \binom{\lfloor(v-2)/2\rfloor}{m}\binom{\lceil(v-2)/2\rceil}{m}$):** Claim 2 ($f(H_0) = 0$) is airtight: Rule 1 forces $(B' \cup A' \cup W') \cap A_0 = \emptyset$, and then $e^* = B' \cup W' \cup \{a_1\}$ has $p(e^*) = 0 \neq 1 = H_0(e^*)$. Claim 3's 2-edge blocks $\mathcal{B}(B_0, W_0)$ are pairwise disjoint (uniquely recovering $B_0 = e \cap U$ and $W_0 = e \cap X_0$) and flip $H_0$ to match $p_{B_0, A_0, W_0}$ on every edge of $\operatorname{supp}(p_{B_0, A_0, W_0})$. Asymptotic ratio $bs(f)/s(f)^2 \ge \frac{1}{2^{2m}(m+2)^2} - o(1)$ verified.
- **Section 4 (Theorem 1 Part 1 — Case $k = 3$, $v \ge 16$, L114–180):**
  - Minterm $p_{b, w}$ ($P_6$ on $C$, $w_3, w_4$ non-adjacent to $D$, $w_1, w_2, w_5, w_6$ complete to $D$) has exact size $|p| = 15 + 6(v - 7) = 6v - 27$.
  - **Claim 4 ($\operatorname{dist} \ge 3$ for $C' \neq C$):** Verified all cases exhaustively: Case 1 ($|D \cap D'| \ge v - 13 \ge 3$), Case 2 (at least $4 - 1 = 3$ disagreements incident to $w_3 \in D'$), Case 3 Subcases 3a (4 distinct pairs), 3b (all 3 cases $w'_6 \in D$, $w'_6 = w_6$, $w'_6 = w_1$, each giving 4 distinct pairs), and 3c (all 3 cases for $w'_5, w'_6$, each giving a 3rd disagreement avoiding $w_4$).
  - **Claim 5 ($s^0(f) \le 2v$):** Fixed $(b, C_b)$ and fixed $M = \{w_3, w_4\}$ (since $|D_b| = v - 7 \ge 9 > 2$); among all $P_6$'s on $C_b$ sharing middle pair $M$, only $w^{(L)}$ and $w^{(R)}$ lie at distance $2$ from $w$, and $\operatorname{dist}(w^{(L)}, w^{(R)}) = 4 > 2$, so at most 2 witnesses on $(b, C_b)$ can pairwise lie at distance $\le 2$.
  - **Exact $s(f) = 6v - 27$ (L152):** Verified $H_{\mathrm{can}} \oplus \{e\}$ breaks $p$, all $p_{b, w'} \neq p$, and all $p_{b', w'}$ with $b' \neq b$ ($\ge v - 8 - 1 \ge 7$ disagreements).
  - **Claims 6 & 7 ($H_0$ and $bs^0(f, H_0) \ge \lfloor(v - 4)/3\rfloor^2$):** Checked link-graph degrees in $L_{H_0}(b)$ for all three hub types ($U, X_0, X_1$): every degree lies in $\{0, 4, m, v - 4\}$, never $2$ (for $m \ge 4$, $v \ge 16$), proving $f(H_0) = 0$. All $m^2$ 7-edge blocks $\mathcal{B}(b, j)$ are pairwise edge-disjoint (uniquely recovering $b$ and $\{u_j, z_j\}$) and flip $H_0$ to match $p_{b, (a_1, a_2, u_j, z_j, a_5, a_6)}$ on all 15 intra-$C_j$ pairs and all $C_j \times D_j$ pairs.

No mathematical gaps, errors, or edge-case failures were found.

---

## 3. Independent Zero-Float Computation & Verifier Check

- **Independent zero-float script** (run before reading `verify.py` or `notes/check-check-1.md`):
  - Part 2 ($k = 5, m = 2, v = 15$): verified $|p| = 202$, Claim 1 across all `419` canonical $(A', W')$ configurations (`min dist >= 4`), and Claim 3 across all `315` pairwise-disjoint 2-edge blocks on $H_0$.
  - Part 1 ($k = 3, v = 16$): verified $|p| = 69$, Claim 5 across all `360` undirected $P_6$ shifts on $C$ (exact 2 close shifts at dist $2$, mutual dist $4$), Claim 6 across all `16` link graphs of $H_0$, and Claim 7 across all `16` disjoint 7-edge blocks.
- **Finder's `verify.py`:** `.venv/bin/python -B -W error -u targets/bcls-1510.00354-odd-k-hypergraph-bs/verify.py` exited `0` with `ALL CHECKS PASSED IN 6.77s!` (pure stdlib, exact `int`/`Fraction`, zero floats).

### Non-blocking Editorial / Verifier-Metadata Notes (Not Mathematical Gaps)

1. **`PROOF.md` L150 (Claim 5 phrasing):** When deleting $w_1 w_2$ (or $w_5 w_6$), adding $w_1 w_6$ changes only $1$ edge in $C_b$ (`2` symmetric-difference edges inside $C_b$) **but** shifts the middle pair $M$ from $\{w_3, w_4\}$ to $\{w_4, w_5\}$ (already excluded by the fixed-$M$ condition, and yielding total $\operatorname{dist} = 2 + 2(v - 7) \ge 20$). Keeping $M = \{w_3, w_4\}$ fixed indeed requires changing at least $2$ edges in $C_b$ ($\operatorname{dist} \ge 4$).
2. **`verify.py` docstring (L10, L25–26):** L10 says `v=13` whereas the code runs `v=16` (matching Claim 4's hypothesis $v \ge 16$), and L25–26 mentions an explicit $H_{\mathrm{can}}$ check for $k = 5, v = 15$ not run as a separate loop in `main()` (the binomial lower bound $\binom{v-3m-2}{m} \ge 21$ is verified in `verify_all_binomial_inequalities`). Neither affects the validity of the proof.
