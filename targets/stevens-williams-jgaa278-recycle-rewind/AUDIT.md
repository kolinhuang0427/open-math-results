# Independent Blind Audit Report (R1) — `stevens-williams-jgaa278-recycle-rewind`

- **Auditor:** `audit-2` (blind R1 audit; `notes/` unread)
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited` (corroborated by finite pure-integer verifier `verify.py` and independent clean-room $\mathcal{G}_4$ cycle check)
- **Blocking issues:** `0`
- **Non-blocking notes:** `1` (`N1`)
- **Gate 3 advisory:** Prior Gate 2 watcher is `watch-1`; assign Gate 3 novelty check to a disjoint watcher (`watch-2`, `watch-3`, or `watch-4`).

---

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `TARGET.md` | `5370c9933a172a801d3fbd21c822995758f84328860a6836069da6a4aface731` |
| `PROOF.md` | `fc785a3f93248eedf2005682f760603cab4fcaeb99ea0ba83b979cdd43752d5e` |
| `verify.py` | `16ad83d755819f15223d6b9610e7e3d9518f97a7b7b3da5b0b0572d6bf96a5cc` |
| Primary VoR PDF (`https://jgaa.info/index.php/jgaa/article/download/paper278/2681`, 26 pp., 631,946 B) | `69b8f5f2250bdd568747def189b45c2117591d621dccb3ec9ee956d744b4b07e` |

---

## 2. Primary Source & Statement Fidelity

Verified verbatim against the downloaded *JGAA* Version of Record PDF (`paper278.pdf`, Vol. **16**(4):785–810, 2012, `doi:10.7155/jgaa.00278`, pp. 785–788, 796–800, 805–808):

- **Question 1 (§7.1, p. 806 / PDF p. 22):** Verbatim match — *"If $S$ is a Hamilton sequence for the rotator graph $\mathcal{G}_{n-1}$, then under what conditions on $S$ is $\mathrm{recycle}(S)$ a Hamilton sequence for the restricted rotator graph $\mathcal{R}_n(\{n-1, n\})$?"*
- **Conjecture 1 (§7.1, p. 806 / PDF p. 22):** Verbatim match — *"If $S = W_{n-1}$ is the canonical rewind sequence, then $\mathrm{recycle}(S)$ is a Hamilton sequence for the restricted rotator graph $\mathcal{R}_n(R)$ with $R = \{n-1, n\}$."*
- **Definitions (§1 pp. 786–788, §4.2–4.3 pp. 796–799):** Prefix-rotation $\sigma_r$, rotator graph $\mathcal{G}_m$, restricted rotator graph $\mathcal{R}_n(R)$, Hamilton sequence, $\mathrm{recycle}_n(r)$, $\mathrm{rewind}(S)$, canonical rewind sequence $W_2 = (2, 2)$, $W_k = \mathrm{rewind}(W_{k-1})$, Theorem 12 (p. 806), and the $\mathcal{G}_4$ counterexample $S$ + colliding node `15423` (p. 807) all match verbatim.
- **Scope:** Settles Question 1 and Conjecture 1 of §7.1 for all $n \ge 3$ and explicitly disclaims §7.2 items 1–5.

---

## 3. Line-by-Line Mathematical Audit

1. **Fact 1 & Lemma 1 (`PROOF.md` §2):**
   - The encoding $x = \alpha\,n\,\beta \mapsto (u(x), \kappa(x)) = (\beta\alpha, |\alpha| + 1)$ is a bijection $\Pi_n \xrightarrow{\sim} \Pi_{n-1} \times \{1, \dots, n\}$.
   - Verified every step of $\mathrm{recycle}_n(r)$ from $x^{(0)} = n \cdot p$ across all boundary cases ($n = 3, r = 2$; $n \ge 4, r = 2$; $n \ge 4, r = n - 1$): Head emits $(p, 1), (p, n), (p, n-1)$; the induction $x^{(2+j)} = p_{j+2} \cdots p_{n-1}\,n\,p_2 \cdots p_{j+1}\,p_1$ for $0 \le j \le r - 1$ holds with nonempty prefix $p_{j+2} \cdots p_{n-1}$ whenever $0 \le j \le r - 2 \le n - 3$, giving Middle $(p\,\sigma_i, n - i)$ ($2 \le i \le r - 1$) and $x^{(r+1)} = (p\,\sigma_r, n - r)$; trailing $\sigma_n$'s preserve $u$ and decrement $\kappa$ down to $2$ (Tail, empty when $r = n - 1$) and land at $x^{(n)} = n \cdot (p\,\sigma_r)$. Completely airtight.

