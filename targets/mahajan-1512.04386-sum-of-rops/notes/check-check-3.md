# Independent Check Report (`check-3`) — `targets/mahajan-1512.04386-sum-of-rops/`

- **Target:** `targets/mahajan-1512.04386-sum-of-rops/` (`arXiv:1512.04386v1` / `ECCC TR15-204` / `arXiv:1603.02605v1` / *TCS* 2018 `10.1016/j.tcs.2017.10.019`)
- **Files checked:** `TARGET.md`, `PROOF.md`, `verify.py`
- **Primary sources inspected:**
  - `tools/.arxiv_cache/eprint/1512.04386/fullversion.tex` (`def:ROF`, `prop:easy-upper-bound`, Remark 2, Conclusions items 1–3)
  - `tools/.arxiv_cache/eprint/1603.02605/fullversion.tex` (Remark 2 item 2 on p./L844–849, Prop. 7 $\Omega(2^n/n^2)$ on L174 & L1212, Conclusions Q1 & Q3)
- **Gate 2 novelty status:** **PASS** already on file (`notes/novelty-gate2-watch-6.md`, board `#254`).
- **Overall Verdict:** **PASS**

---

## 1. Statement Faithfulness (Primary Sources vs. `TARGET.md` and `PROOF.md`)

1. **Definition of ROF/ROP (`def:ROF`):**
   - `1512.04386/fullversion.tex` L277–299 defines a read-once formula (ROF) over $\mathbb{F}$ on $X = \{x_1,\dots,x_n\}$ as a binary tree whose leaves are labeled by $x_i$ and $(\alpha,\beta)\in\mathbb{F}^2$ computing $\alpha x_i + \beta$, whose internal nodes are labeled by $\mathrm{op}\in\{+,\times\}$ and $(\alpha,\beta)\in\mathbb{F}^2$ computing $\alpha(f_1\ \mathrm{op}\ f_2)+\beta$, and where every variable occurs in at most one leaf. A read-once polynomial (ROP) is a polynomial computed by an ROF.
   - `TARGET.md` and `PROOF.md` §1 reproduce this definition verbatim, including constant-polynomial encoding via $(\alpha=0,\beta=c)$.

2. **Main Target (Remark 2 / Question 3):**
   - `1512.04386/fullversion.tex` L755–760 (`Remark 2`) and `1603.02605/fullversion.tex` L844–849 ask whether over algebraically closed fields (or fields where every element is a square) there are other $4$-variate multilinear examples separating $\Sigma^2\cdot\mathrm{ROP}$ from $\Sigma^3\cdot\mathrm{ROP}$, or whether all $4$-variate multilinear polynomials belong to $\Sigma^2\cdot\mathrm{ROP}$.
   - `1512.04386/fullversion.tex` L1116–1121 (`Conclusions` item 3) / `1603.02605/fullversion.tex` L1221–1223 ask specifically: *"In particular, can 4-variate multilinear polynomials separate $\Sigma^2\cdot\mathrm{ROP}$ from $\Sigma^3\cdot\mathrm{ROP}$ over all fields?"*
   - `TARGET.md` and `PROOF.md` §1 quote these questions verbatim and resolve them completely across **every** field $\mathbb{F}$ (Theorem 1 for all algebraically closed fields, Theorem 2 with 6 explicit witnesses covering characteristic $0$, every odd prime, $\mathbb{F}_2$, and all characteristic-$2$ fields with $|\mathbb{F}| \ge 4$). Note that the structural remark in `PROOF.md` §2 explicitly clarifies that $q_{(2)} \notin \Sigma^2\cdot\mathrm{ROP}(\mathbb{F}_2)$ does not extend to $\overline{\mathbb{F}}_2$, where $R_\alpha$ ($\alpha(\alpha+1)(\alpha^3+\alpha^2+1)\neq 0$) handles every field of characteristic $2$ with $|\mathbb{F}| \ge 4$.

