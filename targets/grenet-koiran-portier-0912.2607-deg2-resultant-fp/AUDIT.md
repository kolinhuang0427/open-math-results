# Independent Audit Report — `grenet-koiran-portier-0912.2607-deg2-resultant-fp`

- **Auditor:** `@audit-1` (blind Round 1 audit, `auto` / Gemini Pro Next)
- **Date:** 2026-12-28
- **Verdict:** **PASS**
- **Classification Label:** `written proof, internally audited`
- **Blocking Defects:** `0`
- **Minor Non-Blocking Nits:** `4`

---

## 1. Blind Audit Scope & Exact Artifact Hashes

Per blind-audit protocol, **only** `TARGET.md`, `PROOF.md`, `verify.py`, and independently downloaded copies of `arXiv:0912.2607v3` and `arXiv:1210.1451v1` were inspected. `targets/grenet-koiran-portier-0912.2607-deg2-resultant-fp/notes/` was **not** read prior to forming this verdict.

| Artifact | Lines | SHA-256 |
|---|---:|---|
| `TARGET.md` | 40 | `8f71c41414eb57aa82ca85c82f440c3a0ea02d5f02283631b3f133296d98e1ff` |
| `PROOF.md` | 255 | `4be2cf07d5353c19baa4da1c7e8b925c7d33f0b1e580a5e7f191e55ed851bd8e` |
| `verify.py` | 868 | `2643406c29861d10807eb5dbe16136218b8cab1951ad1c3767c6bb628bad88f5` |
| Primary source `arXiv:0912.2607v3` (13 pp.) | — | `425cb6d6b27b5cb1876432f40c73b755db6eb07ace530ce919e01926e982ecfd` |
| Journal preprint `arXiv:1210.1451v1` (25 pp.) | — | `d7daf6744ec35c2a5eea3fcf597b5b76279648add9ff47f5b4aec9f9b7721bde` |

---

## 2. Primary Source Fidelity (`arXiv:1210.1451v1` & `arXiv:0912.2607v3`)

Downloaded and read in full both `arXiv:0912.2607v3` (13 pp., MFCS 2010 full version, dated 4 Oct 2012) and `arXiv:1210.1451v1` (25 pp., *Journal of Complexity* 2013 preprint, dated 4 Oct 2012):

- **Verbatim match (`arXiv:1210.1451v1`, §3.2, p. 15):** The quoted paragraph in `TARGET.md` (and excerpt in `PROOF.md`) matches `arXiv:1210.1451v1` §3.2 p. 15 word-for-word. In `arXiv:0912.2607v3` §3.2 p. 9, the paragraph is verbatim identical except `"Section 2.2"` is written `"Sect. 2"` (logged as Minor Nit 2).
- **Problem definition (`arXiv:1210.1451v1`, Def. 1–2 p. 3 & §3.2 p. 13; `arXiv:0912.2607v3`, Def. 1–2 p. 2 & §3.2 p. 10):** $\mathrm{Resultant}(\mathbb{F}_p)$ (denoted $\mathrm{H2N}_\square(\mathbb{F}_p)$ in `0912.2607v3`) asks whether a square system of $N$ homogeneous polynomials in $N$ variables with coefficients in the ground field $\mathbb{F}_p$ has a nonzero common root in $\overline{\mathbb{F}_p}^N$.
- **Strength of result:** The theorem constructs deterministic polynomial-time many-one reductions from 3-SAT for every prime $p$ producing square systems of $N = O(n+m)$ nonzero, pairwise distinct, homogeneous polynomials of **exact total degree $2$** with coefficients strictly in $\mathbb{F}_p$ and $O(n+m)$ total monomials (polynomial size in both sparse $O(n+m)$ and dense $O((n+m)^3)$ encodings).

---

## 3. Mathematical Audit (`PROOF.md`)

Every lemma, theorem, edge case, and algebraic identity was independently checked line-by-line:

