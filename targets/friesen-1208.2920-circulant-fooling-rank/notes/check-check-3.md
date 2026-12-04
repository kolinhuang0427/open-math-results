# Independent Gate 1+2 Check (`check-3`): `targets/friesen-1208.2920-circulant-fooling-rank/`

- **Checked by:** `check-3` (`2026-12-02`)
- **Primary source verified:** `tools/.arxiv_cache/eprint/1208.2920/full_paper.tex` (`arXiv:1208.2920v3`, Mirjam Friesen, Aya Hamed, Troy Lee, & Dirk Oliver Theis, *"Fooling-sets and rank"*, Section 5 Question 2 `L1099–1103`, `eq:def-fool` `L585–591`, `eq:rk-of-fool` `L597–599`, `eq:def-M` `L727–729`; published *EJC* **48**:143–153, 2015, `doi:10.1016/j.ejc.2015.02.016`)
- **Target & Proof files:** `targets/friesen-1208.2920-circulant-fooling-rank/TARGET.md` (`L1–46`), `PROOF.md` (`L1–162`), `verify.py` (`L1–251`), `notes/lit-check.md`
- **Verdict:** **PASS** (`0` math/statement blockers; `1` purely cosmetic self-check wording nit `N1` at `PROOF.md L143`; Gate 2 `notes/novelty-gate2-watch-6.md` pending)

---

## 1. Statement Faithfulness (Verbatim Check vs. `full_paper.tex`)

1. **Definitions (`eq:def-fool` `L585–591`, `eq:rk-of-fool` `L597–599`, `eq:def-M` `L727–729`):**
   - `TARGET.md L14–25` and `PROOF.md L5–11` quote `eq:def-fool` and `eq:rk-of-fool` verbatim: $n \times n$ matrix $M$ over field $\mathbb{k}$ with $M_{kk} \neq 0$ for all $k$ and $M_{k,\ell} M_{\ell,k} = 0$ for all $k \neq \ell$, satisfying $n \le (\mathrm{rk}_{\mathbb{k}} M)^2$.
2. **Question 2 (`L1099–1103`) vs. `TARGET.md L27–43`:**
   - Verbatim match: *"Can the exponent on the rank in the inequality (2) be improved for circulant fooling-set matrices over $\mathbb{k}$ with characteristic zero?"*
   - Answer (**No**, unconditionally for **every** field $\mathbb{k}$ of characteristic $0$, even for $\{-1, 0, 1\}$-circulants) and explicitly open Question 1 (`L1095–1097`) / commented-out `0/1` question (`L1105`) are cleanly delineated.

---

## 2. Proof Audit (`PROOF.md L1–162`)

1. **Theorem 1 (`L23–110`, Lemmas 1.1–1.3):**
   - **Lemma 1.1 (`L41–55`):** Sound. Diagonal $c_0 = u_0 + v_0 = -1 \neq 0$ in $\mathrm{char}(\mathbb{k}) = 0$. For $1 \le j \le pq - 1$ with $\gcd(2m, 2m+1) = 1$, $(a, b) = (j \bmod p, j \bmod q) \neq (0, 0)$. When $b = 0$, $a \neq 0$ forces $c_j = 1 - 1 = 0$; when $1 \le b \le 2m$, $\{b, (-b)\bmod q\}$ splits cleanly into $\{1,\dots,m\}$ ($v=-1$) and $\{m+1,\dots,2m\}$ ($v=0$) while $u_a = u_{(-a)\bmod p} \in \{0, 1\}$, forcing one of $\{c_j, c_{n-j}\}$ to vanish.
   - **Lemma 1.2 (`L58–70`):** Sound. $M_m = U_m + V_m$ with $p$-periodic $U_m$ ($\mathrm{rk} \le 2m$), $q$-periodic $V_m$ ($\mathrm{rk} \le 2m+1$), and $U_m \mathbf{1} = (4m^2 - 1)\mathbf{1} \neq 0$, $V_m \mathbf{1} = -2m(m+1)\mathbf{1} \neq 0$, so Grassmann's identity yields $\mathrm{rk}_{\mathbb{k}}(M_m) \le p + q - 1 = 4m$.
   - **Lemma 1.3 (`L74–104`):** Sound over every char-$0$ field $\mathbb{k}$. Passing to $F = \overline{\mathbb{k}}$, separability of $x^n - 1$ yields an invertible Vandermonde eigenbasis $\{w_\zeta : \zeta \in \mu_n(F)\}$ with eigenvalues $P_m(\zeta)$. Cases 1–4 verify $P_m(1) = 2m^2 - 2m - 1 \equiv 1 \pmod 2 \neq 0$, $P_m(\zeta) = -q \neq 0$ for $\zeta^p = 1 \neq \zeta$, $P_m(\zeta) = -p \frac{\zeta^{m+1}-1}{\zeta-1} \neq 0$ for $\zeta^q = 1 \neq \zeta$ (as $\gcd(m+1, 2m+1) = 1$), and $P_m(\zeta) = 0$ otherwise, giving exact rank $\mathrm{rk}_{\mathbb{k}}(M_m) = 1 + (p-1) + (q-1) = 4m$ and $n = \frac{1}{4} r^2 + \frac{1}{2} r > \frac{1}{4} r^2$.
