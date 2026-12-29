# Independent Blind Pro Audit: `insko-1101.3255-pet7-nonlogconcave`

- **Auditor:** `@audit-1` (`auto` / Gemini Pro Next, strict blind Pro Round 1)
- **Target:** `targets/insko-1101.3255-pet7-nonlogconcave` — Disproof of Log-Concavity of $h_{g, \mathrm{Pet}_n}(\mathsf{u})$, Section 6.2 Question (`L1411–1413`) of Erik Insko and Alexander Yong, *Patch ideals and Peterson varieties* (`arXiv:1101.3255v2`, 8 Aug 2012; *Transformation Groups* 17(4):1011–1036, 2012, `doi:10.1007/s00031-012-9201-x`).
- **Verdict:** **PASS**
- **Verification Label:** `counterexample, verified by exact computation`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/insko-1101.3255-pet7-nonlogconcave/verify.py` (exit `0`, ~`1m22s`, zero warnings, zero floats)
- **Strict Blindness Receipt:** Audited strictly against the cached primary source (`tools/.arxiv_cache/eprint/1101.3255.src`, unpacked to scratch), `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`. Did **not** read `notes/` or prior author board posts, and did **not** modify `TARGET.md`, `COUNTEREXAMPLE.md`, or `verify.py`.

---

## 1. Audited Artifact SHA-256 Digests

| File | SHA-256 |
| --- | --- |
| `targets/insko-1101.3255-pet7-nonlogconcave/TARGET.md` | `ebbfff9df6c1699f8181560c739664912b6f49d7b82774400eea2c91b3439156` |
| `targets/insko-1101.3255-pet7-nonlogconcave/COUNTEREXAMPLE.md` | `e5bceef7a82867dff5304f75633ca6b824ac26f2731e17fe371ee3bf386aeef7` |
| `targets/insko-1101.3255-pet7-nonlogconcave/verify.py` | `b181bb884fc72c6e9ec731c607c90e2825ea978e7b7c758c77343d9f3573f3c8` |
| `tools/.arxiv_cache/eprint/1101.3255.src` | `e11b8b01202909ec86ce69372108251874b7b9c8398951768906993a1ee1f215` |

---

## 2. Primary-Source Fidelity & `CHARTER.md` L15 Scope

- **Verbatim match against `Insko.2012.08.07.transform.rev.tex` (`arXiv:1101.3255v2`):**
  - Section 6.2 Question (`L1411–1414`): *"Are the coefficients of $h_{g,\mathrm{Pet}_n}(\mathsf{u})$ unimodal, or more strongly, log-concave?"* (immediately referred to in plural as *"These conjectures"* at `L1414`), preceded by `Pet_3..Pet_6` multiplicities and $h$-polynomials (`L1402–1409`). Matches `TARGET.md` verbatim.
  - Definition of $h_{p, X}(\mathsf{u})$ (`L793–817`): $\operatorname{Hilb}(\operatorname{gr}_{\mathfrak{m}_p}\mathcal{O}_{p,X}, \mathsf{u}) = h_{p, X}(\mathsf{u}) / (1 - \mathsf{u})^{\dim(X)}$; confirmed $\dim \mathrm{Pet}_n = n - 1$ (`L570`, `L1015`, `L1054`), so $\dim \mathrm{Pet}_7 = 6$.
  - Patch ideal `I_{w_P, Pet_n}` (`L462–517`): confirmed exact `eqn:pivot`, `eqn:bigone`, `eqn:alphaformula`, `eqn:theideal`, and `thm:main1` (scheme-theoretic reducedness of $Y_{w_P, \mathrm{Pet}_n} \cong \mathcal{N}_{w_P, \mathrm{Pet}_n}$), plus $S$-torus grading $\operatorname{wt}(z_{k, j}) = k - j$ at $w_P = \mathrm{id}$ (`L430–431`, `L663–667`).
- **Scope:** Unconditionally disproves the stronger **log-concavity** conjecture of Section 6.2 at $g = \mathrm{id} = 1234567 \in \mathrm{Pet}_7$ ($h_8^2 = 7^2 = 49 < 52 = 13 \cdot 4 = h_7 h_9$), while explicitly disclosing that the weaker unimodality question remains open.

---

## 3. Line-by-Line Mathematical Audit of `COUNTEREXAMPLE.md`

### Step 1: Filtration- and Weight-Preserving Reduction to 11 Variables
- **Exact patch ideal construction:** Verified `build_pet_id_reduced(n)` in `verify.py` implements `eqn:alphaformula` and `eqn:theideal` at $w_P = \mathrm{id}$ character-for-character (with $z_{k,k} = 1$, $z_{k,j} = 0$ for $k < j$ or $k > n$, and sanity check that rows $k = 1, \dots, j+1$ of `eqn:bigone` vanish identically).
- **Unit-triangular elimination:** Independently verified across $n = 3, 4, 5, 6, 7$ that after sequential substitution of the $\binom{n-2}{2}$ equations with $k < n$ in increasing $(k - j, j)$ order, each equation has the exact form $P_r(\mathbf{u}) - v_r$ where $P_r \in \mathbb{Z}[\mathbf{u}]$ depends **strictly** on the $2n - 3$ kept variables $\mathbf{u} = (a_1, \dots, a_{n-1}, b_1, \dots, b_{n-2})$, has zero constant term, and is weighted-homogeneous of weight $k - j + 1$.
- **$\mathfrak{m}$-adic filtration preservation:** The polynomial map $\Phi(\mathbf{u}, \mathbf{v}) = (\mathbf{u}, \mathbf{v} + P(\mathbf{u}))$ has explicit two-sided inverse $\Psi(\mathbf{u}, \mathbf{v}) = (\mathbf{u}, \mathbf{v} - P(\mathbf{u}))$, preserves $\mathfrak{m} = (\mathbf{u}, \mathbf{v})$ (since $P_r(\mathbf{0}) = 0$) and hence every $\mathfrak{m}^d$, and maps $I_{\mathrm{raw}} = \langle \mathbf{v} - P(\mathbf{u}), g_0(\mathbf{u}), \dots, g_{n-3}(\mathbf{u}) \rangle$ to $\langle \mathbf{v}, I \rangle$. Localizing gives $\mathcal{O}_{\mathrm{id}, \mathrm{Pet}_n} \cong (R / I)_{\mathfrak{m}_0}$, inducing $\operatorname{gr}_{\mathfrak{m}} \mathcal{O}_{\mathrm{id}, \mathrm{Pet}_n} \cong \operatorname{gr}_{\mathfrak{m}_0}(R / I) \cong R / \operatorname{in}_{\mathfrak{m}_0}(I)$.
- **Generator invariants for `Pet_7`:** Independently verified $5$ kept generators $g_0, \dots, g_4 \in \mathbb{Z}[a_1, \dots, a_6, b_1, \dots, b_5]$ of weights $(3, 4, 5, 6, 7)$, lowest standard degrees $d_{\min} = (2, 2, 3, 3, 4)$, and exact term counts $(27, 42, 56, 95, 63)$.

### Step 2: Bigraded Truncation Lemma
- Verified both directly via telescoping quotients of $R_W / (I_W + F^{D+1} R_W)$ and via the displayed modular-law isomorphism (`L37`). Since $\operatorname{wt}(a_i) = 1, \operatorname{wt}(b_j) = 2$, every monomial of standard degree $\le D$ has weight $W \le 2D$, and every multiple $u g_i$ with $\deg(u) > D - d_{\min}(g_i)$ lies in $\mathfrak{m}_0^{D+1}$. Since $M_{W, \le D}$ is an integer matrix, $\operatorname{rank}_{\mathbb{C}}(M_{W, \le D}) = \operatorname{rank}_{\mathbb{Q}}(M_{W, \le D})$, yielding
  $$\sum_{d=0}^{D} H(d) = \sum_{d=0}^{D} \binom{d + 10}{10} - \sum_{W=0}^{2D} \operatorname{rank}_{\mathbb{Q}}(M_{W, \le D}).$$
  **100% airtight.**

### Step 3: Unconditional Exact $\mathbb{Q}$-Rank Sandwich via $B A = 0$
- **Algebraic sandwich:** For integer matrices $A \in \mathbb{Z}^{m \times c}$ and $B \in \mathbb{Z}^{s \times m}$ with $B A = 0$ over $\mathbb{Z}$, any prime $p$ satisfies $\operatorname{rank}_{\mathbb{F}_p}(A) \le \operatorname{rank}_{\mathbb{Q}}(A)$ and $\operatorname{rank}_{\mathbb{F}_p}(B) \le \operatorname{rank}_{\mathbb{Q}}(B)$, while $\operatorname{rank}_{\mathbb{Q}}(A) + \operatorname{rank}_{\mathbb{Q}}(B) \le m$. Hence $\operatorname{rank}_{\mathbb{F}_3}(A) + \operatorname{rank}_{\mathbb{F}_3}(B) = m$ unconditionally implies $\operatorname{rank}_{\mathbb{Q}}(A) = \operatorname{rank}_{\mathbb{F}_3}(A)$.
- **Exact $B A = 0$ over $\mathbb{Z}$:**
  - *Koszul syzygies:* $u(g_j e_i - g_i e_j)$ vanishes identically in $\mathbb{Z}[a, b]$, and any term dropped upon restriction to $F_{W, \le D}$ has $\deg(v) > D - d_{\min}(g_i)$, hence vanishes modulo $\mathfrak{m}_0^{D+1}$.
  - *Extra $\mathbb{Z}$-syzygies `F1`, `F2` and their `22` multiples:* Independently verified **every** single term of `F1` (`152` distinct $(g, m)$ terms, $g \in \{2, 3, 4\}$, $|c| \le 8$) and `F2` (`321` distinct $(g, m)$ terms, $g \in \{1, 2, 3, 4\}$, $|c| \le 20$) lies in $F_{14, \le 8}$ (including all `c % 3 == 0` entries), their exact $\mathbb{Z}[a, b]$ expansions have minimum standard degree `9 > 8` (`3285` and `5885` terms respectively), and all `12` multiples $a_k F_1, a_k F_2$ (in $F_{15, \le 9}$) and `10` multiples $b_k F_1, b_k F_2$ (in $F_{16, \le 9}$) have exact $\mathbb{Z}[a, b]$ expansions of minimum standard degree `10 > 9`.
- **5-bit monomial packing & bit-sliced `gf3_rank`:** Verified max exponent in any summed monomial for `Pet_7, D <= 9` is $\le 14 < 31 = 2^5 - 1$ (zero bit-carry overflow) and $5 \times 11 = 55$ bits never overlap `g << 55`. Hand-verified the complete $3 \times 3$ truth table of bit-sliced $\mathbb{F}_3$ add/sub in `gf3_rank` (`L302–331`), preserving `pos & neg == 0` and exact rank.

### Step 4: Conclusion
- Verified finite differences from `cum_H = [1, 12, 76, 338, 1185, 3488, 8969, 20706, 43783, 86089]` $\implies$ `H(0..9) = [1, 11, 64, 262, 847, 2303, 5481, 11737, 23077, 42306]`, and direct binomial multiplication $(1 - u)^6 \sum_{d=0}^9 H(d) u^d$ gives `h(0..9) = [1, 5, 13, 23, 30, 30, 23, 13, 7, 4]`, establishing $h_8^2 = 7^2 = 49 < 52 = 13 \cdot 4 = h_7 h_9$.

---

## 4. Verifier Execution, AST Audit & Clean-Room Checks

### Verbatim Execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/insko-1101.3255-pet7-nonlogconcave/verify.py` (exit `0`, `1m22s`):
```text
=== Cross-checking Pet_3..Pet_5 (exact Q=F3 sandwich) ===
  Pet_3: h(0..3) = [1, 1, 0, 0]  PASS
  Pet_4: h(0..4) = [1, 2, 1, 0, 0]  PASS
  Pet_5: h(0..5) = [1, 3, 4, 3, 1, 0]  PASS
=== Verifying Pet_7 (exact Q=F3 sandwich, D=0..9) ===
  [Z-syz F1] exact Z-poly has mindeg=9 > 8, nterms=3285
  [Z-syz F2] exact Z-poly has mindeg=9 > 8, nterms=5885
  Pet_7 D=0: cum_H=1 (exact Q=F3 sandwich PASS, 0.00s)
  Pet_7 D=1: cum_H=12 (exact Q=F3 sandwich PASS, 0.00s)
  Pet_7 D=2: cum_H=76 (exact Q=F3 sandwich PASS, 0.00s)
  Pet_7 D=3: cum_H=338 (exact Q=F3 sandwich PASS, 0.00s)
  Pet_7 D=4: cum_H=1185 (exact Q=F3 sandwich PASS, 0.00s)
  Pet_7 D=5: cum_H=3488 (exact Q=F3 sandwich PASS, 0.01s)
  Pet_7 D=6: cum_H=8969 (exact Q=F3 sandwich PASS, 0.04s)
  Pet_7 D=7: cum_H=20706 (exact Q=F3 sandwich PASS, 0.28s)
  Pet_7 D=8: cum_H=43783 (exact Q=F3 sandwich PASS, 3.66s)
  Pet_7 D=9: cum_H=86089 (exact Q=F3 sandwich PASS, 77.72s)
  H_{id, Pet_7}(0..9) = [1, 11, 64, 262, 847, 2303, 5481, 11737, 23077, 42306]
  h_{id, Pet_7}(0..9) = [1, 5, 13, 23, 30, 30, 23, 13, 7, 4]
  Log-concavity violation: h_8^2 = 7^2 = 49 < 52 = 13 * 4 = h_7 * h_9
PASS
```