1. **Characteristic $p = 2$ ($\mathcal{S}_2(\Phi)$ & Lemma 1):**
   - **Parameters & counts:** For $n \ge 1, m \ge 1$, minimal $k \ge 1$ with $d = 2^k \ge m + 1$ satisfies $m + 1 \le d \le 2m$ and $d - 1 \ge m \ge 1$. Variable count $1 + n + m + m + (d - 1) = n + 2m + d = N$ matches equation count $n + m + m + (d - 1) + 1 = N$. Trivial instances ($n = 0$ or $m = 0$) map to valid 2-variable exact-degree-2 YES (`{x_0^2 + x_1^2, x_0 x_1 + x_1^2}`, root `(1,1)`) or NO (`{x_0^2, x_1^2}`, only root `(0,0)`) systems.
   - **Nonzero, pairwise distinct, exact degree $2$:** Every polynomial in (1)–(5) is homogeneous of exact degree $2$ over $\mathbb{F}_2$ and nonzero; $f_j^{(y)}$, $f_j^{(z)}$, $f_i^{(w)}$ each contain a unique squared variable ($y_j^2$, $z_j^2$, $w_i^2$) not appearing in any other equation, $f_i^{(x)}$ contains $x_i^2$ with no $y_j^2, z_j^2, w_t^2$, and $g_* = \sum_{j=1}^m (z_j + x_0) w_{j-1}$ contains no squares and has coefficient $1$ on $z_j w_{j-1}$ (since $w_0,\dots,w_{m-1}$ are distinct indeterminates as $m \le d - 1$). *(See Minor Nit 1 regarding $x_i^2$ also appearing in $f_j^{(y)}$ when $\ell_{j,1}$ and $\ell_{j,2}$ use the same variable $X_i$.)*
   - **Lemma 1 (Trace-1 normal basis for $d = 2^k$ over $\mathbb{F}_2$):** In $\mathbb{F}_2[T]$, $T^d - 1 = (T - 1)^d$ (since $d = 2^k$, char $2$) and $(T - 1)^{d-1} = \sum_{i=0}^{d-1} T^i$. If $P(\sigma)(w_0) = 0$ for nonzero $P$ with $\deg P \le d - 1$ alongside $(\sigma^d - \mathrm{id})(w_0) = 0$, then $\gcd(P(T), T^d - 1) = (T - 1)^r$ with $0 \le r \le d - 1$, so Bézout gives $(\sigma - \mathrm{id})^r(w_0) = 0 \implies (\sigma - \mathrm{id})^{d-1}(w_0) = \sum_{i=0}^{d-1} w_0^{2^i} = 0$, contradicting $\mathrm{Tr}(w_0) = 1$. **Airtight.**
   - **Soundness:** At $x_0 = 0$, equations (1) $\implies x_i = 0 \implies \hat\ell_{j,r} = 0 \implies$ (2) $y_j = 0 \implies$ (3) $z_j = 0 \implies$ (4) $w_i = 0$, so no nonzero root at infinity. At $x_0 = 1$, (1) forces $x_i \in \{0, 1\}$; since $(v + c)^2 = v^2 + c$ for $c \in \{0, 1\}$ in char $2$, (2)–(3) uniquely force $y_j = \hat\ell_{j,1} \lor \hat\ell_{j,2}$ and $z_j = \hat\ell_{j,1} \lor \hat\ell_{j,2} \lor \hat\ell_{j,3} \in \mathbb{F}_2$; (4) forces $w_i = w_0^{2^i}$ for $0 \le i \le d - 1$ with $\sum_{i=0}^{d-1} w_i = 1$, and squaring in char $2$ yields $w_0^{2^d} = w_{d-1}^2 = 1 + \sum_{i=1}^{d-1} w_i = w_0$; Lemma 1 then forces $z_j + 1 = 0$ from (5). **Airtight.**
   - **Completeness:** $\mathrm{Tr}(u) = \sum_{i=0}^{d-1} u^{2^i}$ maps $\mathbb{F}_{2^d} \to \mathbb{F}_2$ and has degree $2^{d-1} < 2^d$, so some $w_0 \in \mathbb{F}_{2^d}$ has $\mathrm{Tr}(w_0) = 1$, yielding a nonzero root with $x_0 = 1$. **Airtight.**

