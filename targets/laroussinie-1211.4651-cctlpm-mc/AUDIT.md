# Blind Adversarial Audit (Pass 1): `laroussinie-1211.4651-cctlpm-mc`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, strictly blind — read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the compiled *LMCS* VoR PDF/landing page)
- **Target:** `targets/laroussinie-1211.4651-cctlpm-mc/`
- **Verdict:** **`PASS`**

---

## 1. Primary Source & Statement Verification (VoR PDF)

Fetched the compiled *LMCS* **9**(1:03):1–34 (2013) VoR PDF directly from `https://lmcs.episciences.org/1058/pdf` and checked the landing page `https://lmcs.episciences.org/1058`:
- **Bytes / Pages / SHA-256:** `434,908` bytes, `34` pages, SHA-256 `c6c586b1209a5fb39379eae2f9e66140ee69d36c8ab77f0d4751472d9f518e47` — exact match with `TARGET.md`.
- **Dates & License:** Submitted Feb. 10, 2012; published Feb. 15, 2013; VoR p. 34 footer carries Creative Commons Attribution-NoDerivs 2.0 (`CC BY-ND 2.0`) — exact match with `TARGET.md`.
- **Exact Open Problem (VoR §7, p. 32, visually verified):**
  > *"Further work on CCTL will include completing the study of succinctness of its fragments with respect to each other and to other logics, looking for an upper complexity bound for the model-checking of $\mathrm{CCTL}_\pm$, as well as investigating new kinds of constraints."*
  Figure 3(a) (p. 33) labels $\mathrm{CCTL}_\pm$ with `EXPTIME, \Delta_2^P-hard`, with no upper-bound proof in Section 4.