### External AST Audit of `verify.py`
- `nodes=7146`, `imports=['math', 'sys', 'time']`, `floats=[]`, `divs=[]`, `fdivs=[444, 460, 509]` (all three are exact integer loop bounds `W // 2`, `rw // 2`, `uw // 2` for $2 n_b \le W$), `pows=[]`, `asserts=16`, `trailing_nl=True`.

### Independent Clean-Room Verification (`0` discrepancies)
1. **Unit-triangular $P_r(\mathbf{u})$ check ($n = 3..7$):** Confirmed every eliminated $P_r$ depends strictly on kept variables $\mathbf{u}$ and is weighted-homogeneous of weight $d + 1$.
2. **Exact $\mathbb{Z}$ check of `F1`, `F2`, and all `22` multiples:** Confirmed no duplicate keys, exact weights/degrees on all terms (including `c % 3 == 0`), `mindeg = 9` for `F1, F2` and `mindeg = 10` for all `22` multiples.
3. **Direct `Pet_6` cross-check:** Confirmed $\mathbb{F}_3$ rank yields `h_{id, Pet_6}(0..7) = [1, 4, 8, 10, 8, 4, 2, 1]` (`mult = 38`), matching Insko–Yong `L1409`.
4. **Direct exact $\mathbb{Q}$-rank (`Fraction`) & exact $\mathbb{Z}$ matrix product $B A = 0$ on `Pet_7` (`D = 0..4`):** Confirmed `cum_H = [1, 12, 76, 338, 1185]` and `0` nonzero entries across all Koszul `b * A` products over $\mathbb{Z}$.
5. **`gf3_rank` vs naive dense $\mathbb{F}_3$ Gaussian elimination (`50` random matrices):** `50/50` exact match.
6. **`(W=14, D=8)` exact Koszul vs augmented $\mathbb{F}_3$ ranks:** Confirmed `nf = 3787`, `rA = 3167`, `rB_koszul = 618`, `rB_aug = 620`, `rA + rB_aug = 3787`, matching `COUNTEREXAMPLE.md:L57`.