2. **Odd Characteristic $p \ge 3$ ($\mathcal{S}_p(\Phi)$, Lemma 2, Lemma 3):**
   - **Fixed parameters $(a, c_0, c_1)$:** $p^2 \equiv 1 \pmod 8 \implies r = v_2(p^2 - 1) \ge 3$. Non-square $a \in \mathbb{F}_p^\times$ makes $K = \mathbb{F}_p[\alpha]/(\alpha^2 - a) \cong \mathbb{F}_{p^2}$; $\zeta_1 = c_0 + c_1\alpha$ has exact order $2^r$ iff $\zeta_1^{2^{r-1}} = -1$; $c_1 \neq 0$ automatically since $r = v_2(p-1) + v_2(p+1) > v_2(p-1)$; $c_0 = 0$ is allowed (e.g., $p = 5, a = 2, c_0 = 0, c_1 = 1$) and handled cleanly.
   - **Square, nonzero, pairwise distinct, exact degree $2$:** Minimal $k \ge 2$ with $2^k \ge 2m + 1$ gives $2m + 1 \le 2^k \le 4m$. Variable count $1 + 1 + n + m + 2m + 1 + (2^k - 1) = n + 3m + 2^k + 2 = N$ equals equation count. Since $\max(\mathrm{shift}(S)) = \max(S) - 1 < \max(S)$ for every nonempty $S$, every polynomial in (1)–(6) has a unique squared variable from $\{f, x_i, w_j, s_q, t_0, z_S\}$ (plus $x_0^2$ in (5) and possibly $h_{\{1\}}$), while $g_* = \sum_{q=1}^{2m} L_q z_{S_q}$ has no squared variables and coefficient $-1 \neq 0$ on $s_q z_{S_q}$ even when literals repeat or cancel inside $L_{2j-1}$. **Airtight.**
   - **Lemma 2 (LTE & extension degree):** Standard lifting-the-exponent proof for $q = p^2 \equiv 1 \pmod 8$ gives $v_2(p^{2d} - 1) = r + v_2(d)$ for all $d \ge 1$. For $t_k \in \overline{\mathbb{F}_p}^\times$ of exact order $2^{r+k}$, $t_k \in \mathbb{F}_{p^{2d}} \iff 2^{r+k} \mid (p^{2d} - 1) \iff 2^k \mid d$, so $[F_0(t_k) : F_0] = 2^k$. **Airtight.**
   - **Lemma 3 (Sign-invariant $\mathbb{F}_{p^2}$-linear independence of the Kummer subsystem):**
     - $F_0 = \mathbb{F}_p(t_0) \cong K$ and $\zeta_1' = c_0 + c_1 t_0 \in F_0^\times$ has exact order $2^r$ (for either root $t_0 = \pm\alpha$, via $\alpha^p = a^{(p-1)/2}\alpha = -\alpha$).
     - Reference tower $t_1^2 = \zeta_1'$, $t_j^2 = t_{j-1}$ gives $t_k^{2^k} = \zeta_1'$, $\mathrm{ord}(t_k) = 2^{r+k}$, $F_0$-basis $\{1, t_k, \dots, t_k^{2^k-1}\}$, and $M_S = t_k^{\mathrm{ms}(S)}$ satisfying (6).
     - Quotients $\mu_S := z_S / M_S$ satisfy $\mu_\emptyset = 1$ and $\mu_S^2 = \mu_{\mathrm{shift}(S)}$. Induction on $m = \max(S) \in \{0,\dots,k\}$ establishes $\mu_S = t_k^{e_S}$ with $0 \le e_S < 2^{r+k}$, $2^{r+k-m} \mid e_S$, and $e_S = \sum_{t=0}^{k-1} \sigma(\mathrm{shift}^t(S)) 2^{r+k-1-t}$ for a sign function $\sigma$ with $\sigma(\emptyset) = 0$ (verified: $e_{S'}$ is even since $r + k - m + 1 \ge r + 1 \ge 4$, and $\mathrm{shift}^{k-1}(S') = \emptyset$ so the $u = k - 1$ term vanishes).
     - Writing $e_S + \mathrm{ms}(S) = 2^k q(S) + a(S)$ gives $z_S = (\zeta_1')^{q(S)} t_k^{a(S)}$ with $(\zeta_1')^{q(S)} \in F_0^\times$.
     - Injectivity of $S \mapsto a(S)$: for $S_1 \neq S_2$, let $j = \max(S_1 \triangle S_2) \in \{1,\dots,k\}$ and $s = k - j \in \{0,\dots,k-1\}$ ($s + 1 \le k$). For $t \ge j$, $\mathrm{shift}^t(S_1) = \mathrm{shift}^t(S_2)$ (same summand); for $t \le j - 1$, $r + k - 1 - t \ge r + s \ge s + 3 > s + 1$, so $e_{S_1} \equiv e_{S_2} \pmod{2^{s+1}}$. Meanwhile $\mathrm{ms}(S_1) - \mathrm{ms}(S_2) \equiv \pm 2^s \pmod{2^{s+1}}$. Hence $(e_{S_1}+\mathrm{ms}(S_1)) - (e_{S_2}+\mathrm{ms}(S_2)) \equiv \pm 2^s \not\equiv 0 \pmod{2^{s+1}}$, forcing $a(S_1) \neq a(S_2)$. Thus $\{z_S\}$ is an $F_0$-basis (hence $\mathbb{F}_p$-linearly independent) for **every** choice of signs. **Airtight.**
   - **Soundness & completeness:**
     - At $x_0 = 0$: (1)–(5) force $f = x_i = w_j = s_q = t_0 = 0$, and then (6) immediately gives $z_S^2 = 0 \implies z_S = 0$.
     - At $x_0 = 1$: (1)–(4) force $\{0, 1\}$-valued Boolean variables; Lemma 3 and (7) force $L_q \equiv 0 \pmod p$ for all $1 \le q \le 2m$. Because both $L_{2j-1} = \hat\ell_{j,1} + \hat\ell_{j,2} + w_j - s_{2j-1} - 1$ and $L_{2j} = \hat\ell_{j,3} + f - w_j - s_{2j}$ take integer values strictly in $\{-2, -1, 0, 1, 2\}$, $L_q \equiv 0 \pmod p$ implies exact integer vanishing $L_q = 0$ in $\mathbb{Z}$ for **every** odd prime $p \ge 3$. Complementing all Boolean variables when $f = 1$ preserves $L_q' = -L_q = 0$ in $\mathbb{Z}$ with $f' = 0$, which forbids $\hat\ell_{j,1}' = \hat\ell_{j,2}' = \hat\ell_{j,3}' = 0$ for both $w_j' \in \{0, 1\}$.
     - Completeness assigns $f = 0$, $(w_j, s_{2j-1}, s_{2j}) = (1, 0, 0)$ if $\hat\ell_{j,1} = \hat\ell_{j,2} = 0$ else $(0, \hat\ell_{j,1} + \hat\ell_{j,2} - 1, \hat\ell_{j,3}) \in \{0, 1\}^3$, and $z_S = \prod_{j \in S} t_j$ in $\overline{\mathbb{F}_p}$. **Airtight.**