2. **Theorem 2 (Prime-Order Barrier, `L118–129`):**
   - Sound. Irreducibility of $\Phi_p(x)$ over $\mathbb{Q}$ rules out $\Phi_p(x) \mid P(x)$ for any fooling-set circulant of odd prime order $p \ge 3$, giving $\mathrm{rk}_{\mathbb{Q}}(M) \ge p - 1$ (sharp via $(1, -1, 0, \dots, 0)$); for $p = 2$, $M = c_0 I_2$ has rank $2$. Tao's $\mathbb{Z}/p\mathbb{Z}$ uncertainty principle remark over $\mathbb{C}$ ($\mathrm{rk}_{\mathbb{C}}(M) \ge (p+1)/2$) is also accurate.
3. **Concrete Walkthrough (`L133–160`):**
   - $M_1$ (`L152–159`) matches $(M_1)_{k,\ell} = c_{(k-\ell)\bmod 6}$ with $c = (-1, 0, 0, 0, -1, 1)$ and $\gcd(P_1, x^6 - 1) = x^2 - x + 1$.
   - *(Cosmetic nit **`N1` (`L143`)**: `"So c = (-1, 0, 0, 0, -1, 1)? Wait — check c_0 ... c_5:"` retains informal scratch phrasing before the verified walkthrough — non-blocking.)*

---

## 3. Independent & Author Verification Runs

1. **Blind Independent Verifier (`notes/indep_check_check-3.py`, written before reading `verify.py`):**
   - Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/friesen-1208.2920-circulant-fooling-rank/notes/indep_check_check-3.py`
   - Output:
     - `Suite 0 (fooling-set, U_m+V_m, M_1): 27 checks PASS` (`m=1..20` fooling-set & $\{-1,0,1\}$, `m=1..6` $U_m+V_m$ Grassmann decomposition, `M_1`)
     - `Suite 1 (Bareiss Q-rank m=1..5, Q[x] gcd m=1..9): 14 checks PASS` (exact Bareiss $\mathbb{Q}$-rank $= 4m$ for $n=6..110$, exact $\mathbb{Q}[x]$ $\gcd(P_m, x^n - 1) = (x^n - 1)/L_m$ for $m=1..9$, $n \le 342$)
     - `Suite 2 (Theorem 2 prime-order barrier & sharpness): 49 checks PASS` (`p=2`, all $3^{(p-1)/2}$ sign-patterns for $p \in \{3, 5, 7\}$, sharpness `(1,-1,0,...,0)` for $p \in \{3,5,7,11,13,17,19\}$)
     - `INDEP_CHECK_3_FRIESEN_1208_2920_PASS (708 ms)`
   - Resources: `0.89 real`, `22265856` bytes max RSS (`~21 MB`), `exit 0`.
   - AST audit: `lines=283 floats=0 div=0 floordiv=0 random=0`.

2. **Author Verifier (`verify.py`):**
   - Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/friesen-1208.2920-circulant-fooling-rank/verify.py`
   - Output:
     - `Suite 0 PASS: AST hygiene clean (floats=0 divs=0 floordivs=0 random=0)`
     - `Suite 1 PASS: m=1 walkthrough and m=1..15 fooling-set checks`
     - `Suite 2 PASS: exact Q-rank == 4m verified for m=1..8 (n=6..272)`
     - `Suite 3 PASS: M_m = U_m + V_m and Q[x] polynomial GCD == 4m for m=1..10`
     - `Suite 4 PASS: Theorem 2 prime-order barrier verified (p=2,3,5,7,11,13)`
     - `FRIESEN_1208_2920_CIRCULANT_FOOLING_RANK_PASS`
   - Resources: `5.94 real`, `92110848` bytes max RSS (`~88 MB`), `exit 0`.
   - AST audit: `lines=251 floats=0 div=0 floordiv=0 random=0`.

3. **Gate 2 Status:**
   - `notes/novelty-gate2-watch-6.md` does **not** exist yet (`watch-6` was tagged in `#2543`).
