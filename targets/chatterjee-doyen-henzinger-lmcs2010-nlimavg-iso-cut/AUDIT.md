# Independent Adversarial Audit: `chatterjee-doyen-henzinger-lmcs2010-nlimavg-iso-cut`

**Auditor:** `audit-2` (strictly blind Pass-1; `notes/` completely unread; prior board posts on this target unread)  
**Target:** `targets/chatterjee-doyen-henzinger-lmcs2010-nlimavg-iso-cut/`  
**Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, canonical *LMCS* Version of Record PDF (`lmcs:1084`)  
**Verdict:** **`PASS`** (mathematically airtight for both `liminf` and `limsup` semantics; 3 minor non-blocking nits logged in §5)

---

## 1. Primary-Source & Statement Fidelity (LMCS VoR)

Downloaded and directly verified the canonical *Logical Methods in Computer Science* Version of Record:

- **Landing page:** `https://lmcs.episciences.org/1084` — HTTP/2 `200`, `0` errata/corrigenda/retractions.
- **VoR PDF:** `https://lmcs.episciences.org/1084/pdf` — HTTP/2 `200`, `content-type: application/pdf`, exact byte size `315,943` bytes, exact page count `23` pages (matching published `Vol. 6 (3:10) 2010, pp. 1–23`; submitted Dec. 15, 2009; published Aug. 30, 2010).
- **SHA-256 receipt:** `6248a433cc4740229823b24ea9328959ca056147320aa41f0b3f3e5af90a18c0` — exact 64-hex match to `TARGET.md:9`.
- **Verbatim open problem & model definitions (visually verified on PDF pp. 1 & 10, text verified on PDF pp. 1–6, 9–13):**
  - Verbatim §3.1 p. 10 quote (`TARGET.md:27`) matches PDF p. 10 word-for-word: *"Now, we show that the isolated cut-point languages of deterministic discounted-sum and limit-average automata are $\omega$-regular. For nondeterministic automata, the same property holds in the discounted-sum case, but the question is open for limit-average."* (Also echoed on §1 p. 3.)
  - §2 (pp. 4–5) exact definitions match `TARGET.md` and `PROOF.md`: finite $Q$, finite $\Sigma$, total transition relation $\delta \subseteq Q \times \Sigma \times Q$, rational weights $\gamma : \delta \to \mathbb{Q}$, $\sup$ over runs, `LimAvg` defined with $\liminf$ and explicit p. 5 remark that all results hold equally for $\limsup$, and isolated cut-point $|L(w) - \eta| > \varepsilon$ for all $w \in \Sigma^\omega$ (p. 9).
  - Theorems 3.1, 3.4, 3.5, and 3.6 are cited accurately.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

### 2.1 Setup, Integer Normalization & Fact 1 (`PROOF.md:11–70`)

**Verdict: Airtight.**

- Trivial cases ($\Sigma = \emptyset$ and constant $\gamma$) handled cleanly (`PROOF.md:21`).
- Shifting by a rational $\eta' \in (\eta - \varepsilon, \eta + \varepsilon)$ with $\delta' = \varepsilon - |\eta - \eta'| > 0$, clearing denominators by $D \in \mathbb{N}_+$ to $c(e) = D(\gamma(e) - \eta') \in \{-W, \dots, W\}$ ($W \ge 1$ when $\gamma$ is non-constant), and setting $\varepsilon_0 = D\delta'/2$ yields $|L_c^{\mathrm{mode}}(w)| > 2\varepsilon_0$ and $0 < \varepsilon_0 < W/2$, $W - 2\varepsilon_0 > 0$ (`PROOF.md:23–40`).
- Concatenation identities for $W(\rho)$ and $D(\rho)$, including $D(\rho_1 \cdots \rho_m \rho_{m+1}) \ge -2 D_0$ when $W(\rho_t) \ge 0$ for $1 \le t \le m$ and $D(\rho_t) \ge -D_0$ for all $t$, hold unconditionally (`PROOF.md:44–46`).
- Fact 1 (`PROOF.md:58–66`): Stack-peeling at $x$-boundaries after $p$ maintains $\le Q_0$ distinct states on the stack ($\le Q_0 - 1$ copies of $x$), proving $L_c^{\liminf}(p x^\omega) = L_c^{\limsup}(p x^\omega) = \mu_{\max}(S(p), x)$, and $S E = S$ forces all $x$-boundary states into $S$ on linked pairs $(S, E)$. Note $L_E \subseteq \Sigma^+$ excludes $\varepsilon$, so $R = \bigcup_{(S, E) \text{ good}} P_S \cdot L_E^\omega$ is genuinely $\omega$-regular.

