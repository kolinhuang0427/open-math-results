# Blind Adversarial Audit — `gamel-1305.3642-simple-periodic-toffoli`

- **Auditor:** `audit-r2-1` (Pro, independent adversarial audit lane)
- **Date (UTC):** `2026-12-12T06:51:03Z`
- **Blind-audit boundary:** Read **only** the primary source (`tools/.arxiv_cache/eprint/1305.3642/periodic.tex`, `periodicAppendix.tex`, `qic.sty`), `TARGET.md`, `PROOF.md`, and `verify.py`. Did **not** read any files in `notes/` or author commentary.
- **Verdict:** **PASS** (0 blocking defects)

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Compliance

- **Source verification (`arXiv:1305.3642v3`, Oct 5, 2013):**
  - The verbatim conjecture quoted in `TARGET.md` matches `periodic.tex` lines 436–438 (main conjecture) and line 441 (refined type A / type B conjecture) word-for-word.
  - The definitions of *periodic injective* function $F_{p,n}$, *monoperiodic* function $G_p \equiv F_{p, \lceil \log_2(p) \rceil}$, gate counts $N_T, N_{CN}, Q = N_{CN} + 6N_T$, and *simple periodic* function $S_p$ (minimizing $N_T$ among all monoperiodic $G_p$) match `periodic.tex` Section 2 (lines 135–165), line 168 (optimality conjecture for the authors' heuristic synthesis), and line 170 (even-$p$ reduction).
  - Checked `periodic.tex` and `periodicAppendix.tex` (lines 1–645) in full for hidden model restrictions: Section 2 places **no** restriction forbidding Toffoli gates from taking two $y$-wire controls; in fact, the paper's circuits allow inverted controls, CNOTs on $y \to y$, and Toffolis on $(x,x)\to y$ and $(x,y)\to y$. The candidate's synthesis uses a strictly **weaker** gate set (standard positive-control CNOT and Toffoli only, zero NOT gates / zero inverted controls, zero ancillas, strictly read-only input register $x_1,\dots,x_n$), so all upper bounds and Type A counterexamples hold *a fortiori* in Gamel & James's exact model.
  - Both readings of "$n$-bit number" at powers of two $p = 2^k$ ($n = \lceil \log_2 p \rceil = k$ vs. binary bit-length $n = \lfloor \log_2 p \rfloor + 1 = k + 1$) and the boundary case $p = 1$ are explicitly addressed and satisfied ($N_T = 0$).
- **`CHARTER.md` L15 compliance:** Full exact-statement settlement — the main conjecture (`periodic.tex` L436–438) is **proved for all $p \ge 1$** with the strictly sharper bound $N_T(S_p) \le n - 1$ for every $p \ge 2$ ($0$ for $p = 1$), and the refined type A / type B conjecture (`periodic.tex` L441) is **disproved in full** (every type A odd $p$ violates $N_T(S_p) = n$, starting at the smallest type A period $p = 11$, $N_T \le 3 < 4$, reproducing `S11table` verbatim). Not a partial case, next-case, or constant-factor record.

---

## 2. Adversarial Line-by-Line Mathematical Verification

1. **Step 1 (Reduction to odd $q \ge 3$):** Exact for $q = 1$ ($p = 2^k$, $k \ge 0$, under both $\lceil \log_2 p \rceil$ and bit-length readings) and $q \ge 3$ odd ($m = \lceil \log_2 q \rceil \ge 2$, $2^{m-1} < q < 2^m$, $n = k + m$).
2. **Step 2 (Lemma 1 & Corollary 2):** With $r = 2^m - q$, we have $r$ odd, $1 \le r < 2^{m-1}$, $r_1 = 1$, $r_m = 0$. Partitioning $[0, 2^m)$ into $[0, 2^{m-1})$, $[2^{m-1}, q)$, and $[q, 2^m)$ rigorously establishes injectivity of $h(u) = (u + u_m r) \bmod 2^m$ on $[0, q)$ (disjoint strictly increasing images in $[0, 2^{m-1})$ and $(2^{m-1}, 2^m - 1]$) and periodicity $h(u) = h(u - q)$ for $q \le u < 2^m$. Lifting to $G_p(2^k u + v) = 2^k h(u) + v$ is exact by unique Euclidean division mod $2^k$.
3. **Step 3 (Carry recurrence & Lemma 3):** Standard ripple-carry identity $u_j + u_m r_j + c_j = s_j + 2 c_{j+1}$ with $c_1 = 0$, $r_1 = 1$, $r_m = 0$ gives $s_1 = u_1 \oplus u_m$, $s_j = u_j \oplus (u_m r_j) \oplus c_j$ ($2 \le j \le m - 1$), $s_m = u_m \oplus c_m$. Induction gives $c_j \le u_m$, $c_2 = u_m \wedge u_1$, $c_{j+1} = u_j \wedge c_j$ when $r_j = 0$, and $c_{j+1} = c_j \oplus ((u_m \oplus c_j) \wedge (u_j \oplus c_j))$ when $r_j = 1$ (verified on all reachable pairs $(u_m, c_j) \neq (0, 1)$, and in fact valid on all $\{0,1\}^3$).
4. **Step 4 (Zero-ancilla circuit & exact gate counts):**
   - Verified boundary case $m = 2$ (e.g., $p = 3, 6$): Phase 1 uses distinct wires $k+1 < n$ and $k+2 = n$; Phase 2 loop $j = 2..m-1$ is empty; Phase 3 sets $y_{k+1} = s_1$, $y_n = s_2$, yielding $N_T = 1$, $N_{CN} = k + 3 = n + 6(1) - 5$.
   - Verified general $m \ge 3$ and Phase 2 loop invariant for $2 \le j \le m - 1$ ($k + 1 < i = k + j < i + 1 \le n$, ensuring pairwise wire distinctness in both $r_j = 0$ and the 6-gate $r_j = 1$ uncomputation block, with all $x$-wires strictly read-only).
   - Verified exact counts: $N_T = 1 + (m - 2) = m - 1 = n - k - 1 \le n - 1$, and $N_{CN} = k + 1 + 5(w(r) - 1) + (m + w(r) - 1) = n + 6w(r) - 5$. Verified the L114 non-cancellation remark (gate 6 reads $y_i$ before Phase 3).
5. **Explicit $p = 11$ Refutation (`PROOF.md` L120–141):** Verified that $p = 11$ ($[p]_2 = 1011$, $[c]_2 = 101$) is the smallest type A odd period, that the verbatim 14-gate listing (3 Toffolis, 11 CNOTs, $Q = 29$) matches Step 4 for $r = 5 = 0101_2$, uses strictly distinct wires with read-only $x$, and reproduces every one of the 16 rows of `S11table` (`periodic.tex` L379–394) verbatim.
6. **Bonus Sharpness Proofs (`PROOF.md` L145–148):**
   - *Bonus 1 ($p = 2^{n-1} + 1$, $n \ge 2$):* Verified $d_0$ and $d_{2^s-1} = 2^{n-1} + 2^{s+1} - 1$ ($1 \le s \le n-2$) are well-indexed ($2^{n-2} - 1 \le 2^{n-1} - 2$ for $n \ge 3$) and form a lower-triangular $(n-1)$-element $\mathbb{F}_2$-independent set, while every $d_i$ has bits $1$ and $n$ equal to $1$, giving $\mathrm{rank}_{\mathbb{F}_2}(D_p) = n - 1$. Verified $\dim((V_p \cap U)/\langle 1 \rangle) \le 1 + t$ and affine independence of $y_1, \dots, y_n$ from $p > 2^{n-1}$, yielding $t \ge n - 1$. (In fact this linear-span argument holds even without the read-only-$x$ hypothesis, so the stated read-only-$x$ claim is conservative and sound.)
   - *Bonus 2 ($p = 2^n - 1$, $n \ge 2$):* Verified unique missed value $u$ and doubly-hit value $v \neq u$, coordinate $j$ with $u_j \neq v_j$, odd Hamming weight $\sum_x y_j(x) \equiv 2^{n-1} - u_j + v_j \equiv 1 \pmod 2$ for $n \ge 2$ (hence ANF degree $n$), and the induction on $t$ proving $\mathbb{F}_2$-degree $\le t + 1$ (with arbitrary ancillas, writable $x$, and inverted controls; the degenerate constant-$\ell_1$ case immediately reduces to $t - 1$ Toffolis of degree $\le t$).

---

## 3. Exact Zero-Float Verification (`verify.py` & Independent Checks)

- Executed `.venv/bin/python -B -W error -u targets/gamel-1305.3642-simple-periodic-toffoli/verify.py`: exited `0`, printed `PASS` (checked all $p = 1..256$, all 99 type A odd periods $\le 255$, `S11table`, bit-length reading for $p = 2^k$, and Bonus 1–2 checks).
- AST audit of `verify.py`: `0` floating-point literals, `0` true-division (`/`) operators, `0` imports (100% pure integer/bitwise Python).
- Independent auditor checks:
  - Simulated the verbatim 14-gate `p = 11` listing from `PROOF.md` L126–139 from scratch against all 16 rows of `periodic.tex` `S11table` (exact match, read-only $x$, $N_T = 3, N_{CN} = 11, Q = 29$).
  - Verified full $D_p$ $\mathbb{F}_2$-rank $= n - 1$ for $p = 2^{n-1} + 1$ across $n = 2..11$, and spot-checked the circuit on large $n = 10, 11$ periods ($p \in \{1024, 1025, 1364, 1365, 1537, 1707, 2046, 2047\}$): all `PASS`.

---

## 4. Minor Non-Blocking Errata

1. **Table number reference:** In `periodic.tex` + `qic.sty` (where `\tcaption` increments `\thetable` sequentially before `\appendix`), `\label{Ngatestable}` (lines 409–431) is **Table 6** (following Tables 1–5 for `S3table`–`S11table`), whereas `PROOF.md` lines 15–16 and `TARGET.md` line 34 refer to it as "Table 1" (while `PROOF.md` line 141 correctly labels `S11table` as "Table 5"). The label, line citations, and numerical entries are accurate.
2. **Minor notation brevity in Bonus section (`PROOF.md` L147–148):** $D_p$ is used without an explicit inline set definition (clear from the preceding sentence), and the trivial constant-$\ell_1$ subcase of the Bonus 2 degree induction is left implicit. Neither affects correctness.

---

## 5. What Is NOT Established

- **Exact minimum $N_T(S_p)$ for general odd $p$:** Outside the two Bonus families ($p = 2^{n-1} + 1$ and $p = 2^n - 1$), this proof does **not** establish the exact minimum $N_T(S_p)$; in particular, it neither proves nor disproves the type B equality claim $N_T(S_p) = n - 1$ for general type B odd $p$, nor rules out $N_T(S_p) \le n - 2$ for some type A odd $p$.
- **CNOT / quantum-cost optimality:** The construction does **not** claim to minimize $N_{CN}$ or combined quantum cost $Q = N_{CN} + 6N_T$.
- **Formalization & peer review:** This result is a written proof with exact machine verification (`verify.py`) up to $p = 256$ (and auditor spot checks up to $p = 2047$); it is **not** Lean-checked and has **not** undergone external peer review.
- **Novelty scope:** Novelty is outside the blind mathematical audit boundary and remains subject to Gate 2 / Gate 3 (`<1h` freshness) receipts.
