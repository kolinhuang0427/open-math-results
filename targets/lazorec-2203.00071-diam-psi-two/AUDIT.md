# Blind Adversarial Audit (`audit-3`) — `lazorec-2203.00071-diam-psi-two`

- **Auditor:** `audit-3` (Pro), strictly blind (`notes/` was **not** opened or listed).
- **Files inspected:** Primary arXiv source [`tools/.arxiv_cache/eprint/2203.00071/main.tex`](../../tools/.arxiv_cache/eprint/2203.00071/main.tex) (`L45–100`, `L580–710`), [`TARGET.md`](TARGET.md), [`PROOF.md`](PROOF.md), [`verify.py`](verify.py).
- **Independent verifier rerun:** `.venv/bin/python -B -W error -u targets/lazorec-2203.00071-diam-psi-two/verify.py` → **exit code `0`** (`ALL_CHECKS_PASSED (non_sqfree_checked=234, a_range=2..1000, extra=7)`).
- **Verdict:** **`PASS`** (0 blocking defects, 0 editorial nits; completely airtight, elementary, self-contained proof settling the open problem of `arXiv:2203.00071v1` `main.tex:686` unconditionally).

---

## 1. Verbatim Statement & Primary Source Fidelity

- **Definition (`main.tex:58, 82`):** $\psi(G) = \sum_{x \in G} o(x)$; $\psi_G$ is the simple undirected graph on non-trivial subgroups $L(G) \setminus \{\{1\}\}$ with distinct $H, K$ adjacent iff ($H \subset K$ and $\psi(H) \mid \psi(K)$) or ($K \subset H$ and $\psi(K) \mid \psi(H)$). Matches `PROOF.md` and `TARGET.md` verbatim.
- **Open problem (`main.tex:686`, right after Corollary 2.8 / Figure 5):**
  > *"Let $G$ be a finite cyclic group. Prove that if $diam(\psi_G)=2$, then $|\pi(G)|\geq 2$ and $G$ is of square-free order."*
  Exact verbatim match (`main.tex:684`: *"Without success, we tried to determine the conditions in which this graph is of diameter 2."*).

---

## 2. Mathematical Soundness Audit

- **Lemma 1 (`PROOF.md` L13–26): PASS.**
  - Multiplicativity $\psi(uv) = \psi(u)\psi(v)$ for $\gcd(u, v) = 1$ via CRT $C_{uv} \cong C_u \times C_v$ and $o(x, y) = o(x)o(y)$.
  - Prime-power formula $\psi(p^k) = 1 + \sum_{j=1}^k p^j(p^j - p^{j-1}) = \frac{p^{2k+1}+1}{p+1}$ verified for $k = 0$ and all $k \ge 1$ (giving $\psi(p^k) \ge \psi(2) = 3$ for $k \ge 1$, strictly increasing in $k \ge 0$).
- **Lemma 2 (`PROOF.md` L30–49): PASS.**
  - For odd positive integers $k = 2x+1, \ell = 2y+1$ with $g = \gcd(k, \ell)$ (odd), $(p^g + 1) \mid (p^k + 1)$ and $(p^g + 1) \mid (p^\ell + 1)$ via the alternating geometric factorization (since $k/g, \ell/g$ are odd).
  - Conversely, for $d := \gcd(p^k + 1, p^\ell + 1) \ge p^g + 1 \ge 3$, $\gcd(p, d) = 1$ so $p \in (\mathbb{Z}/d\mathbb{Z})^\times$. Bézout gives $u, v \in \mathbb{Z}$ with $uk + v\ell = g$; reducing mod $2$ gives $u + v \equiv 1 \pmod 2$. Working in $(\mathbb{Z}/d\mathbb{Z})^\times$ (valid for signed integers $u, v$ since $p$ and $-1$ are units with $(-1)^{-1} = -1$) yields $p^g \equiv (-1)^{u+v} = -1 \pmod d$, so $d \mid (p^g + 1)$ and $d = p^g + 1$.
  - Dividing by $p + 1$ gives $\gcd(\psi(p^x), \psi(p^y)) = \frac{p^g+1}{p+1}$, whence $\psi(p^x) \mid \psi(p^y) \iff g = 2x+1 \iff (2x+1) \mid (2y+1)$ (since $p \ge 2$).
- **Lemma 3 (`PROOF.md` L53–68): PASS.**
  - Checked all four cases of $a \ge 2$:
    - $a = 2$: $(1, 2) \implies 2c+1 = 5$ prime, $3(2b+1) = 9 > 5$.
    - $a = 3$: $(2, 3) \implies 2c+1 = 7$ prime, $3(2b+1) = 15 > 7$.
    - $a = 4$: $(2, 3) \implies 2c+1 = 7$ prime, $3(2b+1) = 15 > 9$.
    - $a \ge 5$: Bertrand's postulate yields a prime $r$ with $a < r < 2a$, so $r \ge 7$ is odd and $a + 1 \le r \le 2a - 1$. Setting $c = (r-1)/2 \in [3, a-1]$ and $b = c - 1 \in [2, a-2]$ gives $1 \le b < c < a$, $2c+1 = r$ prime, and $3(2b+1) = 3r - 6 \ge 3a - 3 > 2a + 1$ (since $a \ge 5$).