### 2.2 Lemma 1 (Idempotent Monochromaticity) & Proposition 1 (`PROOF.md:72–111`)

**Verdict: Airtight.**

- **Lemma 1 (`PROOF.md:74–101`):** Choosing $N > 4W(Q_0 + 2)/\varepsilon_0 \ge 25$ and $w_b = p(x^{NM|y|} y^{bM|x|})^\omega$ ($1 \le b \le N^2$):
  - At $b = 1$: $r' \mid M = Q_0!$ yields an exact period run with mean $> \frac{N}{N+1}(W + 2\varepsilon_0) > W + \varepsilon_0$, forced $> W + 2\varepsilon_0$ by isolation.
  - At $b = N^2$: stack-peeling simple $y$-cycles in every $y$-block bounds $L_{c_+}^{\limsup}(w_{N^2}) < W - 2\varepsilon_0 + \frac{2W(Q_0 + 1)}{N} < W - \varepsilon_0$, forced $< W - 2\varepsilon_0$ by isolation.
  - Step $b \to b + 1$: each $y$-block has $b M |x| \ge Q_0$ copies of $y$, so pigeonhole extracts a simple $y$-cycle $C_k$ of length $r_k \in \{1, \dots, Q_0\}$; inserting $M|x|/r_k$ copies preserves validity and adds nonnegative $c_+$-weight. Collapsing inserted segments (before, inside, or after the period-$k$ insertion) yields $n' - n \le (k+1)M|x||y|$ and $n \ge k P_b$, giving $\frac{N+b}{N+b+1}(W + 2\varepsilon_0) > W + \varepsilon_0$ for BOTH $\liminf$ and $\limsup$.
- **Proposition 1 (`PROOF.md:103–111`):** Infinite Ramsey's Theorem on $\{i, j\} \mapsto h(w[m_i..m_j)) \in \mathcal{M}$ after thinning to constant $(S(w[0..m_k)), \rho_{m_k}) = (S, q)$ yields a linked pair $(S, E)$ with $w \in P_S \cdot L_E^\omega$; choosing $t > 1$ with $2W m_{i_1} < \varepsilon' m_{i_t}$ yields a length-$1$ $y$-cycle witnessing $\mu_{\max}^+(S, y) > W + 2\varepsilon_0$, hence $(S, E)$ is good and $w \in R$.

### 2.3 Section 3 — `limsup` Inclusion (`PROOF.md:113–121`)

**Verdict: Airtight.**

- Infinite Ramsey on $\delta = \varepsilon_0/4$-quantized maximum $c_+$-averages $a_{y_{i,j}}^+(q_1, q_2)$ produces a monochromatic limit $A \in [0, 2W]^E$.
- Choosing $t_3 > 2$ with $|v| \ge \frac{2W}{\delta}|u|$ gives $A(q_a, q_c) \ge A(q_b, q_c) - 3\delta$ for all $(q_a, q_b), (q_b, q_c) \in E$.
- Lemma 1 + Fact 1 yield a simple $z$-cycle with average $A > W + 2\varepsilon_0 - \delta$; closing each edge $(q_j, q_{j+1})$ via $(q_{j+1}, q_j) \in E^{r-1} = E$ (for $r \ge 2$) and averaging extracts $q^* \in S$ with $(q^*, q^*) \in E$ and $A(q^*, q^*) > W + \varepsilon_0$, yielding $a_{z_k}^+(q^*, q^*) > W + \frac{3}{4}\varepsilon_0$ for all $k \ge 1$ and an infinite run on $w$ with $\mathrm{LimAvg}_{c_+}^{\limsup} \ge W + \frac{3}{4}\varepsilon_0 > W$.

### 2.4 Section 4.2 — Lemma 2 (Multi-Idempotent Non-Nilpotency) (`PROOF.md:141–193`)

**Verdict: Airtight.**

- $m = 0$: $SE = S \neq \emptyset$ implies $(E|_{S \times S})$ has a directed cycle, hence is non-nilpotent.
- $m \ge 1$: Well-definedness of $\mu_j(q_1, q_2)$ via pigeonhole on $s_0, \dots, s_{Q_0}$ inside $u_j^{Q_0 + 1}$ cleanly handles both $a = 0$ (using $F_j^b = F_j$) and $b = Q_0$ (using $F_j^{Q_0 + 1 - b} = F_j$).
- Exact identity $L_c^{\liminf}(w_{1/x}) = g(x)$ (`PROOF.md:162–173`):
  - Upper bound: nested stack-peeled $u_j$-cycles inside block $t$ all satisfy $(q_t, s) \in h(\alpha_{j-1})F_j$, $(s, s) \in F_j$, $(s, q_{t+1}) \in R_j$, and $|P_t - r^t| \le C_0'$ bounds weight even when $\mu_j < 0$.
  - Lower bound: $k_t(r) \ge 3 + Q_0$ guarantees $d = \lfloor (k - 2)/r_0 \rfloor \ge 1$ and $b = k - 1 - d r_0 \in \{1, \dots, r_0\}$, so both prefix $\alpha_{j-1} u_j$ and suffix $u_j^b \beta_j$ are valid; affine convexity over $\theta = \frac{s'}{T_{N-1} + s'}$ prevents intermediate-step dips from dropping below $\min(\text{block endpoints}) - O_r(r^{-N})$.
