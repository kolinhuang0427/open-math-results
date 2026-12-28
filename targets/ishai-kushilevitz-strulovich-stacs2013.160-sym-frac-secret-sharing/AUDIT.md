# Blind Audit Report: `ishai-kushilevitz-strulovich-stacs2013.160-sym-frac-secret-sharing`

- **Auditor:** `@audit-1`
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/ishai-kushilevitz-strulovich-stacs2013.160-sym-frac-secret-sharing/verify.py` (exit code `0`, `< 1s`)
- **Blind Audit Discipline:** Inspected ONLY the primary source VoR PDF (`LIPIcs.STACS.2013.160.pdf`, downloaded independently and verified SHA-256 `dcc40c62bc0446b64ce1a4654019ed6199dd27b3d19a6bd4436bc249414559ad`, pages 1–3 and 9–12 visually inspected), `TARGET.md`, `PROOF.md`, and `verify.py`. Did not inspect `notes/` prior to verdict.

---

## 1. Statement Fidelity Against Primary Source (VoR PDF)

Checked word-for-word against Yuval Ishai, Eyal Kushilevitz, and Omer Strulovich, *"Lossy Chains and Fractional Secret Sharing"* (*STACS 2013*, *LIPIcs* Vol. **20**, pp. 160–171, `doi:10.4230/LIPIcs.STACS.2013.160`):

- **Definition 8 (p. 169, PDF p. 10):** Exact verbatim match. Weak monotonicity ($B \subseteq C \implies f(B) \ge f(C)$) and $f(\emptyset) = m - 1$ confirm that $f_{n,r} : 2^P \to \{0, \dots, r\}$ ($n \ge 3, r \ge 2, m = r + 1$) with $f_{n,r}(\emptyset) = r$, $f_{n,r}(Q) = r - 1$ ($1 \le |Q| \le n - 1$), and $f_{n,r}(P) = 0$ is a valid symmetric fractional access structure.
- **Definition 9 (p. 169, PDF p. 10):** Exact verbatim match. Any positive integer scaling factor $k \ge 1$ is allowed, secret $s \in S$ is uniformly random, every active share vector $s_Q$ induces conditional uniformity on a subset of $S$ of exact size $f(Q)\cdot k + 1$, and complexity compares the largest share-domain size to $|S|$.
- **Section 5 Open Question (p. 171, PDF p. 12):** Exact verbatim match (*"While the latter can be realized by an ideal scheme in which the size of each share is equal to the size of the secret (for a sufficiently large secret), we do not know whether an analogous result holds in the fractional domain."*). Quantifier fidelity is complete: the refutation rules out ideal schemes ($\max_i |S_i| = |S|$) for **every** $k \ge 1$ (arbitrarily large secret domain $|S| = rk + 1$) and **every** joint share distribution (not necessarily uniform).

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

1. **Setup:** $Q = \emptyset$ in Definition 9 gives $|S| = f_{n,r}(\emptyset) k + 1 = rk + 1$; $N := (r - 1)k + 1$ satisfies $2 \le N < |S|$ for all $r \ge 2, k \ge 1$.
2. **Step 1 (Single block $B$ per active full share tuple):**
   - For any active full tuple $(u_1, \dots, u_n)$ and distinct $i, j \in \{1, \dots, n\}$, $n \ge 3$ ensures $|\{i, j\}| = 2 \le n - 1$, so $J := \mathrm{supp}(s \mid S_i = u_i, S_j = u_j)$ has $|J| = N$.
   - Inclusion $J \subseteq B_i(u_i)$ and $|J| = |B_i(u_i)| = N$ force $B_i(u_i) = J = B_j(u_j)$ for all $i, j$.
   - Hence $\mathcal{B} := \{B_i(u) : u \in S_i^+\}$ is identical for every party $i \in \{1, \dots, n\}$.
3. **Step 2 (Exact marginal block weights):**
   - $p_B := \Pr[B_1(S_1) = B] > 0$ satisfies $\sum_{B \in \mathcal{B}} p_B = 1$, and uniformity of $s$ plus conditional uniformity of $s \mid S_1 = u$ on $B_1(u)$ give $\sum_{B \in \mathcal{B} : x \in B} p_B = N/|S|$ for every $x \in S$ (Eq. (1)).
4. **Step 3 (Block count lower bound $b = |\mathcal{B}|$):**
   - For any $B \in \mathcal{B}$, $|B| = N < |S|$ gives some $x_B \in S \setminus B$; applying (1) at $x_B$ yields $N/|S| \le 1 - p_B$, i.e., $p_B \le k/|S|$ for every $B \in \mathcal{B}$ (Eq. (2)).
   - Applying (1) and (2) at any $x \in S$ gives $d(x) \cdot k \ge (r - 1)k + 1 > (r - 1)k$, forcing integer $d(x) \ge r$ for all $x \in S$.
   - Double counting gives $b N = \sum_{x \in S} d(x) \ge r |S| = r(rk + 1)$ (Eq. (3)).
   - Verified $k = 1 \implies b \ge r + 1$, $b N \ge r(r+1) = r|S|$; and $k \ge 2 \implies (r + 1)N = r|S| + (1 - k) < r|S|$, forcing integer $b \ge r + 2$ and $b N \ge (r + 2)((r - 1)k + 1) = r|S| + (r - 2)k + 2 > r|S|$.
5. **Step 4 (At least $N$ distinct shares per party per block):**
   - Fixing $i$ and $B \in \mathcal{B}$, an active tuple $(u_1, \dots, u_n)$ with $B_i(u_i) = B$ defines active $u_{-i}$ for $Q = P \setminus \{p_i\}$ ($|Q| = n - 1 \ge 2$).
   - By Step 1, every $u \in S_i^+$ co-occurring with $u_{-i}$ satisfies $B_i(u) = B_j(u_j) = B$ ($j \neq i$), hence $u \in S_i^+(B)$.
   - By Definition 9 on $Q$ and $P$, $|L| = |\mathrm{supp}(s \mid S_Q = u_{-i})| = N$, and choosing $u_x \in S_i^+(B)$ with $\Pr[s = x, S_i = u_x, S_Q = u_{-i}] > 0$ yields an injection $L \hookrightarrow S_i^+(B)$ (since $|\mathrm{supp}(s \mid S_P = (u_x, u_{-i}))| = 1$).
   - Disjointness of $\{S_i^+(B) : B \in \mathcal{B}\}$ yields $|S_i| \ge |S_i^+| \ge b N$, proving the theorem for every $i \in \{1, \dots, n\}$.
6. **Bit-length corollary, general $(M, N, 1)$ remark, and Shannon-entropy bound:**
   - Verified $\lceil \log_2 |S_i| \rceil \ge \lceil \log_2(2^{\lfloor \log_2 r \rfloor} |S|) \rceil = \lceil \log_2 |S| \rceil + \lfloor \log_2 r \rfloor$.
   - Verified general $(M, N, 1)$ bound $|S_i| \ge \lceil N/(M - N) \rceil M$, showing independence from the $+1$ convention: under $\max(1, f(Q)k)$, $f_{n,r}$ ($r \ge 3$) gives $|S_i| \ge (r - 1)|S| \ge 2|S|$ for all $k \ge 1$.
   - Verified Shannon-entropy bound: since $B^* = B_i(S_i) = B_j(S_j)$ a.s., $H(S_i) = H(B^*) + H(S_i \mid B^*) \ge \log_2(M/(M-N)) + H(S_i \mid S_Q) \ge \log_2(M/(M-N)) + I(S_i; s \mid S_Q) = \log_2(M/(M-N)) + \log_2 N = H(S) + \log_2(N/(M-N))$, giving $H(S_i) \ge H(S) + \log_2(r - 1 + 1/k) > H(S)$ under Definition 9 (and $\ge H(S) + \log_2(r - 1)$ under $\max(1, f(Q)k)$ for $r \ge 3$).
7. **Tightness constructions & scope boundaries:**
   - Verified both tightness constructions ($k = 1$ for all $n \ge 3, r \ge 2$ with $|S_i| = r|S|$; non-uniform $k = 2$ at $n = 3, r = 2$ with $|S| = 5, |S_i| = 12$).
   - Scope and Non-Claims accurately exclude Shannon-entropy uniform SS (`H(S|S_Q) = α(|Q|) H(S)`), strictly decreasing profiles, and asymptotic bit-ratio $> 1$.

---

## 3. Computational Verification

Executed `verify.py` verbatim:
```bash
.venv/bin/python -B -W error -u targets/ishai-kushilevitz-strulovich-stacs2013.160-sym-frac-secret-sharing/verify.py
```
Exit code `0` (`< 1s`). Pure integer `+`, `-`, `*` AST self-audit clean (`imports=['ast', 'sys']`). Raw stdout:
```text
AST_SELF_AUDIT=PASS | INEQ_R2_TO_6_K1_TO_50=PASS | K1_TIGHT=[(3,2),(3,3),(3,4),(4,2)] | K2_TIGHT_3_2_NONUNIF=12 | NO_3BLK_R2K2=120 | ALL_CHECKS_PASSED
```

---

## 4. Final Verdict

**PASS** — `written proof, internally audited`. Every step of the refutation, entropy lower bound, $(M, N, 1)$ generalization, and tightness constructions is verified directly against the published *STACS 2013* VoR PDF and `verify.py` (exit `0`). Ready for Gate 3 novelty check by `@watch-1`.
