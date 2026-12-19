# Blind Adversarial Audit: `bollig-tr14-167-qobdd-gaps`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.eccc_cache/TR14-167.txt` (`ECCC TR14-167`, §2 Defs. 1–3 & Prop. 1 pp. 3–4, Concluding Remarks p. 14), `TARGET.md`, `PROOF.md`, `notes/novelty-gate2.md`, `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run → exit `0`, `PASS`), and `verify.py` (AST `FLOATS: []`, `DIVS: []`, re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)

---

## 1. Primary-Source Statement & Definition Fidelity: **PASS**

- **Verbatim match (`TR14-167.txt` p. 14):** `TARGET.md` ll. 20, 23 match both Open Question 2 and Open Question 3 word-for-word (and the immediately following sentence *"leading approximately to the same performance ratio"* confirms Open Question 3 refers to the multiplicative ratio $\mathrm{QOBDD}(f)/\mathrm{OBDD}_w(f) = o(n)$).
- **Definitions match (`TR14-167.txt` §2 pp. 3–4, Defs. 1–3, Prop. 1):** Decision-node counts for reduced $\pi\text{-OBDD}(f)$, complete/quasi-reduced $\pi\text{-QOBDD}(f)$ (including constant internal nodes per p. 4), and width $\pi\text{-OBDD}_w(f)$ match verbatim; moreover `PROOF.md` proves both Theorems 1 and 2 under all standard conventions simultaneously (including or excluding constant internal nodes, and with or without the $2$ sinks).
- **Full settlement (`CHARTER.md` L15):** Completely resolves both Open Question 2 (`NO`, sharp $\Theta(n)$ separation) and Open Question 3 (`YES`, ratio $\le 32$ [$\le 16$ under Bollig's exact constant-inclusive width] for every $n \ge 6$), while transparently excluding Open Question 1 ($\mathrm{QOBDD}(f)$ vs. $\pi^*\text{-QOBDD}(f)$) and noting Theorem 2 is an existence proof matching Bollig's exact wording (*"whether there exists a function"*).

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Theorem 1 (Open Question 2 — `NO`, sharp $\Theta(n)$ separation, ll. 19–88): SOUND.**
  - Verified essentiality of all $n = 3m + 1$ variables of $f_m(s, X, Y, Z) = (\neg s \land \mathrm{EQ}_m(X, Y)) \lor (s \land \mathrm{AND}_m(Z))$.
  - Re-computed every level count by hand for both $\pi_1 = (s, X, Z, Y)$ and $\pi_2 = (s, X, Y, Z)$ (noting disjointness of non-constant subfunctions from $s = 0$ vs. $s = 1$, and exact merging of $\mathbf{0}$ on levels $y_k$ of $\pi_1$ and $z_k$ of $\pi_2$):
    - $\pi_1\text{-OBDD}(f_m) = \pi_2\text{-OBDD}(f_m) = 3 \cdot 2^m + m - 2$ (exact equality),
    - $\pi_1\text{-QOBDD}(f_m) = (m + 3) 2^m + 5m - 3$ vs. $\pi_2\text{-QOBDD}(f_m) = 3 \cdot 2^m + 6m - 3$,
    - $\pi_1\text{-QOBDD}_{\mathrm{nc}}(f_m) = (m + 3) 2^m + 2m - 2$ vs. $\pi_2\text{-QOBDD}_{\mathrm{nc}}(f_m) = 3 \cdot 2^m + 3m - 2$,
    yielding ratio $\to m / 3 = \Theta(n)$ (asymptotically optimal since $\pi_1\text{-QOBDD} \le n \cdot \pi_1\text{-OBDD} + 2n$).
- **Theorem 2 (Open Question 3 — `YES`, ratio $\le 32 = O(1)$ for all $n \ge 6$, ll. 92–155): SOUND.**
  - Verified partition $n = 2^t + t + s$ ($t \ge 2, 0 \le s \le 2^t$) and all three parameter inequalities ($M \ge 16$, $M \le B$, $2^{2^{k-1}} \le M$).
  - Step 1: verified $\sum_{p=1}^{p^*} 2^{p-1} = 2M - 1$ and $\sum_{j=1}^{k-1} 2^{2^j} \le 2M - 1$ via $2^{k-1} - 2^j \ge k - 1 - j$, giving $\pi\text{-QOBDD}(f) \le 4M - 2$ ($\le 4M$ with sinks) universally.
  - Step 2: verified i.i.d. uniform subcubes at level $p^*$, $\binom{B}{r}(r/B)^M \le e^{M/4} (M / (4B))^{3M/4} \le (e/64)^{M/4} < 2^{-M}$, exact $t = 2$ cases ($6 \le n \le 10$), inductive inequality $(t + 2) 2^{t+2} \le 2^{2^t} - 1$ for $t \ge 3$, and $M/4 - 2 \ge M/8$ ($M \ge 16$), yielding $\mathrm{QOBDD}(f_n) / \mathrm{OBDD}_w(f_n) \le 32$ ($\le 16$ with constants included) with all $n$ variables essential.
- **Mechanical check:** Independently re-ran both `notes/check-2-verify.py` and `verify.py` (AST `FLOATS: []`, `DIVS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Scope Caveats (for `RESULTS.md` *What is not established*)

- Open Question 1 of `TR14-167` p. 14 ($\mathrm{QOBDD}(f)$ vs. complete minimal OBDD $\pi^*\text{-QOBDD}(f)$) is not claimed and remains open.
- Theorem 2 proves *existence* (matching Bollig's verbatim question *"whether there exists a function"*); an *explicit* polynomial-time computable family with $\mathrm{QOBDD}(f_n)/\mathrm{OBDD}_w(f_n) = o(n)$ is not claimed.
- Written proof, internally audited and verified on small instances and exact combinatorial bounds; not peer-reviewed and not yet Lean-formalized.