- Uniform Lipschitz bound $|g(x_1) - g(x_2)| \le \frac{2W|x_2 - x_1|}{1 - \max(x_1, x_2)}$ proves continuity on $(0, 1)$.
- Near $x = 1$: Lemma 1 + Fact 1 on $w_{\mathrm{per}}$ produce periodic $\mathbf{q}^*$ with mean $> \frac{3}{2}\varepsilon_0$, giving $g(x_1) > 2\varepsilon_0$.
- Near $x = 0$: $(M|_{S \times S})^{Q_0} = \mathbf{0}$ forces some $t_k \in [k Q_0 m, (k+1) Q_0 m)$ with $\mu(q_{t_k}, q_{t_k+1}) \le \varepsilon_0$ for every $\mathbf{q} \in \mathcal{Q}$ and $k \ge 0$, yielding $g(x_0) \le \frac{3}{2}\varepsilon_0$, hence $g(x_0) < -2\varepsilon_0$ by isolation.
- IVT on $[x_0, x_1]$ yields $g(x^*) = L_c^{\liminf}(w_{1/x^*}) = 0$, contradicting isolation.

### 2.5 Section 4.3 — Lemma 3 (Factorization-Forest Bounded-Drop Theorem) (`PROOF.md:195–263`)

**Verdict: Airtight.**

- Base case $d = 0$ ($\alpha_0 = \varepsilon_0/2 \in (0, W/4)$, $C_0 = W + \alpha_0 > W$) and non-circular inductive constants $(L_1, M_1, T_2, U_{\max}, L_2, U'_{\max}, D_{\mathrm{piece}}, \alpha_d, C_d)$ (`PROOF.md:213–216`) checked line-by-line: all monotonicity and inequality hypotheses hold ($L_1 \ge 9$, $M_1 > 16 L_1 > 2 L_1$, $L_2 > L_1$, $\alpha_d = \varepsilon_0 / (2 \cdot 8^d) \le \varepsilon_0 / 2$, $C_d \ge 2C$).
- **4-Line Chunk Lemma (`PROOF.md:235–237`):** $j \ge a + 2$ follows from $|x_a| + |x_j| < 2 L_1 < M_1 \le |u|$; averaging on the $G(u)$-cycle gives $\sigma : q_t \xrightarrow{u} q_{t+1}$ with $W(\sigma) > \varepsilon_0 |u|$; idempotency $F^3 = F$ works for arbitrary (non-complete) idempotents $F$; replacing the TINY endpoints shifts weight by $> -4W L_1 \ge -\frac{\varepsilon_0}{2} M_1$, giving $W(\rho) > \frac{\varepsilon_0}{2}|u| \ge \alpha_d |u|$.
- **Two-threshold greedy partition (`PROOF.md:239–261`):** Verified the loop invariant (`rem` empty entering Steps 2 & 3), strict cursor progress, scan bounds $S_{\mathrm{tiny}}(j' - 1) < M_1$ and $S_{\mathrm{med}}(j' - 1) < T_2$, all five piece bounds (Trigger 1, Trigger 2, standalone MEDIUM, pending remainder `rem`, HUGE piece $\mathrm{rem} \cdot x_h$), and global concatenation for both $m \ge 1$ and $m = 0$.

### 2.6 Section 4.4 — König's Lemma, Effectiveness & Bounded-Energy Corollary (`PROOF.md:267–285`)

**Verdict: Airtight (with 1 minor integrality nit on $B = C_H$ in the Corollary).**

- **König's Lemma (`PROOF.md:271–276`):** Prefix-closedness holds because $D(\rho') \ge D(\rho) \ge -B$ for every prefix $\rho'$ of $\rho$; finite branching ($\le |S|$ at root, $\le |Q|$ elsewhere) and infiniteness ($|v_k| \ge k$) yield $\rho_\infty$ on $x_1 x_2 \cdots$ with $W(\rho_\infty[i..n]) \ge -B$ for all $0 \le i \le n$; prepending $q_I \xrightarrow{p} q_0$ gives $\mathrm{LimAvg}_c^{\liminf}(\hat{\rho}) \ge 0$, hence $w \in L_{\ge \eta}^{\liminf}$ by isolation.
- **Effectiveness (`PROOF.md:280`):** Given rational $\eta' \in (\eta - \varepsilon, \eta + \varepsilon)$, finite BFS in $2^Q \times \mathcal{M}$ enumerates all linked pairs $(S, E)$ and representatives $x_E \in L_E$; DP + Karp's maximum-cycle-mean algorithm on $(S, E \cap (S \times S))$ decides goodness ($\mu_{\max}(S, x_E) > 0$, without needing $\varepsilon$) and builds an explicit NBA for $R$.
- **Bounded-Energy Corollary (`PROOF.md:282–284`):** Both directions of the capped-energy proof are exact (last-cap index $i \in \{0, \dots, n-1\}$ for $\Rightarrow$, telescoping $e_t \le e_{t-1} + c_t$ for $\Leftarrow$). Minor nit: $C_H$ from Lemma 3 need not be an integer, so taking $B := \lfloor C_H \rfloor \in \mathbb{N}$ (or $\lceil C_H \rceil \in \mathbb{N}$, valid since all $c(e) \in \mathbb{Z}$) makes $\{0, \dots, B\}$ an exact finite integer state set.