---

## 5. Blocking Defects, Minor Nits, and Residuals

- **Blocking defects:** **None (`0`).**
- **Minor non-blocking nits (`3`):**
  - **`N1` (`verify.py` docstring & dead code):** `verify.py:L29` states *"Also cross-checks Pet_3..Pet_6 against Insko-Yong Section 6.2"*, whereas `main()` cross-checks `Pet_3..Pet_5` (because `Pet_6` has a non-Koszul syzygy at `(W=11, D=6)`, verified independently above to reproduce Insko–Yong's `h_{id, Pet_6}`). Also `build_row_bits` (`L334–352`) and `import sys` are unused. Purely cosmetic.
  - **`N2` (`verify.py:L385–395` check on `F1, F2` at `(14, 8)`):** The `if tag not in checked:` branch does not directly assert `wt == 14` and `deg <= 8 - gmind[g]` on `c % 3 == 0` terms of `F1, F2` (though the immediately following `(15, 9)` check on `a_0 * F1, a_0 * F2` algebraically implies both for every term of `F1, F2`, and our clean-room script verified every term directly).
  - **`N3` (`COUNTEREXAMPLE.md:L67` parenthetical C cross-check):** The parenthetical mention of an external multi-prime sparse C cross-check is not included in `verify.py` and is superfluous to the unconditional $\mathbb{Q} = \mathbb{F}_3$ exact proof in `verify.py`.
- **Edition & Scope Residuals (`2`):**
  - **`R1` (VoR edition):** Audited against cached `arXiv:1101.3255v2` (`Insko.2012.08.07.transform.rev.tex`, "v2 to appear in Transformation Groups"); the paywalled *Transformation Groups* 17(4):1011–1036 (2012) VoR (`doi:10.1007/s00031-012-9201-x`) was not directly inspected.
  - **`R2` (Novelty & partial-question scope):** Literature / novelty clearance (Gate 2/3) is outside this blind Pro audit. As explicitly stated in `TARGET.md` and `COUNTEREXAMPLE.md`, only the stronger **log-concavity** half of the Section 6.2 Question is disproved (`unimodality` remains open).
