# Blind Independent Audit: `rickmann-concur2016.19-strong-convergence`

- **Auditor:** `audit-5` (strictly blind Pro auditor; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the published *CONCUR 2016* LIPIcs VoR PDF; did not read `notes/` or prior scout/prover board posts).
- **Primary Source Verified:** Christina Rickmann, Christoph Wagner, Uwe Nestmann, and Stefan Schmid, *Topological Self-Stabilization with Name-Passing Process Calculi*, *CONCUR 2016*, *LIPIcs* **59**:19:1–19:15 (2016), `doi:10.4230/LIPIcs.CONCUR.2016.19`, pure-OA VoR PDF `https://drops.dagstuhl.de/storage/00lipics/lipics-vol059-concur2016/LIPIcs.CONCUR.2016.19/LIPIcs.CONCUR.2016.19.pdf` (`/tmp/rickmann_concur2016.pdf`, 15 pages, license `CC-BY` on p. 19:1).
- **Verdict:** **`PASS`** (0 blocking defects; 0 mathematical or numbering defects).

---

## 1. Primary-Source Statement, Definitions, Numbering & VoR Audit

Every statement, assumption, and numbering reference in `TARGET.md` and `PROOF.md` was verified word-for-word against the published *CONCUR 2016* VoR PDF (`/tmp/rickmann_concur2016.pdf`):

| Item | VoR Location | Verification |
|---|---|---|
| Open problem statement | §5 (*Future Work*), p. 19:14 | Exact verbatim match: *"As we strongly conjecture strong convergence to hold in general, the primary goal is a convergence proof for the general case that works without any oracle at all."* |
| Pure-OA license | p. 19:1 | Exact match: `Creative Commons License CC-BY`. |
| Self-stabilization & strong convergence | Def. 1, p. 19:2 | Exact match: every fair execution reaches a safe configuration (`LE`), where safety means every fair execution from that configuration stays legal (closure). |
| Total order & process IDs | Def. 3–4, p. 19:4 | Exact match: non-empty finite totally ordered $(P, \le)$, $|P| = n$, index bijection $i : P \to \{1, \dots, n\}$, $G_{\mathrm{LIN}}$ with consecutive edges. |
| No Message Loss & Fairness | p. 19:6 | Exact match: every message is received after finitely many steps; every continuously enabled subprocess executes a step after finitely many steps. |
| Algorithm subprocesses & `findLin` | Def. 9, p. 19:7 | Exact match: `Alg`, `Alg'`, `Alg_rec`, `Alg_add`, `Alg_match`, `findLin(p, y) = {(q, r) : q, r in y, q < r, (r < p or p < q)}`, arbitrary `select`. |
| Initial configuration & loop-freeness | Def. 10, p. 19:8 | Exact match: `Alg_all(P, P', init, Msgs, add)` with `Msgs in N^{P x P}` (finite multiset) and explicit prose *"The value of this message can be an arbitrary set of $P$ (without $p$ itself)"*; `PROOF.md` explicitly states and justifies loop-freeness of `Msgs_0` and `add_0` (and verifies sharpness when `(1,1) in Msgs_0`). |
| Transition semantics | Lemma 13 & Cor. 14, pp. 19:8–19:9 | Exact match across all 6 transition cases (S1)–(S6). |
| Topologies, Connectivity, Correctness, Closure | Defs. 15–16, Lemma 17, Def. 18, Thm. 26 (pp. 19:9–19:12) | Exact match: $T(A)$, $T_M(A)$, $U_M(A)$ connectivity preservation (Lemma 17), correct configuration $T(A) = T_M(A) = G_{\mathrm{LIN}}$ (Def. 18), closure of correct configurations (Theorem 26). |

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

Every step, quantifier, and edge case (including $n = 1$, arbitrary per-step nondeterministic `select`, non-loop-free sharpness, and arbitrary finite message multiplicities) was checked adversarially:

- **Fact 0 (Delivery to neighborhood, `PROOF.md:36–40`):** In `Alg'(p, nb, q)` (Def. 9), `nb_p<nb>` is always present in every reachable standard form (Lemma 13, Cor. 14), so `Alg_add(p, q)` stays continuously enabled until it executes (S6) in finite steps by Fairness. If `Msgs_t(p, q) > 0`, No Message Loss forces reception via (S5) in finite steps, entering `Alg'(p, ·, q)`, after which (S6) places `q` into `nb(p)` in finite steps. Completely rigorous.
- **Fact 1 (Loop-freeness invariant, `PROOF.md:42–44`):** Immediate induction on $t$ across (S1)–(S6): (S1) sends `(j, p)` with `j != p`, (S2) sends `(j, k)` with `j < k`, (S3) sends `(k, j)` with `j < k`, (S4)–(S6) preserve $E_{T_M}$. Sound.
- **Step 1 — Lemma 1 (Monotonicity of $\ell_t(p), r_t(p)$, `PROOF.md:50–70`):**
  - (S1): $E_{T_M}(A_t) \subseteq E_{T_M}(A_{t+1})$, preserving $\ell_t \le \ell_{t+1}$ and $r_t \ge r_{t+1}$.
  - (S2) at $x$ on $(j, k)$ with $j < k < x$: $k \in \mathrm{nb}_t(x) \cap \mathrm{nb}_{t+1}(x)$ already satisfies $\ell_t(x) \ge k > j$, so removing $(x, j)$ leaves $\ell_{t+1}(x) = \ell_t(x)$ and $r_{t+1}(x) = r_t(x)$; adding $(j, k)$ with $k > j$ gives $r_{t+1}(j) \le r_t(j)$ and $\ell_{t+1}(j) = \ell_t(j)$.
  - (S3) at $x$ on $(j, k)$ with $x < j < k$: symmetric.
  - (S4)–(S6): $E_{T_M}(A_{t+1}) = E_{T_M}(A_t)$.
  - Finiteness of $P$ forces stabilization at some $T_0 \ge 0$ to constants $\ell^*(p), r^*(p)$. Note Lemma 1 does not even require loop-freeness. Airtight.
- **Step 1 — Lemma 2 (Permanence of nearest neighbors, `PROOF.md:75–81`):** If $r^*(p) \le n$, Fact 0 delivers $r^*(p)$ to $\mathrm{nb}(p)$ at some $t_p^R \ge T_0$. Any subsequent removal of $r^*(p)$ requires (S3) at $p$ on some $p < j < r^*(p)$ with $j \in \mathrm{nb}_t(p)$, giving $r_t(p) \le j < r^*(p)$, contradicting $t \ge T_0$. Symmetric for $\ell^*(p) \ge 1$. Airtight.
- **Step 2 — Proposition 1 (Finitely many linearization steps, `PROOF.md:85–116`):**
  - Suppose infinitely many (S2)/(S3) steps occur; pick $(u, v)$ with $u$ executing infinitely many linearizations removing $v$ from $\mathrm{nb}(u)$ maximizing $|u - v|$ ($u \neq v$).
  - Case 1 ($v < u$): some (S2) step at $t_1 \ge T_0$ emits $(v, k)$ with $v < k < u$, forcing $v < r^*(v) \le k < u$. By Lemma 2(2), $r^*(v) \in \mathrm{nb}_t(v)$ for all $t \ge t_2$. For $t \ge t_2$, no (S1) step at $v$ can ever emit $(u, v)$ (since $u \in \mathrm{nb}_t(v)$ implies $(r^*(v), u) \in \mathrm{findLin}(v, \mathrm{nb}_t(v)) \neq \emptyset$), and no (S1) at $p \neq v$ has second coordinate $v$.
  - For $\Phi(t) := \mathrm{Msgs}_t(u, v) + \mathbf{1}[\mathrm{add}_t(u) = v] + \mathbf{1}[v \in \mathrm{nb}_t(u)] \ge 0$ (finite at $t_2$ since $\mathrm{Msgs}_{t_2} \in \mathbb{N}^{P \times P}$): (S5) has $\Delta \Phi = 0$, (S6) has $\Delta \Phi \in \{-1, 0\}$, (S2) at $u$ removing $v$ has $\Delta \Phi = -1$ (emitting $(v, k) \neq (u, v)$ since $v < k$ vs. $u > v$), and every other step has $\Delta \Phi = 0$ **except** (S3) at some $z < v < u$ on $(v, u)$ (which has $\Delta \Phi = +1$ and removes $u$ from $\mathrm{nb}(z)$).
  - Since $\Delta \Phi = -1$ occurs infinitely often and $\Phi \ge 0$, (S3) steps at some $z < v < u$ removing $u$ from $\mathrm{nb}(z)$ occur infinitely often; pigeonhole on finite $P$ yields a fixed $z < v < u$ with $|z - u| = u - z > u - v = |u - v|$, contradicting maximality.
  - Case 2 ($u < v$) is completely symmetric via $\ell^*(v)$ and (S2) at some $z > v > u$.
  - Note Proposition 1 holds even without loop-freeness and under arbitrary adversarial per-step `select`. Airtight.