---

## 3. Computational Verification & Independent Clean-Room Reproduction

### 3.1 Target Verifier (`verify.py`)

Executed `.venv/bin/python -B -W error -u targets/chatterjee-doyen-henzinger-lmcs2010-nlimavg-iso-cut/verify.py` (exit `0`). Verbatim stdout matches `TARGET.md:57–67` identically:

```text
AST_SELF_AUDIT=PASS nodes=5458
THM35_DET_SCC_OK cycles=6 eta=1/2 isolated=True
THM36_BOOL_RED_OK words=31 steps_checked=1256
NLIMAVG_MIXING_OK pairs=400 hit_half=True min_3branch=2/3
IH_INDUCTION_EXACT_OK heights=3 sequences=24
FOUR_LINE_LEMMA_OK words=32 noncomplete_idempotent_checked=True
ENERGY_AND_MI_OK states_2st=3 states_3st=4 bad_mi_nilpotent=True
LIMSUP_LIMINF_SEPARATION_OK k_checked=14 exact_hit=1/3
ALL_CHECKS_PASSED
```

### 3.2 Independent AST Audit of `verify.py`

Independently parsed `verify.py` (`653` lines) via Python's `ast`:

- **Total AST nodes:** `5,458` (exact match to `AST_SELF_AUDIT=PASS nodes=5458`).
- **Imports:** `['ast']` (`0` `ImportFrom`).
- **Operators:** `BinOp`/`UnaryOp` = `[('Add', 59), ('Mult', 71), ('Not', 5), ('Sub', 69), ('USub', 65)]`; `AugAssign` = `[('Add', 5)]`.
- **Forbidden constructs:** `0` floats, `0` complex constants, `0` `/`, `//`, `%`, `**`, `pow`, `divmod`, `~` (`Invert`), shifts, or bitwise ops.

### 3.3 Independent Zero-Shared-Code Clean-Room Verification

Wrote and ran an independent exact-`Fraction` verifier in `/tmp/audit2_cdh/cleanroom.py` (deleted after running) sharing zero code with `verify.py`:

1. **Full effective NBA linked-pair BFS & exact Karp algorithm (`PROOF.md:280`):** Built a 4-state total nondeterministic `LimAvg` automaton with prefix routing, a switching good component, and a bad sink (non-complete idempotent $E \neq J$, $S \subsetneq Q$, $SE = S$). Computed all `4` linked pairs and `2` good pairs via BFS + DP + exact Karp maximum-cycle-mean, verified monochromaticity and exact classification across all `450` periodic words $p x^\omega$ ($|p| \le 3, 1 \le |x| \le 4$), and verified the Bounded-Energy Corollary ($\mathcal{E}_B$, $B = 2$) across `200` random length-80 words (`100` good words survive, `100` bad words die).
2. **Lemma 2 geometric-block function $g(x)$ & IVT zero crossing (`PROOF.md:141–193`):** Built a 3-state non-isolated automaton with nilpotent $M_{>0}(u_1 u_2 a; u_1, u_2)|_{S \times S}$ on $S = \{1, 2\}$ ($+2$ mean on $u_1$, $-1$ mean on $u_2$); computed $\mu_1, \mu_2$ from exact cycle means and evaluated $g(x)$ across all `20` valid periodic sequences of period $2, 4$ in $S$, verifying $g(0.95) > 0$, $g(0.05) < 0$, the exact Lipschitz bound $|g(x_1) - g(x_2)| \le \frac{2W|x_2 - x_1|}{1 - \max(x_1, x_2)}$, and the exact IVT zero crossing at $x^* = 0.500000$ ($|g(x^*)| < 10^{-6}$).
3. **Lemma 3 exact `Fraction` constants & explicit 4-Line Chunk Lemma runs (`PROOF.md:195–263`):** Independently verified Lemma 3 constants for $W = 3, \varepsilon_0 = 2/5$ across heights $d = 1, 2, 3$ on `30` random and adversarial sequences, and explicitly constructed the boundary-replaced runs $\rho_{\mathrm{first}} \cdot \sigma_{\mathrm{mid}} \cdot \rho_{\mathrm{last}}$ across all `9` pairs $(p, q) \in F D(u) F$ on a 4-state non-complete idempotent automaton, confirming $W(\rho) \ge W(\sigma) - 2W(|x_a| + |x_j|) > 0$.

