# Independent Blind Audit — `zhang-1012.5141-quantum-incentive`

- **Pass-1 Verdict:** **`MINOR_NITS`** *(Theorem A, Theorem B, and [verify.py](../../scratch/probe_zhang/verify.py) mathematically airtight; four small citation/wording slips at `L3`, `L10`, `L12`, `L50` plus staging cleanups).*
- **Pass-2 Final Verdict (2026-12-31 UTC):** **`PASS`** *(all four citation/wording nits and staging cleanups resolved in [PROOF.md](PROOF.md) with zero unintended drift; [verify.py](verify.py) confirmed byte-identical via SHA-256).*
- **Target:** [TARGET.md](TARGET.md) — Shengyu Zhang, *"Quantum Strategic Game Theory,"* `arXiv:1012.5141v2` (*ITCS 2012*, pp. 39–59, `doi:10.1145/2090236.2090241`), Theorem 1.1 (`QSGT.tex:L224–242`) and Section *Concluding remarks and open problems*, Item 1 (`QSGT.tex:L995`).
- **Audited artifacts:** [draft-proof.md](notes/draft-proof.md) (`74` lines) and [verify.py](../../scratch/probe_zhang/verify.py) (`355` lines), checked against the primary arXiv source `tools/.arxiv_cache/eprint/1012.5141.src` (`QSGT.tex`), the follow-up paper Z. Wei & S. Zhang (`arXiv:1105.5353`, `QCE.tex`, *QIC* **13**(9–10):846–860, 2013), and [CHARTER.md](../../CHARTER.md).

---

## 1. Primary-Source & Scope Verification (`PASS`)

1. **Verbatim open problem verified (`QSGT.tex:L224–242, L995`):**
   - **Theorem 1.1 (`L224–242`):** Part 1 proves lower bounds $u_1(|\psi(p)\rangle) = \tilde{O}(1/\log n)$ with $u_1(\Phi_1(|\psi(p)\rangle)) = 1 - \tilde{O}(1/\log n)$ (additive) and $n^{\log_2(3) - 1} = n^{0.585\dots}$ (multiplicative), while Part 2 (and Theorems 3.6–3.7, `L730–737`) proves general upper bounds $a^*(n) \le 1 - 1/n$ and $m^*(n) \le n$. Zhang explicitly concludes (`L242`):
     > *"Closing the gaps between the lower bounds in the first part and the general upper bounds in the second part is left open."*
   - **Concluding remarks, Item 1 (`L995`):**
     > *"1. **(Maximum increase of payoff)** How to improve the bounds in the first part of Theorem 1.1? Is the maximum quantum incentive in an $n \times n$ bimatrix game always achievable at $A = I_n, B = J_n$? Can we give upper bounds better than $1 - 1/n$ for additive incentive (or better than $n$ for multiplicative incentive) of $|\psi_p\rangle$? Can we solve more low dimensional cases, such as $n = 3, 4, 5$? What is the complexity of finding the maximum quantum incentive for a given bimatrix game?"*
2. **Venue accuracy:** `arXiv:1012.5141` was published at *ITCS 2012* (pp. 39–59, `doi:10.1145/2090236.2090241`), as correctly recorded in [draft-proof.md](notes/draft-proof.md) (`L3`). *(Note for staging: [TARGET.md](TARGET.md) erroneously lists `QIC 2012`; *QIC* **13**(9–10):846–860 (2013) is the distinct Wei–Zhang paper `arXiv:1105.5353`, verified directly from `QCE.tex` to address general-state QCE characterization and trace/eigenvalue gain bounds rather than $|\psi(p)\rangle$ asymptotic bounds.)*
3. **`CHARTER.md` substance & scope check (`PASS`):**
   - Theorem A **settles the exact asymptotic order** $m^*(n) = \Theta(n)$ — closing Zhang's 16-year-old polynomial exponent gap $[n^{\log_2(3)-1}, n]$ to a constant factor $4$ ($m^*(n) > n/4$ along $n = 2^{2m} - 1$ even for symmetric $(I_n, I_n)$, $m^*(n) > (n - 3)/16$ for all $n \ge 15$ on $(I_n, I_n)$, and $m^*(n) > (n - 3)/8$ for all $n \ge 7$ on $(I_n, J_n)$), refuting any $o(n)$ upper bound on $m^*(n)$.
   - Theorem B **exponentially improves** the additive deficit bound from $1 - O((\log\log n)^2/\log n)$ to $1 - O(n^{-1/2})$ ($a^*(n) > 1 - 3/\sqrt{n}$ for $n = q^2$ prime $q$, and $a^*(n) > 1 - 6/\sqrt{n}$ for all $n \ge 4$), ruling out any $1 - \omega(n^{-1/2})$ upper bound.
   - [draft-proof.md](notes/draft-proof.md) (`L4–5`) is completely transparent about what remains open (optimality of $(I_n, J_n)$, fixed-$(A, B)$ complexity, exact values for $n = 3, 4, 5$, the exact multiplicative constant in $[1/4, 1]$, and the additive deficit gap between $1/n$ and $3/\sqrt{n}$). This is a genuine asymptotic-order resolution (not a finite case or numerical record) and satisfies [CHARTER.md](../../CHARTER.md).