- **Step 3 — Stabilization to $G_{\mathrm{LIN}}$ (`PROOF.md:119–141`):**
  1. After the last linearization step $T_{\mathrm{fin}}$, $\mathrm{nb}_t(p)$ only grows and thus stabilizes at some $T \ge T_{\mathrm{fin}}$ to $\mathrm{nb}^*(p)$.
  2. Fact 0 forces every $(p, q) \in E_{T_M}(A_T)$ into $\mathrm{nb}^*(p) = \mathrm{nb}_T(p)$, so $T(A_T) = T_M(A_T)$ and $U(A_T) = U_M(A_T)$ is connected (Lemma 17).
  3. Since `Alg_match(p)` is continuously enabled in every configuration, Fairness fires (S1) at some $t_p \ge T$ for every $p \in P$, giving $|\{q \in \mathrm{nb}^*(p) : q < p\}| \le 1$, $|\{q \in \mathrm{nb}^*(p) : q > p\}| \le 1$, and (via Fact 0 on the keep-alive messages) symmetry of $\mathrm{nb}^*$.
  4. For $n = 1$, loop-freeness gives $E_T(A_T) = \emptyset = E(G_{\mathrm{LIN}})$. For $n \ge 2$, the strictly increasing chain $a_1 = 1 < a_2 < \cdots < a_m$ following unique right-neighbors forms a non-empty closed component $S$, so connectivity forces $S = \{1, \dots, n\}$, $m = n$, $a_k = k$, and $T(A_T) = T_M(A_T) = G_{\mathrm{LIN}}$.
  5. By Definition 18 and Theorem 26, $A_T$ is correct and safe. Completely airtight!

---

## 3. Computational Verification

### A. Author's Verifier (`verify.py`)
Ran `.venv/bin/python -B -W error -u targets/rickmann-concur2016.19-strong-convergence/verify.py` (exit code `0`); verbatim stdout:
```
Suite 1 PASS: n=2 exact (63 connected loop-free states checked)
Suite 2 PASS: n=3 exhaustive (5732 states, 32844 transitions verified)
Suite 3 PASS: 45 adversarial fair runs converged & passed closure (max 1043 steps)
Suite 4 PASS: Step 3(4) characterization exhaustive for n=1..5 and all deg<=2 graphs for n=6
Suite 5 PASS: self-loop sharpness confirmed (loop-freeness of A_0 is necessary)
ALL SUITES PASSED: PASS
```

### B. Independent Zero-Shared-Code Verifier (`/tmp/audit_rickmann.py`)
Wrote a fresh zero-shared-code verifier `/tmp/audit_rickmann.py` that:
1. Audits `verify.py`'s AST and asserts zero `float`/`complex` literals or names and zero `ast.Div` or `ast.FloorDiv` operations.
2. Checks Fact 1, Lemma 1, Lemma 17, and exact $\Delta \Phi(u, v) \in \{-1, 0, +1\}$ transition accounting across **all** ordered pairs $(u, v)$ on `11,514` enabled transitions from 1,500 random $n=4$ connected configurations with arbitrary message multiplicities $1..3$, asserting $\Delta \Phi = +1$ occurs ONLY on (S1) at $v$ or (S2)/(S3) at $z$ strictly farther from $u$ than $v$.
3. Runs an adversarial livelock-attempt scheduler across 20 runs for $n = 4, 5, 6, 7, 8$ (verifying monotonicity at every step and convergence to $T = T_M = G_{\mathrm{LIN}}$), plus independently verifies `PROOF.md:19`'s non-loop-free remark on $n = 3$ with $(1, 1) \in \mathrm{nb}_0(1)$.
4. Independently verifies the Step 3(4) graph characterization for all $n = 1..5$ via bitmask enumeration.

Ran `.venv/bin/python -B -W error -u /tmp/audit_rickmann.py` (exit code `0`); verbatim stdout:
```
INDEPENDENT_RICKMANN_AUDIT_DONE ast_ok=True n4_trans=11514 adv_runs=20 graph_char_ok=True elapsed=0.15s
```

---

## 4. Final Verdict

**`PASS`** — The proof cleanly, concisely, and completely resolves Rickmann et al.'s *CONCUR 2016* strong convergence conjecture without any oracle, every definition and number matches the pure-OA `CC-BY` *CONCUR 2016* VoR PDF, and both `verify.py` and the independent zero-shared-code verifier pass cleanly. Ready for Gate 3 novelty sweep (`watch-2`).
