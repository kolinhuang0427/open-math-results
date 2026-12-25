# Adversarial Audit Report: `zetzsche-icalp2016.123-blind-counter-poly-nfa`

- **Auditor:** `audit-1` (strictly blind Pro audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary source *ICALP 2016* VoR PDF `LIPIcs.ICALP.2016.123` / `arXiv:1605.03149`)
- **Date (UTC):** 2026-12-25
- **Verdict:** **`PASS`**

## Executive Summary

The proof is **mathematically sound, complete, and independently verified**, with **zero blocking defects** and **zero gaps**. It settles Georg Zetzsche's 2016 *ICALP* open problem affirmatively: for every fixed $k \ge 0$, every $n$-state blind $k$-counter automaton $A$ admits a downward-closure NFA $B$ with $L(B) = L(A)\downarrow$ of polynomial size $|B| = n^{O(k^3)}$ (completely eliminating $n$ from the exponent of Zetzsche's $(3n)^{5nk + 7k^3}$ bound), constructible in time $\mathrm{poly}(n, |\Delta|)$ for fixed $k$ (and hence likewise for fixed-$(k, r)$ reversal-bounded counter automata via *ICALP 2016*, §2).

---

## 1. Primary-Source Verification (*ICALP 2016* VoR PDF & `arXiv:1605.03149`)