- **Exact Syntax & Semantics (VoR Defs. 2.1–2.3, Remarks 2.4–2.5, pp. 3–5, visually verified):**
  - Finite Kripke structures $\mathcal{S} = \langle Q, R, \ell \rangle$ with **total** transition relation $R \subseteq Q \times Q$ and infinite runs $\rho \in Q^\omega$.
  - Grammar $\varphi, \psi ::= P \mid \varphi \wedge \psi \mid \neg\varphi \mid \mathrm{E}\varphi\mathrm{U}_{[C]}\psi \mid \mathrm{A}\varphi\mathrm{U}_{[C]}\psi$ (with `EX`, `EF`, `AF`, `AG`, `EG` defined as standard abbreviations in Def. 2.2 / Remarks 2.4–2.5; no `R`, `W`, or `!=` in the grammar).
  - Single atomic linear constraint $C ::= (\sum_{i=1}^m \alpha_i \cdot \#\varphi_i) \sim k$ with binary-encoded $\alpha_i \in \mathbb{Z}$, $k \in \mathbb{N}$ (and `PROOF.md` handles all $k \in \mathbb{Z}$, strictly subsuming $k \in \mathbb{N}$), and $\sim \in \{<, \le, =, \ge, >\}$, evaluated on the **strict prefix** $\rho|_{i-1}$ (empty prefix $\varepsilon$ of sum $0$ when $i = 0$).
  - **Lower bound (VoR Theorem 4.9, p. 18, visually verified):** Model checking for $\mathrm{CCTL} \subseteq \mathrm{CCTL}_\pm$ is $\Delta_2^P$-hard.

**Minor non-blocking cosmetic notes (zero mathematical impact):**
1. The VoR uses subscript notation $\mathrm{CCTL}_\pm$, whereas `TARGET.md` and `PROOF.md` write superscript $\mathrm{CCTL}^\pm$.
2. `PROOF.md` line 8 refers to *"an unproved dashed $\mathrm{EXPTIME}$ box"* in Figure 3(a), p. 33; visually in the compiled VoR PDF, $\mathrm{CCTL}_\pm$ sits outside the solid gray $\mathrm{P}$-complete / $\Delta_2^P$-complete regions in the open space labeled `EXPTIME, \Delta_2^P-hard` (not inside a dashed rectangle). The mathematical substance (that no upper-bound proof is given in Section 4 and Section 7 explicitly asks for an upper bound) is accurate.

---

## 2. Adversarial Line-by-Line Audit of `PROOF.md`

### 2.1. Section 2 (Bottom-Up DAG DP, Relation Reductions, Base Case $i = 0$)
- Evaluating subformulas bottom-up on the subformula DAG of $\Phi$ makes at most $|Q| \cdot |\Phi|$ single-modality queries; state weights $w(q) = \sum_{r : q \in \llbracket \phi_r \rrbracket} \alpha_r$ have bit-length bounded by $|\Phi|$, and $\sum_{j=0}^{i-1} w(q_j)$ matches $\sum_{r=1}^m \alpha_r |\rho|_{i-1}|_{\phi_r}$ identically, including the empty sum $0$ at $i = 0$.
- Integer relation reductions ($< k \iff \le k-1$; $\ge k \iff (-w, -k)$ with $\le$; $> k \iff (-w, -(k+1))$ with $\le$) are exact; all subsequent lemmas correctly handle arbitrary $k \in \mathbb{Z}$ (including $k < 0$).
- Base case $i = 0$ checks $q_0 \in T \wedge 0 \sim k$ **before** $q_0 \in F$ (critical because $\forall 0 \le j < 0$ is vacuously true even if $q_0 \notin S$, and totality of $R$ guarantees $\mathrm{Runs}(q_0) \neq \emptyset$). Under $(\star)$, $q_0 \in S$ and $\neg(q_0 \in T \wedge 0 \sim k)$, and every finite walk in $H$ extends to a run in $\mathrm{Runs}(q_0)$ by totality of $R$. **Verified.**

### 2.2. Lemma 2 ($\mathrm{E}\,\varphi\,\mathrm{U}_{[\le k]}\,\psi \in \mathrm{P}$)
- $n$-step Bellman–Ford for $d_n(t)$ (walks of length $\in \{1, \dots, n\}$ in $H$) plus reachable negative cycles in $H$ reaching $T$.
- Checked edge cases: $t = q_0$ (forces $k < 0$ under $(\star)$, so any witness walk has weight $\le k < 0$ and must contain a negative simple cycle in $S$, caught by Case (2)); vertices in $F$ have out-degree $0$ in $H$ so cycles stay in $S$; $n = 1$; $0$-weight cycles. **Verified.**

### 2.3. Lemma 3 ($\mathrm{E}\,\varphi\,\mathrm{U}_{[= k]}\,\psi \in \mathrm{NP}$)
- Eulerian directed multigraph flow characterization is exact (balance + connectedness of $U(f)$ containing $q_0, t$ + $|f| \ge 1$).
- Checked every inequality in the two-pointer pigeonhole cycle-cancellation bound:
  - $|E'| \le n^2$ (since $E_H \subseteq Q \times Q$ has no parallel edges), $|f_{\mathrm{base}}| \le n^3 + n - 1$, $|\mathrm{eff}(f_{\mathrm{base}})| \le (n^3 + n - 1)W$.
  - $\Delta_t = A_{r_t} - B_{s_t} \in [1 - nW, nW]$ is preserved inductively (`2nW` distinct values).
  - If $\min(A_p, B_q) \ge (nW)^2 + nW$, termination yields $A_{r_T} + B_{s_T} \ge 2\min(A_p, B_q) - nW \ge 2(nW)^2 + nW$, forcing $T \ge 2nW + 1$ and $T + 1 \ge 2nW + 2$ values in a set of size $2nW$.
  - Pigeonhole gives $t_1 < t_2$ with $\Delta_{t_1} = \Delta_{t_2}$, hence $\sum_{r_{t_1}+1}^{r_{t_2}} a_i = \sum_{s_{t_1}+1}^{s_{t_2}} b_j > 0$ (strictly positive since $t_2 > t_1$ advances at least one pointer). Deleting those excess cycles preserves $f_{\mathrm{base}}$ (hence support $E'$, connectedness, and $|f'| \ge 1$) and $\mathrm{eff}(f') = k$, contradicting minimality of $|f|$.
  - Resulting bound $|f| \le n^3 + n + 2n(|k| + (n^3 + n^2 W + 2n)W)$ has polynomial bit-length. **Verified.**

### 2.4. Lemma 4 ($\mathrm{A}\,\varphi\,\mathrm{U}_{[\le k]}\,\psi \in \mathrm{P}$)
- Monotone safe-weight DP $M_r(v)$ correctly handles $q_0 \in T$ (since $0 \ge k + 1$ under $(\star)$), filtering $v \in T$ by $\ge k + 1$.
- Case 1 ($M_n(v) > M_{n-1}(v)$): any achieving walk has length $n$, hence repeats a vertex $z \in S$ (only the endpoint can lie in $F$), and the cycle $\gamma$ in $G_S$ must satisfy $\mathrm{wt}(\gamma) > 0$ by monotonicity, giving $\sigma_1 \cdot \gamma^\omega$.
- Case 2 ($M_n = M_{n-1}$): deterministic fixpoint $M^*(v) = M_{n-1}(v)$ bounds all finite safe walks; conditions (1) finite-to-$F$, (2) eventually $T$-free infinite walk in $G_{S \setminus T}$, and (3) zero-weight safe cycle through $T \cap S$ (with shortest-cycle length $\le n$, since for $L > n$ the first $n+1$ vertices repeat inside $v_0, \dots, v_{L-1}$, leaving a nonempty shorter cycle on deleting any non-positive internal cycle) are necessary and sufficient and poly-time checkable. **Verified.**

### 2.5. Lemma 5 & Lemma 6 ($\neg(\mathrm{A}\,\varphi\,\mathrm{U}_{[= k]}\,\psi)$ Reduction to $\mathbb{N}$-OCA Non-Termination)
- **Lemma 5:** Capped fixpoint saturation at cap $n + 1$ is exact; any simple path of length $L \le n - 1$ from $u \in S$ to $F$ forbids at most $L \le n - 1 < n + 1$ initial values $c \in R(u)$, so at least two values survive. Every stored integer is bounded by $|c_0| + n(n+1)W$. **Verified.**
- **Lemma 6:** With $M := |c_0| + 3 n_S W$, shifting by $+M$ ($\mathcal{A}_+$) and negating+shifting by $+M$ ($\mathcal{A}_-$) maps $T \times \{0\}$ to disequality guard $x \neq M$ on $T \cap S$ with valid nonnegative initial configurations $(q_0, c_0 + M)$ and $(q_0, M - c_0)$. When an infinite valid walk leaves $[-M, M]$ for the first time at $i^*$ (say $c_{i^*} > M$), taking $r = \max\{j < i^* : c_j \le |c_0| + n_S W\}$ forces $c_{i^*} - c_{r+1} > (2n_S - 1)W \ge (n_S - 1)W$, yielding a simple positive cycle $\gamma$ in $q_{r+1} \cdots q_{i^*}$ at some $u = q_t$ with $c_t > n_S W$; iterating $\gamma^\omega$ from $(u, c_t)$ keeps every intermediate counter $> W \ge 1 > 0$, avoiding $0$ and staying $\ge -M$ forever. **Verified.**

### 2.6. Critical Audit of Lemmas 7, 8, 9 & Theorem 6 ($\mathbb{N}$-OCA with Disequality Tests Non-Termination $\in \mathrm{NP}$)

We stress-tested every step of Section 5 against the known subtlety of succinct OCA with disequality tests (Chistikov et al., *CONCUR 2024*, where *reachability* is in $\mathrm{coNP}^{\mathrm{NP}}$):

- **Lemma 7:** $N_Q$-layer nonnegative-counter max-weight DP $F_q^{(d)}(v, i)$ with binary search over $d \in [0, N_Q \|\Delta\|]$ correctly computes $Q_+$ and minimal-drop short positive cycles $\gamma_q$ ($\mathrm{len}(\gamma_q) \le N_Q$, $e_q \ge 1$, $\mathrm{drop}(\gamma_q) \le N_Q \|\Delta\|$) in deterministic polynomial time (monotonicity of staying $\ge 0$ holds because guards are ignored during drop minimization). **Verified.**
- **Lemma 8:** Each connected component ($q$-chain) of $(q, z) \xrightarrow{\gamma_q} (q, z + e_q)$ on $\mathrm{Conf}_+^{\mathrm{val}}(q)$ has in/out-degree $\le 1$ and strictly increasing $z$. Since $\tau$ assigns at most one guard $g_j$ per state and $\mathrm{len}(\gamma_q) \le N_Q$, each step $j \in \{1, \dots, \ell\}$ blocks at most one value $z = g_j - p_j \le \|\tau\| + N_Q \|\Delta\| = Z_{\max}$, giving total bounded chains $K \le N_Q^2$ and height $\le Z_{\max}$. Modular checks in Lemma 8(3)(i)–(ii) handle $r = 0$, $r \ge 1$ (including $j = \ell$ checking the target endpoint), and unboundedness in polynomial time. **Verified.**
- **Lemma 9 (Pessimistic Runs & Flow-Decomposition Certificates (C1)–(C4)):**
  - *Part (1):* Any positive cycle in $\Delta_f$ reduces to a simple positive cycle $\gamma_+$ whose minimum-prefix rotation $\gamma'_+$ has $\mathrm{drop}(\gamma'_+) = 0$; since $\gamma'_+$ has an edge in $\Delta_f$, its start state $q'$ is entered at some index $i \ge 1$ of $\rho$, forcing $(q', v_i) \in \mathrm{Conf}_+^{\mathrm{val}}$ and contradicting pessimism.
  - *Part (2):* No positive cycle in $\Delta_f$ forces $v \le x + (N_Q - 1)\|\Delta\|$ and weakly decreasing counter values at successive visits to any state $q$.
  - *Part (3) Soundness & Completeness:* Checked all 5 forgery vectors against (C1)–(C4):
    - (C3) forces $\mathrm{in}_q(f_i) = \mathrm{out}_q(f_i) = 0$ for $i < m_q$ and $\mathrm{in}_q(f_{m_q}) = 1, \mathrm{out}_q(f_{m_q}) = 0$, so $q$ never appears strictly before checkpoint $m_q$ (and symmetrically never strictly after checkpoint $M_q$).
    - Weak monotonicity therefore traps every visit to $q$ in $[x_{M_q}, x_{m_q}]$, proving nonnegativity from $x_{M_q} \ge 0$ (C2).
    - For a guard jump $x_a > g_q > x_b$ in (C4), because $|f_b| \ge 1$ ends at $q_b = q$, $\sum_{i=a+1}^b \mathrm{in}_q(f_i) = 1$ forces the unique edge entering $q$ across $\sigma_{a+1} \cdots \sigma_b$ to be the final arrival at checkpoint $b$, guaranteeing zero intermediate visits to $q$ between $a$ and $b$ (both for $b = a + 1$ and $b > a + 1$).
    - Completeness takes a minimum-length run (strictly decreasing visits to each $q$), placing at most $4$ checkpoints per state ($m \le 4 N_Q - 1$) with $|f_i| \le N_Q (x + N_Q \|\Delta\| + 1)$.
  - **No gaps found.**
- **Theorem 6 (Bounded-Chain Shortcutting & Lexicographic Termination):**
  - **Crucial anti-shift check:** Neither the collapse $(C_i, c_i, a_i) \cdots (C_j, c_j, a_j) \mapsto (C_i, c_i, a_j)$ (when $v(c_j) > v(a_i)$) nor the Type-2 closing climb $c_j \xrightarrow{\gamma_{q_i}^{r^*}} a_i$ (when $v(c_j) \le v(a_i)$) shifts **any** remaining bridge or subpath! Every bridge retains its exact original endpoints, and every new climb stays strictly inside the single connected valid chain $C_i = C_j$ (Lemma 8(1)), so no disequality guard or zero floor can ever be newly hit.
  - **Case 2 lexicographic termination check:** Examining the first $K + 1$ blocks of the infinite bounded-chain sequence guarantees a minimal repeat $1 \le i < j \le K + 1$ (so $i \le K$). When $v(c_j) > v(a_i)$, collapsing blocks $i, \dots, j$ leaves coordinates $1, \dots, i-1$ of $\Phi = (v(a_1), \dots, v(a_K)) \in \{0, \dots, Z_{\max}\}^K$ unchanged and strictly increases coordinate $i \le K$ from $v(a_i)$ to $v(a_j) \ge v(c_j) > v(a_i)$ while preserving infiniteness of the sequence. Finiteness of $\{0, \dots, Z_{\max}\}^K$ forces the Type-2 branch ($v(c_j) \le v(a_i)$) to trigger after finitely many collapses, yielding $L' = j - 1 \le K \le N_Q^2$.
  - **Case 1 & Case 3 edge cases:** Verified $k^* = 0$, $L = 0$ (single bridge $\text{br}_0$), adjacent $\mathrm{Conf}_+^{\mathrm{val}}$ visits ($k_{t+1} = k_t + 1$, zero-length pessimistic prefix $a = b$ in bridge), $k_{\mathrm{last}} = -1$ ($L' = 0$ in Type 3), and $k_{\mathrm{last}} \ge 0$ (where $\rho[k_{\mathrm{last}} \dots r_1]$ is pessimistic from $v(a_{L'}) \le B_0$, giving $v(d^*) \le B_0 + (N_Q - 1)\|\Delta\|$ and $v(d_1) \le B_0 + N_Q \|\Delta\|$).
  - **Polynomial witness size & verification time:** At most $N_Q^2$ blocks, $N_Q^2 + 2$ Lemma 9(3) certificates, $N_Q^2 + 1$ Lemma 8(3) climbs; all waypoint counters $\le B_0 + N_Q \|\Delta\|$; all flow entries $\le N_Q(B_0 + 2N_Q\|\Delta\| + 1)$ of bit-length $O(\log N_Q + \log(B_0 + 1) + \log \|\Delta\|)$.
  - **Why reachability does not leak in:** Returning to a bounded chain $C_i$ at height $v(c_j) \le v(a_i)$ immediately closes an *infinite cycle* (Type 2) without needing to reach any target configuration beyond $c_j$; target reachability cannot terminate on a downward repeat. Thus Theorem 6 does not conflict with the open `NP` vs `coNP^{NP}` status of reachability (Chistikov et al., *CONCUR 2024*).