2. **Theorem A — Exact solution to Question 1 (`PROOF.md` §3):**
   - Vertex-transitivity of $\mathcal{R}_n(\{n-1, n\})$ makes Hamiltonicity independent of start vertex, and $\max(S) = n - 1$ holds automatically for every Hamilton sequence of $\mathcal{G}_{n-1}$ ($n \ge 3$).
   - Exhaustive check of all five pair classes among Head, Middle, and Tail across the $L = (n-1)!$ blocks confirms Head–Head ($1, n-1, n$ distinct for $n \ge 3$), Head–Middle/Tail ($\{1, n-1, n\} \cap \{2, \dots, n-2\} = \emptyset$), Tail–Tail (distinct $p^{(t)}$), and Middle–Middle ($\sigma_i$ bijective) never collide, while Middle–Tail collides iff $\mathrm{in}_S(p\,\sigma_i) \le i$ (with $n - i \ge 2$ automatic since $i \le \mathrm{out}_S(p) - 1 \le n - 2$).
   - Hence $\mathrm{recycle}_n(S)$ is a Hamilton sequence iff ($\star$) holds: $\forall p \in \Pi_{n-1},\, \forall i \in \{2, \dots, \mathrm{out}_S(p) - 1\},\, \mathrm{in}_S(p\,\sigma_i) > i$. Remark cleanly recovers Theorem 12 (p. 806) and the p. 807 counterexample (`15423`). Completely airtight.

3. **Theorem B & Corollary — Proof of Conjecture 1 (`PROOF.md` §§4–5):**
   - Base $k = 2$: $W_2 = (2, 2)$ ends in $(2, 2)$, traces $21 \to 12 \to 21$, and ($\star_2$) holds vacuously.
   - Inductive step $k - 1 \to k$ ($k \ge 3$): length $k!$, trailing $(k, k)$ verified for both $k = 3$ ($W_3 = 2,3,3,2,3,3$) and $k \ge 4$ (tail has $k - 2 \ge 2$ copies of $k$).
   - Net right-actions $T = \sigma_{k-1}^{-2}$, $(T, k-1) = \sigma_{k-1}^{-1}$, $(T, k-1, k)$, and $(T, k)$ verified for both $k = 3$ ($m = 0$) and $k \ge 4$.
   - Explicit strings $a_0, \dots, a_{k-1}$ and $m_1, \dots, m_{k-2}$, row-to-row transitions ($a_0 \to a_1$, $a_s \to a_{s+1}$ with skipped $a_s\,\sigma_{k-1}^{-1} = m_s$, $a_{k-1} \to m_{k-2}$), tail transitions $m_{k-2} \to \cdots \to m_1 \to a_0$, and relabeling bijections $\beta_s$ commuting with $\sigma_r$ ($2 \le r \le k - 1$) verified completely — giving a self-contained proof of Hamiltonicity of $W_k$.
   - Exact $(\mathrm{in}_k, \mathrm{out}_k)$ table verified across all $6$ regimes, including $k = 3$ ($m = 0$).
   - Proof of ($\star_k$): Case 1 ($t' = 0$ or $t' = m + 1, s \in \{1, \dots, k-2\}$) gives $\mathrm{in}_k(y) = k > k - 1 \ge i$. Case 2 ($1 \le t' \le m$ or $t' = m + 1, s \in \{0, k-1\}$) rules out $i = k - 1$ cleanly (since $\mathrm{out}_k(x) = k$ forces $(t = m, s \in \{1,\dots,k-2\}) \implies t' = m + 1$ or $t = m + 1 \implies t' = 0$, both in Case 1), hence $2 \le i \le k - 2$ (so $k \ge 4, m \ge 4$) and $2 \le i \le \mathrm{out}_{k-1}(q^{(t)}) - 1$ in every table row, yielding $\mathrm{in}_k(y) = \mathrm{in}_{k-1}(q^{(t)}\,\sigma_i) > i$ by ($\star_{k-1}$).
   - Corollary (`Conjecture 1`) follows immediately for all $n \ge 3$ by taking $k = n - 1$ in Theorems A and B. Completely airtight.

---

## 4. Non-Blocking Note (`N1`)

- **N1 (`TARGET.md:54–56`):** Cosmetic duplicated markdown heading `## Automated Verification (verify.py)` on lines 54 and 56.

---

## 5. Verification Execution & Clean-Room Check

1. **Provided finite sanity verifier:**
   - Command: `.venv/bin/python -B -W error -u targets/stevens-williams-jgaa278-recycle-rewind/verify.py` (exit `0`)
   - Verbatim stdout:
     ```text
     AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add', 'Mult'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0
     SW12_VERIFY_OK lemma1_n=3..6 g3_cycles=3(yes=3,no=0) thmB_k=2..7 conj1_n=3..8 paper_ce_dup=15423 paper_ce_alt=FAIL canon_C_n=3..7 ALL_CHECKS_PASSED
     ```
2. **Independent clean-room check:**
   - Enumerated `50` distinct Hamilton cycles of $\mathcal{G}_4$ via DFS and compared Theorem A's condition ($\star$) directly against simulating $\mathrm{recycle}_5(S)$ on $\mathcal{R}_5(\{4, 5\})$: `CLEANROOM_G4_THMA_OK total=50 yes=2 no=48` (`50/50` exact matches, exit `0`).