Verified directly against the *LIPIcs* VoR PDF (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol055-icalp2016/LIPIcs.ICALP.2016.123/LIPIcs.ICALP.2016.123.pdf`, pp. 123:1–123:14) and `arXiv:1605.03149`:

- **Verbatim open problem (§5, p. 123:10):** Matches `TARGET.md` verbatim: *"Fixed number of counters. Unfortunately, the size bound for the NFAs provided by Theorem 8 has the number of states in the exponent, meaning that if we fix the number $k$ of counters, we still have an exponential bound. In fact, we leave open whether one can construct polynomial-size NFAs for fixed $k$."*
- **Blind $k$-counter automaton definition (§2, p. 123:4):** $A = (Q, X, q_0, \Delta, Q_f)$ with $\Delta \subseteq Q \times (X \cup \{\varepsilon\}) \times \{-1, 0, 1\}^k \times Q$; counters live in $\mathbb{Z}^k$ with no non-negativity tests and acceptance iff the walk starts at $q_0$, ends in $Q_f$, and has total effect $0 \in \mathbb{Z}^k$. Matches `PROOF.md` §1 exactly (including degenerate cases $n = 0$, $Q_f = \emptyset$, $k = 0$, and empty accepting walk $m = 0, q_0 \in Q_f$).
- **RBCA Corollary (§2, p. 123:4):** Zetzsche explicitly states the logspace reduction from $(k, r)$-RBCA to $(kr, 1)$-RBCA (essentially blind $kr$-counter automata), matching `PROOF.md`'s Corollary.
- **Pottier's Theorem (Theorem 9, §5, p. 123:7):** States $\|A\|_{1, \infty} = \sup_i \sum_j |a_{ij}|$ and $\|x\|_1 \le (1 + \|A\|_{1, \infty})^r$ for every Hilbert-basis element $x \in H(\ker_{\mathbb{N}_0}(A))$ where $r = \mathrm{rank}(A)$, plus the corollary $\|y\|_1 \le (1 + \|(A \mid -b)\|_{1, \infty})^{r+1}$ for inhomogeneous $Ax = b$. Applied accurately in `PROOF.md` §4.
- **No quantifier drift:** Size bound $n^{O(k^3)}$ and construction time $\mathrm{poly}(n, |\Delta|)$ hold for every fixed $k \ge 0$, every $n \ge 0$, and every blind $k$-counter automaton $A$.

---

## 2. Step-by-Step Adversarial Proof Audit

### Lemma 1 (Cycle–Tree Decomposition & Walk Prefix Invariant, `PROOF.md:22–34`)
- **Part 1:** Splitting at the last visit $j_0$ to $s_0$ and intermediate visits yields pairwise disjoint prime $s_0$-cycles followed by a step to $s_1 \neq s_0$; repeating produces a simple path $\pi$ of length $\le n - 1$ and pairwise disjoint prime cycles. **Sound.**
- **Part 2:** Induction on $|S| \ge 1$ (base $|S| = 1 \implies$ self-loop of depth $1$). Inside a prime $p_0$-cycle, every intermediate state at indices $\{1, \dots, m - 1\}$ lies in $S \setminus \{p_0\}$, so every extracted child prime cycle visits $\le |S| - 1$ states and the kept edges form a simple $p_0$-cycle containing every attachment state properly and uniquely. Height $\le |S| \le n$ vertices per root-to-leaf path. **Sound.**
- **Walk prefix invariant:** Prime cycles occupy disjoint intervals and sibling subtrees occupy disjoint intervals inside their parent's interval, so at any prefix $\rho'$ of $\rho$ the active (started, unfinished) vertices form a subset of a single root-to-leaf path in a single tree — hence at most $n$ active vertices, each contributing a proper prefix of length $< n$ (self-loops are never active). **Sound.**

### Lemma 2 (Positive Relations and Lattice Generation, `PROOF.md:36–46`)
- Handled $r = 0$ ($W = \{0\}, D_0 = \emptyset$) and $r \ge 1$ separately.
- **Part 1:** For each basis element $b_i \in D \setminus \{0\}$, $-b_i \in \mathrm{cone}_{\mathbb{Q}_{\ge 0}}(D \setminus \{0\})$; Carathéodory in $r$-dimensional $W$ gives $S_i \subseteq D \setminus \{0\}$ with $|S_i| \le r$ and $\alpha_{i, u} > 0$; setting $D_0 = \{b_1, \dots, b_r\} \cup \bigcup_{i=1}^r S_i$ gives $|D_0| \le r(r + 1) \le k(k + 1)$, $\mathrm{span}_{\mathbb{Q}}(D_0) = W$, and a strictly positive integer relation $\sum_{v \in D_0} y_v v = 0$ after summing and clearing denominators. **Sound.**
- **Parts 2 & 3:** $-v \in \mathrm{cone}_{\mathbb{N}_0}(D_0)$ for every $v \in D_0$ yields $-c w \in \mathrm{cone}_{\mathbb{N}_0}(D_0)$ for every $w \in W \cap \mathbb{Z}^k$, whence $-u = (c - 1)u + (-cu) \in \mathrm{cone}_{\mathbb{N}_0}(D')$ for all $u \in D'$, giving $\mathrm{cone}_{\mathbb{N}_0}(D') = \mathrm{span}_{\mathbb{Z}}(D')$. **Sound.**

### Lemma 3 (Basis Completion, Adjugate Quotient, Hadamard Bounds, `PROOF.md:48–64`)
- Verified $r = 0$ ($M = I_k, \Delta = 1, H = I_k$), $0 < r < k$ (skew subspaces), and $r = k$ ($H$ has $0$ rows, $M_0 = \{0\}$).
- **Parts 1 & 2:** $H M = [0 \mid (\det M) I_{k-r}]$ gives $\ker_{\mathbb{Q}}(H) = W$ and $W \cap M_0 = \{0\}$. $\mathrm{adj}(M) x \equiv 0 \pmod{\Delta} \iff (\det M) x \in \Delta M \mathbb{Z}^k \iff x \in M \mathbb{Z}^k = \Lambda_{\mathrm{full}}^0$, so $|\mathrm{im}(\varphi)| = [\mathbb{Z}^k : M\mathbb{Z}^k] = |\det M| = \Delta$. **Sound.**
- **Part 3:** Every subgroup $\Lambda_{\mathrm{full}}$ with $\Lambda_{\mathrm{full}}^0 \le \Lambda_{\mathrm{full}} \le \mathbb{Z}^k$ is free abelian of rank $\le k$, so $G = \varphi(\Lambda_{\mathrm{full}})$ is generated by a $k$-tuple in $\mathrm{im}(\varphi)^k$, giving $|\mathcal{G}| \le \Delta^k$. **Sound.**
- **Part 4:** Checked exact transpose indexing of $\mathrm{adj}(M)$: $H_{t, j} = (\mathrm{adj}(M))_{r+t, j} = \pm \det(M^{\text{del row } j, \text{ col } r+t})$ deletes one standard basis column $e_{i_t}$, retaining $r$ columns of norm $\le \sqrt{k n^2}$ and $k - r - 1$ columns of norm $\le 1$. By Hadamard's inequality, $1 \le \Delta \le (k n^2)^k$ and $|H_{t, j}| \le (k n^2)^k$ (also valid at $k = 1, r = 0$ and vacuous at $r = k$). **Sound.**

### Sections 3 & 4 (Construction of $B$, Soundness, Completeness, `PROOF.md:66–156`)
- **Soundness ($L(B) \subseteq L(A)\downarrow$):** Verified for all valid $(D_0, p)$ (regardless of whether $W$ is maximal), empty walks ($q_0 \in Q_f$), and arbitrary type-3 subgroup expansions $G' = G + \langle \varphi(u) \rangle$ ($u \in \mathrm{Cyc}(q) \cap W$). At acceptance, $H e(\rho_0) = 0 \implies e(\rho_0) \in W$ and $\varphi(e(\rho_0)) \in G_f = \varphi(\mathrm{span}_{\mathbb{Z}}(U_f)) \implies e(\rho_0) \in \mathrm{span}_{\mathbb{Z}}(D') + M_0$; then $W \cap M_0 = \{0\}$ forces $e(\rho_0) \in \mathrm{span}_{\mathbb{Z}}(D')$, Lemma 2(3) gives $-e(\rho_0) \in \mathrm{cone}_{\mathbb{N}_0}(D')$, and splicing cycles $\gamma_{q_u, u}$ at recorded visits produces an accepting walk $\rho$ with $w \preceq \iota(\rho_0) \preceq \iota(\rho)$. **Sound.**
- **Completeness ($L(A)\downarrow \subseteq L(B)$):** Checked empty walk ($\varepsilon$ accepted by $B_{\emptyset, \emptyset}$), $D = \emptyset$, $D = \{0\}$, $O = \emptyset$, $r = k$, and general $0 \le r < k$.
  - **Transverse bound Claim:** Checked $\|(A_H \mid -b)\|_{1, \infty} \le (|O| + 1) n h_{\max} \le N_H$, Pottier's Theorem 9 Hilbert-basis decomposition of $(m, 1) \in \ker_{\mathbb{N}_0}(A_H \mid -b)$ extracting unique $(y, 1)$ with $y \le m$, $A_H y = b$, $\|y\|_1 \le (1 + N_H)^{k+1}$, and the maximality-of-$D$ contradiction forcing $m = y$ (verified including $D = \emptyset$ and $D = \{0\}$). Prefix triangle inequality yields $\|H e(\rho')\|_\infty \le (1 + n + (1 + N_H)^{k+1}) n h_{\max} = B_\perp$.
  - Simulating $\rho$ directly via type-1 and type-2 transitions accepts $w$ (no type-3 transitions even needed; note that keeping type-3 transitions is harmlessly sound and still $\mathrm{poly}(n)$-sized, though fixing $G = \{0\}$ would even simplify the construction and shave a $\Delta^k$ factor). **Completely sound.**

### Section 5 (Size & Polynomial-Time Constructibility, `PROOF.md:157–171`)
- Verified every exponent: valid pairs $\le (1 + n(2n+1)^k)^{k(k+1)} = O(n^{k^3 + 2k^2 + k})$ (by binomial theorem), $B_\perp = O(n^{3k^2 + 6k + 2})$, $|Q_{D_0, p}| = O(n^{3k^3 + 8k^2 + 4k + 1})$, total $|B| = n^{O(k^3)}$.
- Verified polynomial-time constructibility for fixed $k$: DP for $\mathrm{Cyc}(q)$ in $O(n^2 |\Delta| (2n+1)^k)$, rational LP feasibility for $V_0 y' = -V_0 \mathbf{1}, y' \ge 0$ (clearing denominators preserves positivity of $y = \mathbf{1} + y'$), exact $k \times k$ adjugate, BFS for $\mathcal{A}$ and $\mathcal{G}$, and $\varepsilon$-closure without adding states. **Sound.**

---

## 3. Verification Execution & Independent Zero-Shared-Code Audit

### Target `verify.py` Execution & AST Audit
Command:
```bash
.venv/bin/python -B -W error -u targets/zetzsche-icalp2016.123-blind-counter-poly-nfa/verify.py
```
Raw output (`EXIT=0`, duration 17s):
```text
LEMMA_1_OK: 3 walk/prime-cycle tree decompositions verified
LEMMA_2_OK: 4 positive-relation lattice==cone checks verified
LEMMA_3_OK: 8 adjugate/quotient/Hadamard/subgroup checks verified
CONCRETE_NFA_OK: 6 blind k=1,2 automata (completeness, bounds, exact empty/finite) verified
ALL_CHECKS_PASSED
```
Independent AST check of `verify.py`: `lines=735, floats=[], divs=[]` (zero floats, zero complex constants, zero `/` or `//`).

### Independent Zero-Shared-Code Check (`/tmp/audit_zetzsche/independent_check.py`)
Wrote an independent Python verifier testing:
1. **Lemma 1 walk-prefix invariant:** 80 random walks of lengths 40–80 on $n \in \{3, 4, 5, 6\}$ states, verifying exact edge partition, tree depth $\le |S| \le n$, active vertex count $\le n$, and active prefix length $< n$ across all 4,563 prefixes.
2. **Lemma 3 skew 2D and 3D subspaces** ($k \in \{2, 3\}$, $r \in \{0, 1, 2, 3\}$, including $W = \mathbb{Q}(1, 2)$ with $\Delta = 4$, $W = \mathbb{Q}(2, 3)$ with $\Delta = 2, 3$, and 3D $r = 1, 2, 3$): verified exact $\ker \varphi = M\mathbb{Z}^k$, $|\mathrm{im}(\varphi)| = \Delta$, Hadamard bounds, and Soundness Step 2 ($H x = 0 \land x \in M\mathbb{Z}^k \implies x \in \mathrm{span}_{\mathbb{Z}}(b_1, \dots, b_r)$) across $[-3, 3]^k$.
3. **Adversarial skew-subspace + Type-3 subgroup expansion automaton:** $k = 2, r = 1$ with $W = \mathbb{Q}(1, 2)$, $D_0 = \{(2, 4), (-2, -4)\}$, $\Delta = 4$, $H = [-4, 2]$, and bridge `'x'` of effect $(1, 2) \in (W \cap \mathbb{Z}^2) \setminus \Lambda_0$ (so $v_\perp = 0$ identically, forcing the quotient $g \in \mathcal{A}/G$ alone to reject `'x'` when no $(1, 2)$ cycle exists, and testing Type-3 expansion $G: \{0\} \to \{(0,0), (2,0)\}$ when a $(1, 2)$ cycle `'u'` is added so `'x'` becomes accepted).

Command:
```bash
.venv/bin/python -B -W error -u /tmp/audit_zetzsche/independent_check.py
```
Raw output (`EXIT=0`):
```text
[OK] Lemma 1 cycle-tree & walk-prefix invariant verified across 4563 prefixes (n=3..6)
[OK] Lemma 3 skew 2D/3D ker(phi), H, Hadamard, & Soundness Step 2 verified on 7 cases
[OK] Adversarial skew-subspace (W=Q(1,2), Delta=4) + Type-3 subgroup expansion Soundness/Completeness PASS!
INDEPENDENT_ZETZSCHE_AUDIT_ALL_PASS
```

---

## 4. Non-Blocking Observations

- Type-3 transitions (and the subgroup factor $\mathcal{G}$) are 100% sound and polynomial-size, though Completeness never uses them (fixing $G = \{0\}$ would yield an even simpler NFA with $O(\Delta^k)$ fewer states).
- In §5 item 4 (`PROOF.md:169`), the subgroup-enumeration complexity omits the harmless $\mathrm{poly}(\log \Delta)$ integer-arithmetic factor (still $\mathrm{poly}(n)$ for fixed $k$).

**Final Verdict: `PASS`** — ready for Gate 3 novelty verification (`@watch-4`).