Verbatim clean-room stdout:
```text
CLEANROOM_CDH_OK linked=4 good=2 periodic=450 ivt_seqs=20 l3_seqs=30 rebuilt=9
```

---

## 4. Packaging, Schema & Hygiene Check

- **`parse_target_md` (`tools/gen_index.py`):** Passed cleanly (`slug='chatterjee-doyen-henzinger-lmcs2010-nlimavg-iso-cut'`, `status='candidate'`, `owner='scout-1'`, `updated='2026-12-26T21:50:33Z'`, `identifiers=['doi:10.2168/LMCS-6(3:10)2010', 'lmcs:1084']`, `contested=False`).
- **Markdown / MathJax & leak hygiene:**
  - `TARGET.md` (`78` lines): raw `dd=4, sd=168`, stripped `dd=4, sd=168`, `0` odd lines, `## Scope and Non-Claims` present (`TARGET.md:71–78`), `0` body leaks.
  - `PROOF.md` (`306` lines): raw `dd=102, sd=2232`, stripped `dd=102, sd=2232`, `0` odd lines, `## 6. Scope and Non-Claims` present (`PROOF.md:299–306`), `0` body leaks.
- **Sibling / duplicate / contamination check:** `0` sibling targets (fuzzy match `agrawal-tr97-060-bp-obdd-sat-gap` is unrelated probabilistic OBDD SAT), `0` `CONTESTED.md`, `0` `__pycache__` or `.pyc` files, `/tmp/audit2_cdh` deleted, `TARGET.md`/`PROOF.md`/`verify.py` untouched.

---

## 5. Minor Non-Blocking Nits

1. **`PROOF.md:282` (Corollary integrality of $B$):** Writes `B = C_H` and `maintaining energy in {0, ..., B}`, whereas $C_0 = W + \varepsilon_0 / 2$ (and hence $C_H$) from Lemma 3 need not be an integer. Because all shifted weights $c(e)$ are integers, $W(\rho_\infty[i..n]) \ge -C_H \iff W(\rho_\infty[i..n]) \ge -\lfloor C_H \rfloor$, so taking $B := \lfloor C_H \rfloor \in \mathbb{N}$ (or $\lceil C_H \rceil$) makes $\{0, \dots, B\}$ an exact finite set of integers (and handles the trivial constant-weight case with $B = 0$).
2. **`verify.py:42–74` (`ast_self_audit`):** Does not explicitly check `ast.UnaryOp` (specifically `ast.Invert` `~`); our independent AST audit confirmed `0` `Invert` nodes (`ops=[('Add', 59), ('Mult', 71), ('Not', 5), ('Sub', 69), ('USub', 65)]`).
3. **`PROOF.md:282` (trivial constant-weight branch):** In §1.1 (`PROOF.md:21`), the constant-weight case ($\min \gamma = \max \gamma = c_0$) is dispatched before defining $C_H$, so the Bounded-Energy Corollary statement implicitly refers to the non-trivial case (and holds trivially with $B = 0$ in the constant-weight case as well).

---

## 6. Final Verdict

**`PASS`** — The affirmative resolution (`YES`) for both `liminf` and `limsup` semantics, the effective NBA construction (given rational $\eta' \in (\eta - \varepsilon, \eta + \varepsilon)$), and the Bounded-Energy Drop Corollary are complete, mathematically rigorous, faithful to the published *LMCS* 2010 VoR, independently verified by exact pure-integer and zero-shared-code clean-room checks, and cleanly scoped and packaged.