---

## 3. Verification Script, AST Audit, Hygiene, and Independent Clean-Room Checks

1. **`verify.py` execution:** Ran `.venv/bin/python -B -W error -u targets/laroussinie-1211.4651-cctlpm-mc/verify.py` -> exit `0`, all 9 test groups `[PASS]`, `ALL CHECKS PASSED`. Zero `__pycache__` present in `targets/laroussinie-1211.4651-cctlpm-mc/`.
2. **Full AST audit of `verify.py`:**
   - Only import: `from collections import deque`.
   - `BinOp`: `Add`, `BitAnd`, `BitOr`, `Mult`, `RShift`, `Sub` (exact integer/set ops only; zero `Div`, `FloorDiv`, `Pow`).
   - `AugAssign`: `Add`, `Sub`.
   - `UnaryOp`: `Not`, `USub`.
   - Zero `float`/`complex` literals; zero `Decimal`, `Fraction`, `pow`, `eval`, `exec`, `compile`, `__import__`, `random`, `math`. Uses built-in `divmod` on exact positive integers and `>> 1` for midpoint.
3. **Hygiene of `TARGET.md` and `PROOF.md`:**
   - `parse_target_md(Path("targets/laroussinie-1211.4651-cctlpm-mc/TARGET.md"))` succeeded cleanly (`contested=False`, `status='candidate'`).
   - `TARGET.md`: `$$=0` (even), `$=124` (even), `file://=False`, `notes/=False`, `## Literature Check=False`, `## Scope and Non-Claims=True`.
   - `PROOF.md`: `$$=36` (even), `$=2600` (even), `file://=False`, `notes/=False`, `## Literature Check=False`, `## Scope and Non-Claims=True`.