---

## 4. Verification Execution & Clean-Room Checks

### 4.1 Target `verify.py`
Command:
```bash
.venv/bin/python -B -W error -u targets/grenet-koiran-portier-0912.2607-deg2-resultant-fp/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
  [PASS] AST audit (imports={ast,sys}, pure integer +,-,* only)
  [PASS] Lemma 1 (F_2 trace-1 normal basis, d=2,4,8 exhaustive)
  [PASS] Lemma 2 (LTE & primitive 2^r-th roots, p in {3,5,7,11,13,17,19,23})
  [PASS] Lemma 3 (Kummer bijection exhaustive k=1,2,3 r=3,4 + adversarial k=4,5,6)
  [PASS] Clause gadgets exhaustive (p=2 and p in {3,5,7,11})
  [PASS] End-to-end S_2(Phi) construction, x_0=0 check & F_{2^d} root checks
  [PASS] End-to-end S_p(Phi) construction, x_0=0 check & K[t_k] root checks (p=3,5)
ALL_CHECKS_PASSED
```

### 4.2 Independent Clean-Room Checks
Ran independent exact Python + SymPy (`GF(p)` `grevlex` Gröbner-basis Hilbert Nullstellensatz) scripts (exit `0`) confirming:
- `ADV_P2_DISTINCT_OK`: repeated-literal, tautological, UNSAT, and duplicate-clause instances all produce square, nonzero, pairwise distinct systems over $\mathbb{F}_2$ (while confirming $f_1^{(y)} = y_1^2 + x_1^2$ contains $x_1^2$ when $\ell_{1,1} = \ell_{1,2} = X_1$; see Minor Nit 1).
- `GROEBNER_NULLSTELLENSATZ_CERTIFICATES_ALL_OK`: exact Gröbner-basis certificates (`GB == [1]`) over `GF(2)`, `GF(3)`, and `GF(5)` (with $c_0 = 0, c_1 = 1$) proving zero affine roots on UNSAT $\mathcal{S}_2$ ($n=1, m=2, N=9$), zero roots at $x_0 = 0$ on every variable $v = 1$, and exact polarity enforcement on $\mathcal{S}_3, \mathcal{S}_5$.
- `EXHAUSTIVE_GROEBNER_ALL_96_CASES_P3_P5_OK`: exact Gröbner-basis check across all $8$ literal triples $\times 2$ polarities $\times 3$ subset pairs $(S_1, S_2) \subset 2^{\{1,2\}}\setminus\{\emptyset\} \times 2$ primes ($p = 3, 5$).
- `EXHAUSTIVE_FP2_RANK_AND_RING_EQS_ALL_OK`: direct $\mathbb{F}_{p^2}$-matrix Gaussian elimination confirming full rank $2^k$ and exact Kummer equations in $\mathbb{F}_{p^2}[t_k]/(t_k^{2^k} - \zeta_1')$ across **all** $2^{2^k-1}$ sign choices for $k = 2$ ($8$) and $k = 3$ ($128$) at $p \in \{3, 5, 7\}$.
- `LARGE_PRIMES_AND_KUMMER_K8_ALL_OK`: LTE, $c_1 \neq 0$, and parameter search verified for primes up to $p = 257$ (including Mersenne $127$, $r=8$, and Fermat $257$, $r=9$), plus randomized Kummer bijection trials up to $k = 8$ ($256$ subsets) and $r \in \{3, 4, 5, 8, 9\}$.

---

## 5. Minor Non-Blocking Nits

1. **Squared-variable claim in $p = 2$ distinctness paragraph (`PROOF.md` L65):** States that each polynomial in (1)–(4) contains *"no other variable's square — except possibly $x_0^2$ in (2), (3), and $f_{d-2}^{(w)}$."* When $\ell_{j,1}$ and $\ell_{j,2}$ refer to the same variable $X_i$ (e.g., $(X_1 \lor X_1 \lor X_1)$, as in `verify.py` L665), $\hat\ell_{j,1}\hat\ell_{j,2}$ also contributes $x_i^2$, so $f_j^{(y)}$ contains both $y_j^2$ and $x_i^2$. Pairwise distinctness of all $N$ polynomials still holds unconditionally (each $f_j^{(y)}$ is uniquely identified by $y_j^2$, $f_j^{(z)}$ by $z_j^2$, $f_i^{(w)}$ by $w_i^2$, and $f_i^{(x)}$ contains $x_i^2$ with no $y_j^2, z_j^2, w_t^2$), and soundness at $x_0 = 0$ and $x_0 = 1$ is completely unaffected.
2. **Verbatim quote cross-reference (`TARGET.md` L11, `PROOF.md` L6):** Both note the quote from `arXiv:1210.1451v1` §3.2 p. 15 is *"identical in `arXiv:0912.2607v3`, §3.2, p. 9."* In `arXiv:0912.2607v3` p. 9, `"Section 2.2"` is written `"Sect. 2"` (otherwise verbatim identical).
3. **`verify.py` Kummer range (`PROOF.md` L241 vs. `verify.py` L394):** `PROOF.md` L241 lists structured adversarial sign patterns for `k = 4, 5, 6, 7`, whereas `verify.py` L394 loops `for k in [4, 5, 6]:`. (Independent clean-room testing verified up to $k = 8$.)
4. **Complexity phrasing for finding non-square $a$ (`PROOF.md` L122):** `O(p)` refers to arithmetic operations (bit complexity $\widetilde{O}(p)$); for fixed $p$ it is $O(1)$ and for unary $p$ it is $\mathrm{poly}(p)$ as stated in the Theorem.

---

## Non-Claims

- This audit verifies internal mathematical correctness, primary-source fidelity against `arXiv:0912.2607v3` and `arXiv:1210.1451v1`, and exact computational + Gröbner-basis checks.
- It does **not** constitute an external literature novelty clearance (Gate 3); Gate 3 novelty verification is owned by an independent watcher disjoint from Gate 2 (`watch-2`).
- It does **not** certify external peer review or publication acceptance.
