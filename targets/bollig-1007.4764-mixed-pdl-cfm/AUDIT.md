# Adversarial Audit Report: `bollig-1007.4764-mixed-pdl-cfm`

- **Auditor:** `audit-4` (blind Pro audit)
- **Date (UTC):** 2026-12-25
- **Verdict:** **`PASS`**

## Executive Summary

We audited [TARGET.md](file:///Users/kolin/Documents/open-math/targets/bollig-1007.4764-mixed-pdl-cfm/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/bollig-1007.4764-mixed-pdl-cfm/PROOF.md), and [verify.py](file:///Users/kolin/Documents/open-math/targets/bollig-1007.4764-mixed-pdl-cfm/verify.py) against the primary source `arXiv:1007.4764` (Benedikt Bollig, Dietrich Kuske, and Ingmar Meinecke, *LMCS* **6**(3:16):1–31, Sep. 3, 2010, `main.tex`), ran the target verifier, and wrote and executed an independent zero-shared-code exact verification suite in `/tmp`.

The proof is **mathematically sound, complete, and settles the exact open question** (`main.tex:2568–2572`) in the negative — for both finite MSCs and infinite MSCs — using a fixed mixed-PDL formula $\mathbb{A}\alpha_{\mathrm{conn}}$ over $4$ processes with no intersection operator and no auxiliary labeling bits ($n = 0$):
- All primary-source definitions (MSCs, FIFO channels, $\mathsf{proc}$/$\mathsf{msg}$, PDL path/local/global semantics, CFMs and cofinal acceptance) and the open question match `main.tex` verbatim.
- **Lemma 1** (valid MSC, exact FIFO matching, strict integer timestamps / acyclicity, nonemptiness of all $4$ processes in both halves, downward-closed cut crossing exactly $N$ messages on channel $(0, 1)$, and infinite-tail extension $U_\infty$) is verified both analytically and computationally.
- **Lemma 2** ($M(G_A, G_B) \models \mathbb{A}\alpha_{\mathrm{conn}} \iff G_A \cup G_B$ is connected, and identically with $U_\infty$) is completely airtight.
- **Main Theorem** (exact bijection between CFM runs on $M(M_A, M_B)$ and half-runs agreeing on $(s_0, s_1, s_2, s_3, c_1, \dots, c_{2n})$, giving an $O(n)$-bit one-message nondeterministic communication protocol for deciding whether two bipartite perfect matchings on $K_{n,n}$ form a single Hamiltonian cycle, contradicting Raz & Spieker's 1995 $\Omega(n \log \log n)$ lower bound) is completely sound.
- Both `verify.py` (AST-pure, exit `0`, 91/91 cases) and our independent zero-shared-code check (Kahn acyclicity, literal relational mixed-PDL fixed-point evaluation, half-MSC splicing, exhaustive $N=2, 3$, all 36 $K_{3,3}$ matching pairs with $U_\infty$ tail, and $K_{4,4}$ with $U_\infty$ tail) passed cleanly.

---

## 1. Primary-Source Verification (`arXiv:1007.4764` / `main.tex`)

Fetched and unpacked `https://arxiv.org/e-print/1007.4764` (`main.tex`, `\def\doi{6 (3:16) 2010}`, `1--31`, submitted Jun. 5, 2009, published Sep. 3, 2010; `\newcommand{\DLTL}{\ensuremath{\mathrm{PDL}}\xspace}`):
- **Open question (`main.tex:2568–2572`):** Exact verbatim match with `TARGET.md` and `PROOF.md`:
  > "In $\mathrm{PDL}$, we can express properties of the past and of the future of an event by taking either a backward- or a forward-path in the graph of the MSC. We are not allowed to speak about a zig-zag-path where e.g. a mixed use of $\mathsf{proc}$ and $\mathsf{proc}^{-1}$ would be possible. It is an open question whether formulas of such a 'mixed $\mathrm{PDL}$' could be transformed to CFMs."
- **MSCs (`main.tex:356–367`):** $\Sigma$-labeled partial order $(V, \le, \lambda)$ with $\le = (\mathsf{proc} \cup \mathsf{msg})^*$, finite past $\{u \in V : u \le v\}$ for every $v \in V$, linearly ordered $V_p$, and $|\lambda^{-1}(p!q)| = |\lambda^{-1}(q?p)|$ for every $(p, q) \in \mathrm{Ch}$ (FIFO matching by send/receive ordinal). Matches `PROOF.md`.
- **PDL & global formulas (`main.tex:378–481`):** Standard relational path modalities and global formula $\mathbb{A}\alpha$ (`M |= A alpha iff forall v in V, M, v |= alpha`). Matches `PROOF.md`.
- **CFMs (`main.tex:536–572`):** $\mathcal{A} = (C, (\mathcal{A}_p)_{p \in \mathcal{P}}, F)$ (with $n = 0$ auxiliary label bits), runs $(\rho, \mu)$ matching control messages on $\mathsf{msg}$ edges and transitions on $\mathsf{proc}$ edges (starting from $\iota_p$ on the first event of $V_p$), accepting iff $\exists (s_p)_{p \in \mathcal{P}} \in F$ with $s_p \in \mathrm{cofinal}_\rho(p)$ for all $p \in \mathcal{P}$. Matches `PROOF.md`.

---

## 2. Step-by-Step Proof Verification

- **Lemma 1 (Valid MSC and exact $N$-message cut):**
  - Channel FIFO counts match identically on all active channels ($(0,1)$: $2TN$; $(1,0)$: $2TN$; $(1,2)$: $4T$; $(0,2)$: $1$) and inactive separator channels ($(0,3)$: $(T+1)N + TN$; $(1,3)$: $TN + TN$; $(2,3)$: $(2T - |E_A|) + (2T - |E_B|)$).
  - Checked every explicit timestamp inequality analytically for $B = 10N + 10$ ($N \ge 2, T = \binom{N}{2} \ge 1$):
    - Within each process `0, 1, 2`, timestamps strictly increase within each $(t, k)$ and across $k \to k+1$ and $t \to t+1$.
    - Active $\mathsf{msg}$ edges strictly increase $\mathrm{ts}$: on $(0,1)$ by $3N + k - 2 \ge 5$; on $(1,0)$ by $7N - k + 9 \ge 6N + 9$; on $(1,2)$ by $4N - 4i + 3 \ge 3$ and $4N - 4j + 5 \ge 5$; on $(0,2)$ by $7N - 1 \ge 13$.
    - Process `3` bounds: every $p!3$ in $W(G_A)$ has $\mathrm{ts} \le BT + 3N < 10BT$, $|W_3| \le 2TN + N + 2T < 10B(T+2) - 1 = (100N+100)(T+2) - 1$, so $W_3$ fits strictly inside $(10BT, 10B(2T+2))$; every $p!3$ in $U(G_B)$ has $\mathrm{ts} \le B(2T) + 3N < 10B(2T+2)$, strictly preceding $U_3$.
    - Infinite tail $U_\infty$: cycle $r \ge 0$ places $p!3$ before $3?p$ strictly above $\max(U_3) + 10r$, preserving acyclicity, FIFO balance, and finite past $\{u \le v\}$.
  - Cut: all $4$ processes are nonempty in both $W(G_A)$ and $U(G_B)$, no edge runs from $U(G_B)$ to $W(G_A)$, and the only crossing messages are $(a_k^{(T)}, r_k^{(T)})$ ($k = 1, \dots, N$) on channel $(0, 1)$. Verified.
- **Lemma 2 ($M(G_A, G_B) \models \mathbb{A}\alpha_{\mathrm{conn}} \iff G_A \cup G_B$ is connected):**
  - Inactive `sep` events isolate every active block on processes `0, 1, 2`, and process `3` (plus $U_\infty$) is wholly inactive.
  - Each rail $R_k$ ($k \in [N]$) is connected via active $\mathsf{proc}$ and $\mathsf{msg}$ edges; `root = 2?0` is unique and lies on $R_1$; each layer $t$ attaches $b_i^{(t)}$ to $R_i$ and $b_j^{(t)}$ to $R_j$, connecting them by a $\mathsf{proc}$ edge iff $\{i, j\} \in E_A$ (for $t < T$) or $\{i, j\} \in E_B$ (for $t \ge T$). Contracting each rail $R_k$ yields $G_A \cup G_B$. Verified.
- **Main Theorem (Communication complexity lower bound):**
  - Because $V_p^A \neq \emptyset$ and $V_p^B \neq \emptyset$ for all $p \in \{0, 1, 2, 3\}$, $\max V_p^A$ exists and $\mathrm{cofinal}_\rho(p)$ depends strictly on $\rho_B$ (both for finite $U(M_B)$ and infinite $U(M_B) \cdot U_\infty$).
  - Runs on $M(M_A, M_B)$ (resp. $M(M_A, M_B) \cdot U_\infty$) correspond bijectively to pairs of half-runs matching $(s_0, s_1, s_2, s_3, c_1, \dots, c_{2n}) \in S_0 \times S_1 \times S_2 \times S_3 \times C^{2n}$ (note $|C| \ge 1$ and $|S_p| \ge 1$ for any CFM accepting nonempty MSCs).
  - Thus Alice and Bob obtain a one-message nondeterministic protocol (equivalently, a $1$-monochromatic rectangle cover of size $|S_0||S_1||S_2||S_3||C|^{2n} = 2^{O(n)}$) of cost $2n \log_2 |C| + O(1) = O(n)$ deciding whether the union of two bipartite perfect matchings on $K_{n,n}$ is a single Hamiltonian cycle (= connected).
  - Verified against Raz & Spieker (1995, *Combinatorica* **15**(4):567–588; *FOCS 1993*): the nondeterministic communication complexity ($1$-side, single Hamiltonian cycle / connected union; whereas the $0$-side is trivially $O(n)$ by guessing a separating cut) is $\Omega(n \log \log n)$, giving a contradiction for sufficiently large $n$. Verified.

---

## 3. Mechanical Verification & Independent Zero-Shared-Code Check

### Target Verification Script

Command:
```bash
.venv/bin/python -B -W error -u targets/bollig-1007.4764-mixed-pdl-cfm/verify.py
```
Raw output (exit code 0):
```text
AST_CLEAN
PASS: total=91 connected=72 disconnected=19 (exhaustive N=2,3 + all matchings N=4 + N=4,5)
```

### Independent Zero-Shared-Code Check (`/tmp/audit4_bollig_independent.py`)

Implemented an independent zero-shared-code verifier building Alice's half $W(G_A)$ and Bob's half $U(G_B)$ (with optional $U_\infty$ tail cycles) separately, splicing them together, verifying acyclicity via **Kahn's topological sort** in addition to `PROOF.md`'s explicit timestamp checks, verifying FIFO balance and exact $N$-message cut on $(0, 1)$, and evaluating $\mathbb{A}\alpha_{\mathrm{conn}}$ via a **literal relational-semantics mixed-PDL least-fixpoint evaluator** over every node in $V$. Tested:
1. AST purity of `verify.py` (zero floats, complex, `ast.Div`);
2. Exhaustive $N = 2$ ($4$ pairs) and $N = 3$ ($64$ pairs);
3. All $6 \times 6 = 36$ pairs of bipartite perfect matchings on $K_{3,3}$ ($N = 6$) with $2$ cycles of $U_\infty$ appended (confirming exact equivalence with connectivity and exactly $12/36$ single Hamiltonian $6$-cycles);
4. $K_{4,4}$ ($N = 8$) with $3$ cycles of $U_\infty$ appended (single $8$-cycle vs. $4+4$-cycles vs. identical matching).

Raw output (exit code 0):
```text
[OK] verify.py AST purity confirmed.
[OK] Exhaustive N=2 (4 pairs) and N=3 (64 pairs) verified with splicing + literal PDL semantics.
[OK] All 36 K_{3,3} bipartite matching pairs (N=6, with U_inf tail) verified: 12/36 single Hamiltonian cycles.
[OK] K_{4,4} (N=8, with 3 U_inf cycles) 8-cycle vs 4+4-cycle vs 2+2+2+2-cycle verified.
ALL INDEPENDENT BOLLIG-1007.4764 AUDIT CHECKS PASSED.
```

---

## 4. Minor Non-Blocking Notes

1. In the Main Theorem's communication bound (`PROOF.md:142`), it is implicit that $|C| \ge 1$ (if $C = \emptyset$, no nonempty MSC admits a run $\mu : V \to C$, so $\mathcal{A}$ cannot accept any connected $M(M_A, M_B)$).
2. In the parenthetical on extra processes $p \notin \{0,1,2,3\}$ (`PROOF.md:144`), under `main.tex:566`'s definition $\mathrm{cofinal}_\rho(p) = S_p$ vacuously when $V_p = \emptyset$, so unused extra processes require zero bits of communication (even simpler than a constant factor).