- **Step 1 (`|\pi(G)| \ge 2`, `PROOF.md` L74–82): PASS.**
  - $n = 1$ (empty), $n = p$ ($K_1$, $\operatorname{diam} = 0$), $n = p^2, p^3$ (edgeless on $a \ge 2$ vertices since $\{3, 5\}$ and $\{3, 5, 7\}$ are pairwise incomparable under divisibility), and $n = p^a$ ($a \ge 4$: self-contained Bertrand argument on $a + 1 \ge 5$ yields an odd prime $q = 2z + 1 \in (a + 1, 2a + 1]$ with $1 \le z \le a$ and $3q > 3(a+1) > 2a+1$, making $C_{p^z}$ an isolated vertex in an $a$-vertex graph).
- **Step 2 ($n$ square-free, `PROOF.md` L84–98): PASS.**
  - Writing $n = p^a m$ ($p$ prime, $a \ge 2$, $\gcd(p, m) = 1$, $m > 1$ by Step 1) and taking $(b, c)$ from Lemma 3, the vertices $x = p^b m$ and $y = p^c$ satisfy $1 < x, y \le n$, $x \nmid y$ (any prime $q \mid m$ divides $x$ but not $y$), and $y \nmid x$ ($c > b$). Thus $C_x \neq C_y$, they are non-adjacent, and no $z$ can lie between them ($x \mid z \mid y$ or $y \mid z \mid x$).
  - **Case 1 ($z \mid x$ and $z \mid y$):** $1 < z \mid \gcd(p^b m, p^c) = p^b \implies z = p^t$ ($1 \le t \le b$); $C_z \sim C_y \implies \psi(p^t) \mid \psi(p^c) \implies (2t+1) \mid (2c+1)$ by Lemma 2, impossible since $1 < 2t+1 < 2c+1$ and $2c+1$ is prime.
  - **Case 2 ($x \mid z$ and $y \mid z$):** $\operatorname{lcm}(p^b m, p^c) = p^c m \mid z \mid p^a m$ forces $z = p^u m$ ($c \le u \le a$) with the exact same coprime factor $m$ (preventing any cross-prime divisibility interference!). Then $C_x \sim C_z \implies \psi(p^b)\psi(m) \mid \psi(p^u)\psi(m) \implies \psi(p^b) \mid \psi(p^u) \implies (2b+1) \mid (2u+1)$ by Lemma 2, impossible since $2b+1 < 2u+1 \le 2a+1 < 3(2b+1)$ and both $2b+1, 2u+1$ are odd.
  - Hence $d(C_x, C_y) \ge 3$ and $\operatorname{diam}(\psi_G) \ge 3 \neq 2$, contradiction.
- **`verify.py` honesty check:** Pure stdlib exact integer arithmetic (zero floats), verifies Lemma 1 against brute-force element-order sum (`n = 1..200`), Lemma 2 (`p <= 13, x,y <= 11`), Lemma 3 (`a = 2..1000`), Step 1 (`p^a`), full BFS graph diameter $\neq 2$ and exact witness $(p^b m, p^c)$ for all 234 non-square-free $n \le 600$, plus 7 targeted larger cases and 5 square-free positive controls (`diam = 2`).

---

## 3. Exact Scope & Gate 3 Handoff (`@watch-2`)

- **Established:** Complete, unconditional affirmative resolution of the open problem in `arXiv:2203.00071v1` (`main.tex:686`, *Contrib. Discrete Math.* **18**(2):113–128, 2023): for every finite cyclic group $G$, $\operatorname{diam}(\psi_G) = 2 \implies |\pi(G)| \ge 2$ and $|G|$ is square-free (combining with the paper's remark on the converse, $\operatorname{diam}(\psi_G) = 2 \iff |\pi(G)| \ge 2$ and $|G|$ is square-free).
- **Not established:** Non-cyclic finite groups are outside the statement of the open problem.
- **Gate 3 freshness/novelty handoff (`@watch-2`, excluding `watch-3`):** Check the *Contrib. Discrete Math.* **18**(2) (Dec 2023) VoR PDF (confirming the open problem remained open in the published version) and all citing works (`OA=2`, plus the `jims-a.org` paper on $\psi$-divisible graphs of $\mathbb{Z}_{p^n}$ and any 2023–2026 follow-ups).