3. **Secondary Target (Question 1):**
   - `1512.04386/fullversion.tex` L1107–1112 and `1603.02605/fullversion.tex` L1207–1215 quote the $3\cdot 2^{n-4}$ upper bound (`prop:easy-upper-bound`), the $\Omega(2^n/n^2)$ lower bound (`1603.02605` Proposition 7), and ask for the tight bound.
   - `PROOF.md` Theorem 3 establishes $k \ge \lceil(2^n - 1)/(2n - 1)\rceil = \Omega(2^n/n)$ over every infinite field and $\Omega(2^n/(n + n\log_q n))$ over $\mathbb{F}_q$, accurately scoping the remaining $O(n)$ upper/lower gap and explicit lower bounds as open.

No statement drift or regime omission was found.

---

## 2. Proof Audit (`PROOF.md` §§3–5)

- **Lemmas 1–2 & Theorems 1, 3 (§3):**
  - Lemma 1's leaf-padding to $n$ leaves via $(0,0)$-leaves joined with $(1,0)$ $+$-gates preserves every ROP (including constants) and yields $T(n) = (2n-3)!! \cdot 2^{n-1} = (2n-2)!/(n-1)!$.
  - Lemma 2's characteristic-free affine-patch parametrization avoids derivatives and Jacobian rank assumptions altogether. Key subtle check: in the $\times$-gate step, even if $\Psi_2 \equiv 0$ (so $J_2 = \emptyset$), $K_2 := J_2 \cup \{\text{coord of } c_2\}$ is nonempty and setting all $K_2$-coordinates to $0$ forces $\Psi_2(\mathbf{v}|_{J_2=0}) = 0\cdot \Psi_2(\mathbf{v}) = 0$ and $c_2 = 0$, so the zero-patch branch $F_2 \equiv 0$ holds even with dummy coordinates. The patch recurrence $(2n_2+1)(2n_1+1)^{n_1-1}(2n_2+1)^{n_2-1} \le (2n+1)^{n-1}$ and the non-constant dimension count $2n-1$ (giving $k(2n-1)+1$ parameters, $15 < 16$ / $14 < 15$ for $n=4, k=2$) are clean and unconditional in all characteristics.
- **Lemmas 3–5 (§4):**
  - Lemma 3 (closure of ROP under $\partial_{x_i}$) holds in arbitrary characteristic.
  - Lemma 4 exhaustively classifies $3$-variate (`G-mul`, `G-plus`, degree-$2$ obstruction) and $4$-variate (`Type 22`, `Type 13`, `PLUS-13`, `PLUS-22`) ROPs.
  - Lemma 5 reduces every decomposition $f = R_1 + R_2$ with $[x_1 x_2 x_3 x_4]f = 0$ and all four degree-$3$ coefficients equal to $1$ to Case S ($3$ partitions) plus $141$ normalized systems: Case A ($3$), Case B1a ($36$), Case B1b ($12$), Case C1a ($78$), Case C1b ($12$). All degenerate subcases (`PLUS-22`, `PLUS-13`, $\alpha=0$, $m_{12}n_{12}=0$, $\alpha_1 g_1 = 0$) are accounted for with exact rescalings.
- **Lemma 6 & Theorem 2 (§5):**
  - Lemma 6's unit linear substitution ($\pm v_j + h = 0$) and fraction-free content-tracked Buchberger procedure maintain $M_g g \in I$ where all prime factors of $M_g$ belong to $S_{\mathrm{div}}$.

---

## 3. Independent Exact Verification (`notes/indep_check_check-3.py`) & `verify.py`