---

## 2. Line-by-Line Mathematical Verification (`PASS — 0 Mathematical Errors`)

### 2.1. Theorem A (`draft-proof.md:L16–43`)
- **Step 1 (`L24`):** Over $\mathbb{F}_2^{2m} \setminus \{0\}$, $\omega(u, v) = \sum_{r=1}^m (u_{2r-1} v_{2r} + u_{2r} v_{2r-1}) \bmod 2$ is symmetric, alternating ($\omega(u, u) = 0$), and non-degenerate. Every nonzero $u$ has $|\ker \omega(u, \cdot) \setminus \{0\}| = 2^{2m-1} - 1 = s$; for distinct $u, u' \neq 0$, $\omega(u + u', \cdot) \neq 0$ implies linear independence, so $|\ker \omega(u, \cdot) \cap \ker \omega(u', \cdot) \setminus \{0\}| = 2^{2m-2} - 1 = \lambda$. Thus $H = H^{\mathsf{T}}$, $\mathrm{diag}(H) = \mathbf{1}$, and $H^2 = (s - \lambda)I_n + \lambda J_n$ with $s - \lambda = 2^{2m-2}$. Verified.
- **Step 2 (`L26`):** $p_{u, v} = H_{u, v}/(ns)$ satisfies $\sum_{u,v} p_{u,v} = 1$, $p_{u,u} = 1/(ns) \ge p_{u,u'}$ (Player 1 CE for $I_n$), and $p_{v,v} = 1/(ns) \ge p_{u,v}$ (Player 2 CE for $I_n$), with $u_1(p) = n/(ns) = 1/s$. Verified.
- **Step 3 (`L27–29`):** With $a = 2^{-(m-1)}$ and $b = (1 - as)/n \in \mathbb{Q}$, $W = a H + b J_n$ satisfies $W = W^{\mathsf{T}}$, $W \mathbf{1} = \mathbf{1}$, and $W^2|_{\mathbf{1}^\perp} = a^2 (s - \lambda) I_{\mathbf{1}^\perp} = I_{\mathbf{1}^\perp}$, so $W \in O(n, \mathbb{Q})$ defines a valid local unitary (and projective POVM $E_u = |w_u\rangle\langle w_u|$). Verified.
- **Step 4 (`L30–39`):** Direct algebra confirms $a + b = (2^m + 1)/(2^{2m} - 1) = 1/(2^m - 1)$, $(W\sqrt{p_u})_u = s/((2^m - 1)\sqrt{ns})$, $u_1(W|\psi(p)\rangle) = s/(2^m - 1)^2$, and $4s^2 - n(2^m - 1)^2 = 2^{m+1}(2^{2m} - 2^{m+1} - 1) + 5 > 0$ for all $m \ge 2$ (minimum $61$ at $m = 2$). Verified.
- **Step 5 (`L40`):** Zero-padding from $n_0 = 2^{2m} - 1 \le n$ preserves CE for $(I_n, I_n)$, POVM completeness ($\sum_u E_u = I_n$), and both payoffs; $2^{2m+2} > n + 1 \implies n_0 > (n - 3)/4 \implies m^*(n) > (n - 3)/16$ for all $n \ge 15$. Verified.
- **Step 6 (`L41` — $\mathrm{PG}(k-1, 2)$ remark for $(I_n, J_n)$):** Every step checked explicitly:
  - $H_0$ is $s$-regular ($s = 2^{k-1} - 1 \ge 3$), so Hall's theorem gives a column permutation $H = H_0 \Pi$ with $\mathrm{diag}(H) = \mathbf{1}$ and $H H^{\mathsf{T}} = 2^{k-2} I_{n_0} + (2^{k-2} - 1) J_{n_0}$.
  - $G = \frac{1}{s} H H^{\mathsf{T}}$ has eigenvalue $(s + (n_0 - 1)\lambda)/s = s$ on $P_0$ and $(s - \lambda)/s = 2^{k-2}/(2^{k-1} - 1) = (n_0 - s)/(n_0 - 1)$ on $P_\perp$.
  - With $|v_i\rangle = H_{\cdot, i}/\sqrt{s}$ and $E_i = G^{-1/2}|v_i\rangle\langle v_i|G^{-1/2}$, $\sum_i E_i = I_{n_0}$, and $(n_0 - 1)(n_0 - s) = 2s \cdot 2^{k-1} = 2^k s$ gives the exact identity
    $$\langle v_i | G^{-1/2} | v_i \rangle = \frac{\sqrt{s} + \sqrt{(n_0 - 1)(n_0 - s)}}{n_0} = \frac{\sqrt{s}(2^{k/2} + 1)}{2^k - 1} = \frac{\sqrt{s}}{2^{k/2} - 1},$$
    hence $u_1(\Phi) = s/(2^{k/2} - 1)^2 > 1/2$ (as $2s - (2^{k/2} - 1)^2 = 2^{k/2+1} - 3 > 0$ for $k \ge 2$), $m^*(n_0) > s/2 = (n_0 - 1)/4$, and zero-padding from $n_0 = 2^{\lfloor \log_2(n+1)\rfloor} - 1 > (n-1)/2$ yields $m^*(n) > (n - 3)/8$ for all $n \ge 7$. Verified.

### 2.2. Theorem B (`draft-proof.md:L45–65`)
- **Step 1 (`L54–55`):** For prime $q$, $H_{(x,y),(a,c)} = \mathbf{1}_{y - c \equiv a(x - a) \pmod q}$ has diagonal $1$, row/column weights $q$, and $H H^{\mathsf{T}} = q I_{q^2} - I_q \otimes J_q + J_{q^2}$ (since $a(x' - x) \equiv y' - y \pmod q$ has $1$ solution for $x \neq x'$ and $0$ for $x = x', y \neq y'$). Verified.
- **Step 2 (`L56`):** $p = H/q^3$ is a valid CE of $(I_n, J_n)$ (and in fact even of symmetric $(I_n, I_n)$) with $u_1(p) = 1/q$. Verified.
- **Step 3 (`L57–61`):** $P_0 = \frac{1}{q^2} J_{q^2}$, $P_1 = \frac{1}{q}(I_q \otimes J_q) - P_0$, and $P_2 = I_{q^2} - \frac{1}{q}(I_q \otimes J_q)$ are symmetric mutually orthogonal projections summing to $I_{q^2}$, with $G = \frac{1}{q} H H^{\mathsf{T}} = q P_0 + P_2$ and $(I_q \otimes J_q) H = J_{q^2} \implies P_1 H = 0$. Hence $E_i = G^{+1/2}|v_i\rangle\langle v_i|G^{+1/2} + \frac{1}{q^2} P_1 \succeq 0$ satisfies $\sum_i E_i = I_{q^2}$. Verified.
- **Step 4 (`L62–64`):** $\langle v_i | G^{+1/2} | v_i \rangle = 1 - 1/q + 1/q^{3/2}$, $u_1(\Phi(|\psi(p)\rangle)) = (1 - 1/q + 1/q^{3/2})^2 = 1 - 2/q + 2(q-1)/q^{5/2} + 1/q^2 + 1/q^3 > 1 - 2/q$, and subtracting $1/q$ yields $a^*(q^2) > 1 - 3/\sqrt{n}$. Verified.
- **Step 5 (`L65`):** For $r = \lfloor \sqrt{n} \rfloor \ge 2$, taking $q = 2$ ($r = 2, n \le 8$), $q = 3$ ($r = 3, n \le 15$), and a Bertrand prime $\lfloor r/2 \rfloor < q < 2\lfloor r/2 \rfloor \le r$ ($r \ge 4$) satisfies $q^2 \le n$ and $q > \sqrt{n}/2$, so zero-padding gives $a^*(n) > 1 - 6/\sqrt{n}$ for all $n \ge 4$. Verified.

---

## 3. Minor Nits (Recommended Cleanup Before/During Staging)

1. **Wrong theorem number (`draft-proof.md:L12`):** Cites *"By Zhang (`QSGT.tex` Thm. 3.4), $a^*(n) \le 1 - 1/n$ and $m^*(n) \le n$."* In `QSGT.tex`, Theorem 3.4 (`L508`) is `thm: QNE-PPAD` (PPAD-hardness of finding a QNE); the $1 - 1/n$ and $n$ upper bounds are **Theorem 1.1(2)** (`L235–242`) and **Theorems 3.6–3.7** (`L730–737`, §3.4).
2. **Wrong line range for §3.3 (`draft-proof.md:L10`):** Heading says `Definitions (QSGT.tex §3.3, L485–505)`. Lines `L485–505` belong to §3.2; §3.3 starts at **`L515`** and the optimization/incentive definitions are at **`L521–534`**.
3. **Off-by-two line number (`draft-proof.md:L3`):** Cites `§Concluding remarks, Item 1, QSGT.tex L993`; Item 1 is specifically **`QSGT.tex` L995** (`L992–995` for section + Item 1).
4. **Inaccurate vacuity range parenthetical (`draft-proof.md:L50`):** Writes *"(which is strictly positive for $n \ge 37$ and vacuous for $n = 4..9$, where $a^*(n) \ge 0$ holds trivially)"*. Since $1 - 6/\sqrt{n} \le 0$ for all $n \le 36$, *"vacuous for $n = 4..9$"* should read **"vacuous for $n = 4..36$"** (while $1 - 3/q \le 0$ is vacuous for $q \in \{2, 3\}$, i.e., $n \in \{4, 9\}$).
5. **Minor staging/prose nits:**
   - `draft-proof.md:L69`: cites `scratch/probe_zhang/verify.py` (update to relative `verify.py` on promotion to `PROOF.md`).
   - `draft-proof.md:L70`: states *"for all $m = 2..20$"*, whereas `verify.py:L302` actually checks `m = 2..50` (and `n = 15..5000`, `7..5000`, `4..5000`).
   - `draft-proof.md:L6`: mentions internal workflow tokens (`G2_CLEAN` / `G3_PASS`); remove internal tokens when promoting to `PROOF.md`.
   - `TARGET.md`: lists `QIC 2012` instead of *ITCS 2012* (`doi:10.1145/2090236.2090241`, pp. 39–59) and still points to the earlier exploratory `verify.py` note; update metadata during staging.

---

## 4. Independent Verification Log

### 4.1. Multi-Seed Replay of `scratch/probe_zhang/verify.py`

Commands:
```sh
PYTHONHASHSEED=1 .venv/bin/python -u scratch/probe_zhang/verify.py
for s in 2 3; do PYTHONHASHSEED=$s .venv/bin/python -B -W error -u scratch/probe_zhang/verify.py >/dev/null || exit 1; done && echo MULTI_SEED_PASS
```
Raw output (exit `0` on all three seeds; zero floats, zero complex, zero `ast.Div`):
```text
AST_AUDIT PASS (zero float/complex/Div)
THEOREM_A m=2 n=15 s= 7 lam= 3: cl=1/7 qu=7/9 add=40/63 mul=49/9 (> n/4=15/4) pad_ok=True PASS
THEOREM_A m=3 n=63 s=31 lam=15: cl=1/31 qu=31/49 add=912/1519 mul=961/49 (> n/4=63/4) pad_ok=True PASS
THEOREM_B q=2 n= 4: cl=1/2 qu=(3/8)+(1/4)*sqrt(2) add>(-1/2) pad_ok=True PASS
THEOREM_B q=3 n= 9: cl=1/3 qu=(13/27)+(4/27)*sqrt(3) add>(0) pad_ok=True PASS
THEOREM_B q=5 n=25: cl=1/5 qu=(81/125)+(8/125)*sqrt(5) add>(2/5) pad_ok=True PASS
THEOREM_B q=7 n=49: cl=1/7 qu=(253/343)+(12/343)*sqrt(7) add>(4/7) pad_ok=True PASS
PG(2,2) EXPLICIT MATRIX n=7 s=3 lam=1 matching=OK H*H^T=OK PASS
PG(3,2) EXPLICIT MATRIX n=15 s=7 lam=3 matching=OK H*H^T=OK PASS
PG(4,2) EXPLICIT MATRIX n=31 s=15 lam=7 matching=OK H*H^T=OK PASS
ALL_N_BOUNDS (m=2..50, n=15..5000 sym, n=7..5000 PG, n=4..5000 AG) PASS
ALL_EXACT_CHECKS_PASS
MULTI_SEED_PASS
```

### 4.2. Independent First-Principles Bipartite-State Verification

Executed `.venv/bin/python -B -W error -u scratch/audit_zhang/adversarial_test.py` (constructing the full $n^2$-dimensional bipartite state $|\psi(p)\rangle$, summing all $n^2$ post-measurement probabilities to verify exact total probability $1$, verifying exact eigenvalues/payoffs for Theorem A, Theorem B, and Step 6 $\mathrm{PG}(k-1, 2)$, exit `0`):
```text
BIPARTITE_THM_A m=2 n=15: tot_prob=1 cl=1/7 qu=7/9 mul=49/9 PASS
BIPARTITE_THM_B q=2 n=4: tot_prob=(Fraction(1, 1), Fraction(0, 1)) qu=(Fraction(3, 8), Fraction(1, 4)) (sym_CE=True) PASS
BIPARTITE_THM_B q=3 n=9: tot_prob=(Fraction(1, 1), Fraction(0, 1)) qu=(Fraction(13, 27), Fraction(4, 27)) (sym_CE=True) PASS
BIPARTITE_THM_B q=5 n=25: tot_prob=(Fraction(1, 1), Fraction(0, 1)) qu=(Fraction(81, 125), Fraction(8, 125)) (sym_CE=True) PASS
STEP6_PG(2,2) n0=7 s=3: G_eigs_match=True identity_match=True PASS
STEP6_PG(3,2) n0=15 s=7: G_eigs_match=True identity_match=True PASS
STEP6_PG(4,2) n0=31 s=15: G_eigs_match=True identity_match=True PASS
STEP6_PG(5,2) n0=63 s=31: G_eigs_match=True identity_match=True PASS
THM_B_VACUITY_CHECK: 1 - 6/sqrt(n) <= 0 for ALL n in 4..36 (draft L50 says 'n = 4..9' — minor verbal nit!)
```

---

## 5. Pass-1 Summary Verdict

- **Pass-1 Verdict:** **`MINOR_NITS`** (mathematically airtight proof and exact verifier; apply the four small citation/wording fixes in Section 3—`L3`, `L10`, `L12`, `L50`—plus staging link cleanup before promotion to `PROOF.md`).

---

## 6. Pass-2 Verification Addendum (2026-12-31 UTC)

- Diffed [draft-proof.md](notes/draft-proof.md) against staged [PROOF.md](PROOF.md) (`74` lines): confirmed **zero** unintended mathematical drift and every Pass-1 nit resolved cleanly:
  1. `L1`: stripped `# Draft Proof — ` prefix.
  2. `L3`: updated `QSGT.tex` `L993` $\to$ `L995`.
  3. `L6`: replaced internal workflow tokens with plain prior-work summary.
  4. `L10`: updated `QSGT.tex §3.3, L485–505` $\to$ `L515–534`.
  5. `L12`: updated `Thm. 3.4` $\to$ `Theorem 1.1(2), L235–242; Theorems 3.6–3.7, L730–737`.
  6. `L48` (was `L50` in draft numbering): updated `vacuous for n = 4..9` $\to$ `vacuous for n = 4..36`.
  7. `L71–72`: updated verifier link to target-local [verify.py](verify.py) and `m = 2..50` (with explicit `PG(k-1, 2)` and `n <= 5000` range summaries).
- Verified byte-identity of [verify.py](verify.py) vs. [scratch/probe_zhang/verify.py](../../scratch/probe_zhang/verify.py):
  - `SHA-256 = ccdb02941bddf086b51ad62bb2c668faf1c7c82373627ff1f3ff21bc46ab6530` (exact match).
- Linted [PROOF.md](PROOF.md): `74` lines, zero local-URI links, zero internal IDs, `1` valid relative link, balanced math delimiters (`$$`: `26`, `$`: `532`).
- **Final Verdict:** **`PASS`**
