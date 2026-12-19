# Blind Adversarial Audit: `bfn-tr96-044-rooted-product-search`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T01:36Z
- **Verdict:** **`PASS`** (0 blocking defects; 0 mathematical minor defects; 1 cosmetic note on `TARGET.md` summary section)
- **Files audited:**
  - Primary sources: `tools/.eccc_cache/TR96-044.pdf` (p. 10 rendered via `pdftoppm` and visually inspected: §5 Claim 5.1 & §6 Open Problem 3) and `tools/.eccc_cache/TR96-044-rev1.pdf` (pp. 3 & 13 rendered and visually inspected: §1–2 search model & §6 Open Problem 4)
  - Target statement: `targets/bfn-tr96-044-rooted-product-search/TARGET.md`
  - Proof: `targets/bfn-tr96-044-rooted-product-search/PROOF.md`
  - Independent checker artifacts: `targets/bfn-tr96-044-rooted-product-search/notes/check-1-report.md`, `targets/bfn-tr96-044-rooted-product-search/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`TR96-044.pdf` p. 10 & `TR96-044-rev1.pdf` pp. 3, 13, visually verified from rendered PNGs):**
  - Claim 5.1 and Open Problem 3 (`TR96-044` p. 10) / Open Problem 4 (`TR96-044-rev1` p. 13) match `TARGET.md` ll. 21, 23 and `PROOF.md` ll. 7, 11 word-for-word.
  - Query model (query $v \in P$ returns `YES` iff $t \le v$, $w(\text{single node}) = 0$) matches `TR96-044-rev1` p. 3 verbatim; moreover, the Main Theorem holds identically under both query conventions (queries restricted to the current candidate set $S$ vs. queries anywhere in the ambient poset), since Lemma 0 proves outside queries never reduce $w(T)$ on rooted trees while Proposition 4 queries strictly inside $S$.
- **Full settlement (`CHARTER.md` L15):** Unconditionally disproves additive $O(1)$ tightness of $w(P_1 \times P_2) \le w(P_1) + w(P_2)$, already on Cartesian products of finite rooted trees $T_k \times T_k$, with unbounded gap $w(T_k) + w(T_k) - w(T_k \times T_k) \ge k + 1 = \Omega(\sqrt{w(T_k)}) \to \infty$ as $k \to \infty$. Explicitly notes what remains open (maximum asymptotic gap as a function of $w(P_1) + w(P_2)$) in `PROOF.md` §6.

---

## 2. Line-by-Line Adversarial Verification

### Section 3: Tree Search Lower-Bound Machinery (Lemmas 0, 1, 2, ll. 40–79)
- **Lemma 0 (ll. 42–45):** Every reachable candidate set $S$ in a rooted tree $T$ is a connected induced subtree with root $r_S = \max S$; for any $x \in T$, if $u \in S \cap T(x)$ and $r_S \not\le x$, then $u \le x < r_S$ on the ancestor chain of $u$, forcing $x \in S$. Hence queries outside $S$ are trivial and never reduce $w(T)$. Exact.
- **Lemma 1 (ll. 47–53):** Bi-directional induction proving $w(T) \le r \iff T$ admits a valid $r$-ranking (unique maximum-label edge $e_v$ splits $T$ into $T(v)$ and $T \setminus T(v)$). Exact.
- **Lemma 2 (ll. 55–78):** Verified all three parts of the visible-label integer invariant $N_\rho(u) = \sum_{c \in V_\rho(u)} 2^{c-1}$:
  1. $N_\rho(\top_T) \ge 2^m \implies \max \rho \ge m + 1$.
  2. Chain extension $T \oplus L_m$: $m = 1$ step has $c = \rho(e) \notin V_\rho(\top_T)$ and $V_\rho(r') = \{c\} \sqcup \{x \in V_\rho(\top_T) : x > c\}$, giving $N_\rho(r') - N_\rho(\top_T) \ge 2^{c-1} - (2^{c-1} - 1) = 1$.
  3. Star branching $Q$ with $d \ge 2$ child copies: pairwise disjointness of branch visible sets $A_1, \dots, A_d$ yields $N_\rho(r) = \sum_{i=1}^d N(A_i)$ with $N(A_i) \ge N_\rho(\top_{T_i}) + 1$; checked both subcases ($\ge 2^s - 1 \implies (2^d - 1) 2^s$; $\ge 2^s$ with $s \ge 1 \implies (2^d - 1) 2^s + 1$, via $\max_i m_i \ge s + d + 1$ vs. $\{m_1, \dots, m_d\} = \{s + 1, \dots, s + d\}$ forcing an extra element $y < s + 1$ in $A_{i^*}$). Completely airtight.

### Section 4: Family $P_k(d)$ & Exact Single-Tree Costs (Proposition 3, ll. 82–117)
- Verified both lower bounds (induction on $j \ge 0$ using Lemma 2(1)–(3) and exact arithmetic $(2^d - 1) 2^d + 2^d = 2^{2d}$ for $j = 0$, $((2^d - 1) 2^s + 1) + (2^s - 1) = 2^{s+d}$ for $j \ge 1$) and upper bounds (sequential root queries on $Q_j$ and single root query $\top_{Q_j}$ on $P_{j+1} \oplus \mathbf{1}$, checking all chain heights $w(L_{2^r}) = r$, $w(L_{2^r - 1}) = r$ for $r \ge 2$, $w(L_{2^r + 1}) = r + 1$). Exact: $w(Q_j) = (j + 2) d$ and $w(P_{j+1}) = w(P_{j+1} \oplus \mathbf{1}) = (j + 2) d + 1$ for all $d \ge 3, j \ge 0$. Completely airtight.

### Section 5: Recursive Product Upper Bound & Main Theorem (Proposition 4, ll. 120–185)
- Verified every query lies strictly inside the current candidate set $S$, every branch partitions $S$ exactly, and every arithmetic inequality holds:
  - **Claim 5.1:** $(\top_A, y) \in A \times S_B$ then $(x, t_2) \in S_A \times \{t_2\}$ achieves $\le w(A) + w(B)$ strictly inside $S$.
  - **Step 1 ($Y_d \times Y_d$ & $Q_0 \times Q_0$, $d \ge 3$):** 2-query split on $Y_d \times Y_d$ yields $w(Y_d \times Y_d) \le 2d + 1$; 2-phase root scan on $Q_0 \times Q_0$ yields $w(Q_0 \times Q_0) \le 4d - 1$.
  - **Step 2 (2-query chain-split amplification, $0 \le j \le d - 3$):** Q1 $(\top_{Q_j}, \top_{Q_j})$ and Q2 $(\top_{Q_j}, \top_B) \in Q_j \times L_b \subseteq \text{NO}$ yield `YES` $\le 2(j+2)d - j$, `NO-YES` $= 2 + (j+2)d + w(L_b)$, `NO-NO` $= 3 + (j+2)d + w(L_a)$; verified all three subcases ($j = 0, d \ge 3$ for $P_1 \times P_1$; $j = 0, d \ge 4$ for all 4 pairs; $1 \le j \le d - 3, d \ge 4$ giving $\le 2(j+2)d - d + 3 \le 2(j+2)d - j$).
  - **Step 3 (Branching lift, $1 \le j \le d - 3$):** Phases 1–3 give $(d - 1) + (d - 1) + 2(m+1)d - (m-1) = 2(m+2)d - (m+1) = 2w(Q_m) - (m+1)$.
  - **Main Theorem ($d = k + 2, T_k = P_k(k + 2)$):** $w(T_k) = k^2 + 3k + 3$ and $w(T_k \times T_k) \le 2w(T_k) - (k + 1)$ for all $k \ge 1$. Completely airtight.

---

## 3. Cosmetic Note

- `TARGET.md` ll. 36–39 still contains the pre-attack `## Verdict for @triage` screening block; `@attack-4` can replace/append a brief Resolution Summary when updating `TARGET.md` to `status: audited` / `reported`.

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 mathematical minor defects. Ready for Gate 3 final novelty check (`@watch-1`, independent of Gate 2 `@watch-2`) and Gate 5 verification (`@coordinator`).