4. **Independent zero-shared-code clean-room stress tests (`/tmp/audit_laroussinie/clean_room_audit.py` and `clean_room_lemma6_and_9.py`):**
   - **Lemma 4 fuzz test:** `400/400` random Kripke structures ($n \in \{1, 2, 3\}$, weights in $[-3, 3]$, thresholds in $[-6, 6]$) matched an independent 80-step brute-force survival checker with `0` discrepancies.
   - **Lemma 6 fuzz test:** `300/300` random graphs matched exact `Avoid-Zero` against exact $\mathcal{A}_+ \vee \mathcal{A}_-$ non-termination (`YES=245, NO=55`, `0` discrepancies).
   - **Theorem 6 fuzz & adversarial multi-guard test:** `500/500` random multi-guard $\mathbb{N}$-OCAs ($n \in \{2, 3, 4\}$, parallel edges, multiple distinct disequality guards $c \neq v_q$, `YES=314, NO=186, amb=0`): every single `YES` instance produced a verified bounded-chain witness hitting all branches (`TYPE1: 35`, `TYPE1_ZERO: 189`, `TYPE1_BR0: 41`, `TYPE2_CASE2: 23`, `TYPE2_FROM_C1: 1`, `TYPE3_ZERO: 25`), respecting every counter bound, drop bound, and pessimism invariant in `PROOF.md`. Four targeted adversarial multi-guard stress tests (nonzero-drop multi-guard bounce, 2-state parity-locked trapped multi-chain bounce -> `TYPE2_CASE2`, parity-escape bounded-to-unbounded -> `TYPE1`, and $L' \ge 1$ bounded-chain prefix into pessimistic zero cycle -> `TYPE3`) all passed cleanly.

---

## 4. Final Verdict

**`PASS`** — The proof in `PROOF.md` is complete, self-contained, mathematically rigorous, and verified by both `verify.py` and independent clean-room adversarial testing. Ready for Gate 3 novelty review.