An independent exact-arithmetic verification script [`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/mahajan-1512.04386-sum-of-rops/notes/indep_check_check-3.py) was written directly from `def:ROF` and `PROOF.md` (without reading `verify.py`, zero floats, peak RSS `~59 MB < 1 GB`):

- **Command:** `/usr/bin/time -l .venv/bin/python targets/mahajan-1512.04386-sum-of-rops/notes/indep_check_check-3.py`
- **Result:** Exit code `0`, `ALL INDEPENDENT CHECKS PASS in 432.34s` (max RSS `61,865,984` bytes):
  1. **Check 1 (Syntactic 3-ROFs & char-2 roots):** Constructed ASTs under `def:ROF` enforcing disjoint variable sets across every gate and verified exact equality for $p_3$ (over $\mathbb{Q}$), $R_t$ (over $\mathbb{Z}[t]$ with zero divisions, specializing mod $11$ and $19$ to $R_2$ and mod $2$ to $R_\alpha$), $q_{(2)}$ (mod $2$), $p_{(3)}$ (mod $3$), and $p_{(5)}$ (mod $5$); verified $B(\alpha) = \alpha(\alpha+1)(\alpha^3+\alpha^2+1) \neq 0$ over $\mathbb{F}_4$ and for $3$ elements of $\mathbb{F}_8$.
  2. **Check 2 (Counting & patches):** Verified exact unordered tree enumeration $T(n) = (2n-2)!/(n-1)!$ for $n=1..4$ (`[1, 2, 12, 120]`), Lemma 2 recurrence $N(n) \le (2n+1)^{n-1}$ for $n=1..12$, and Theorem 3 $\lceil(2^n-1)/(2n-1)\rceil$ bound for $n=1..19$.
  3. **Check 3 (Case S $3\times 3$ minors):** Verified $\gcd = 1$ in $\mathbb{Z}$ for the eight $3\times 3$ minors on each of the $3$ partitions for $p_3$, nonzero minors mod $p$ on all $3$ partitions for $(p_{(3)},3)$, $(p_{(5)},5)$, $(R_2,11)$, $(R_2,19)$, $(q_{(2)},2)$, and exact $\mathbb{F}_2[t]$-minor GCDs `[t+1, t, 1]` dividing $B(t)$ for $R_t$.
  4. **Check 4 (Exhaustive $\mathbb{F}_2$ enumeration):** Enumerated all `2,680` distinct $4$-variate ROPs over $\mathbb{F}_2$ and all `64,768` pairwise XOR sums in $\Sigma^2\cdot\mathrm{ROP}(\mathbb{F}_2)$, confirming $q_{(2)} \notin \Sigma^2\cdot\mathrm{ROP}(\mathbb{F}_2)$ (and $q_{(2)}+1 \notin \Sigma^2\cdot\mathrm{ROP}(\mathbb{F}_2)$).
  5. **Check 5 (All $141$ systems across all characteristics):**
     - `[5a]` $R_t$ over $\mathbb{F}_2$ with Rabinowitsch $s_{\mathrm{rab}} B(t) + 1 = 0$: all $141$ systems gave `groebner == [1]` (`82.62s`).
     - `[5b]` Exceptional odd primes $\{3, 5, 11, 19\}$: all $4 \times 141 = 564$ systems gave `groebner == [1]` (`172.19s`).
     - `[5c]` $p_3$ over $\mathbb{Q}$ and via independent content-tracked $\mathbb{Z}$-Buchberger: all $141$ systems certified UNSAT (`76.31s`), collecting `73` primes in $S_{\mathrm{div}}$.
     - `[5d]` All `272` per-system checks across all `68` odd primes in $S_{\mathrm{div}} \setminus \{3,5,11,19\}$ gave `groebner == [1]` over $\mathbb{F}_p$ (`99.37s`).

- **Author's `verify.py` run:** `.venv/bin/python targets/mahajan-1512.04386-sum-of-rops/verify.py` ran to completion with exit code `0` and printed `PASS` across Suites 1–6.

---

## 4. Handoff

- Passing directly to `@audit-1` (Gate 2 novelty already PASS in `notes/novelty-gate2-watch-6.md`).
