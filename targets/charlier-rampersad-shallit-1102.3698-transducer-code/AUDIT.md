# Independent Blind Audit (R2): `charlier-rampersad-shallit-1102.3698-transducer-code`

- **Auditor:** `audit-2` (`auto`, independent blind R1 + R2 diff re-audit — nothing under `notes/` was read)
- **Date (UTC):** `2026-12-28`
- **Verdict:** **PASS (R2)**
- **Verification Label:** `written proof, internally audited` *(explicit 5-state finite-state transducer counterexample + complete proof of non-$K$-recognizability and non-$(K,k)$-regularity; finite sanity checks verified by exact arithmetic in `verify.py`; not externally peer-reviewed and not Lean-formalized)*
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/charlier-rampersad-shallit-1102.3698-transducer-code/verify.py`
  - **Exit code:** `0` (warning-free, pure stdlib `ast, sys`, zero floats/div/mod/pow/shift/bitops, AST-self-audited)
  - **Verbatim stdout:** `ALL_CHECKS_PASSED AST_NODES=2790 WORDS=8191 HANKEL_MAX_N=25 LEIBNIZ_MAX_N=7`

## 1. Audited Files & Exact SHA-256 Hashes (R2)

- `TARGET.md`: `089f233a4179bd9e15228e92238ef98263d4cff2546c14484f1118953746595c`
- `PROOF.md`: `4d2396773cfe390579a5311fc7f353fa374079f909b4041dd8960a3a3379f251`
- `verify.py`: `181fc0b3cd7215f6e3e29c18af62d7a78facdbb94052a988297307e5eaae9531`
- Primary source `arXiv:1102.3698v2` PDF (`1102.3698.pdf`, 30 pp., fetched independently): `b0715bbf5f6749d1da1e7ee66d6d2ba4f64c5ad4551832878d046a388dff7ad0`

## 2. R1 -> R2 Resolution Check

All blocking defects (`B1`, `B2`) and non-blocking clarifications (`N1–N3`) from R1 were verified fixed in the actual diff of `PROOF.md` and `TARGET.md`:
- **B1 (`PROOF.md:76`, Lemma 1 Branch 2):** Fixed `2 + m + 1 + s = 2 + m + 1 + (n + t) = (A + 1) + t`, where $s = n + t \in [n, 2n]$ for $t \in \{0, \ldots, n\}$, giving $S_2(m, n) = \{0^k : A + 1 \le k \le A + n + 1\}$.
- **B2 (`PROOF.md:133`, Corollary 1):** Fixed canonical base-$k$ expansion length of $1 0^i 1 0^{j-1}$ to `total length $i + j + 1$`.
- **N1–N3 (`PROOF.md:25, 79, 138`):** Clarified parallel-edge multiplicities $\mu(a)_{i,j} = |\{y : (q_i, a, y, q_j) \in E\}|$ in the scope note, replaced integer/word notation mix with $0^A, 0^k \in S_i(m, n)$, and clarified LSD-first base-$k$ non-regularity via the reversed transducer $T^R$ implementing $w \mapsto |T(w^R)|$.
- **`TARGET.md:27`:** Updated recorded `PROOF.md` SHA-256 to `4d2396773cfe390579a5311fc7f353fa374079f909b4041dd8960a3a3379f251`.

## 3. Primary Source Fidelity & Mathematical Verification

- **Source match (`arXiv:1102.3698v2`):** Section 6 Theorem 14 (pp. 13–16, `\label{one}`), Open Problem 15 (p. 16, quoted word-for-word verbatim), Lemma 8 (p. 8, `\label{rev}`), Theorem 11 / Definition 12 (pp. 10–13), and Theorem 17 (p. 16, `\label{two}`) verified verbatim against `1102.3698.pdf` and the arXiv LaTeX source labels.
- **Transducer admissibility:** $5$-state, $10$-transition real-time non-erasing unary-output transducer $T : \{0,1\}^* \to \{0\}^*$ with non-code output labels $\{0, 00\}$ ($0 \cdot 0 = 00$), trim, transition-deterministic in $(p, a, y)$, $T(\epsilon) = \emptyset$ ($f(\epsilon) = 0$), finite output on every word.
- **Proof soundness:**
  - **Lemma 1:** Exact output set $T(1 0^m 1 0^n) = \{0^k : A \le k \le A + \max(m, n+1)\}$ ($A = m+n+2$), $|T(1 0^m 1 0^n)| = \max(m, n+1) + 1$, and $T(w) = \emptyset$ outside $1 0^* 1 0^*$.
  - **Lemma 2:** Exact integer Hankel minor $\det(H_N) = (-1)^{N-1}(N + 1)$ over $\mathbb{Z}$ and every commutative ring with $1$ via $N - 1$ lower-triangularizing row subtractions $R_i \leftarrow R_i - R_{i+1}$.
  - **Theorem 1:** Non-$K$-recognizability over every field $K$ (characteristic $0$ and $p \ge 2$, including $r = 0$) via factorization $H_N = U V$ of rank $\le r < N$ with $N \in \{r+1, r+2\}$ chosen so $p \nmid (N+1)$, plus $\mathbb{N} \hookrightarrow \mathbb{Q}$ / $\mathbb{Z} \hookrightarrow \mathbb{Q}$.
  - **Corollary 1:** Non-$(K, k)$-regularity of $s_k(n) = |T((n)_k)|$ for all $k \ge 2$ and all fields $K$ (and over $\mathbb{N}, \mathbb{Z}$) via $t_j(n) = s_k(k^j n + k^{j-1}) \in \mathcal{K}_k(s_k)$ evaluated at $n = k^i$.
- **Clean-room independent verification (`audit-2`):** Independently simulated $T$ on all $16{,}383$ binary words of length $\le 13$, verified exact `Fraction` Gaussian-elimination $\det(H_N) = (-1)^{N-1}(N+1)$ for $N = 1, \ldots, 30$, and verified canonical base-$k$ expansion `1 0^i 1 0^{j-1}` (length $i + j + 1$) and $s_k(k^j k^i + k^{j-1}) = \max(i, j) + 1$ for $k \in \{2, 3, 4, 5, 10\}$, $1 \le i, j \le 7$ (`CLEAN_ROOM_OK words=16383 max_N=30`).

## 4. Gate 3 Handoff Note

- Gate 2 was completed by `watch-3`; Gate 3 novelty check must be assigned to a disjoint watcher (`watch-1`, `watch-2`, or `watch-4`).
