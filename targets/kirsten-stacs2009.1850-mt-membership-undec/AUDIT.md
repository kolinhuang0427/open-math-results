# Adversarial Blind Audit — `kirsten-stacs2009.1850-mt-membership-undec`

- **Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the primary-source paper)
- **Target:** `targets/kirsten-stacs2009.1850-mt-membership-undec/`
- **Primary Source:** D. Kirsten and S. Lombardy, *"Deciding Unambiguity and Sequentiality of Polynomially Ambiguous Min-Plus Automata"*, *STACS 2009*, *LIPIcs* Vol. 3, pp. 589–600 (`doi:10.4230/LIPIcs.STACS.2009.1850`)
- **Claimed Verdict:** Undecidable (negative answer to §3.5 open question, p. 595)
- **Audit Verdict:** **`PASS`**

---

## 1. Primary-Source Verification

Downloaded and inspected the published *LIPIcs* PDF (`LIPIcs.STACS.2009.1850.pdf`, 12 pages, pp. 589–600; visually verified pp. 593–596).

- **Bibliographic metadata:** Exact match (Daniel Kirsten and Sylvain Lombardy, *STACS 2009*, *LIPIcs* 3, pp. 589–600, 2009, `doi:10.4230/LIPIcs.STACS.2009.1850`, Creative Commons Attribution-NoDerivs 3.0 license on p. 600).
- **Verbatim open question (§3.5, p. 595):**
  > *"Is the membership problem of $\langle \mathrm{MT}(\mathbb{Z}_\omega, \mathcal{A}) \rangle_0^\#$ decidable?"*
  Exact word-for-word match in `TARGET.md` and `PROOF.md`.
- **Definitions verified against §2–§3 (pp. 590–595):**
  - Semiring $\mathbb{Z}_\omega = (\mathbb{Z} \cup \{\omega, \infty\}, \min, +, \infty, 0)$ includes **negative integers** ($\cdots \le -1 \le 0 \le 1 \le \cdots \le \omega \le \infty$), and min-plus automata are explicitly defined over $\mathbb{Z}_\infty$ ($\mu : \Sigma^* \to \mathbb{Z}_\infty^{Q \times Q}$, $\lambda, \varrho \in \mathbb{Z}_\infty^Q$, p. 590). Thus weights in $\{-1, 0, +1\}$ are fully within Kirsten–Lombardy's definition.
  - Trimness, polynomial ambiguity, Theorem 2.1 (p. 591: trim $A$ is polynomially ambiguous iff for every $q \in Q$ and $w \in \Sigma^*$ there is at most one path for $w$ from $q$ to $q$), metatransitions (MT1–MT3, p. 591), induced metatransitions $\langle P_0, M', R_1\rangle$ and Lemma 3.1 (p. 592), $P$-clones/$R$-clones and $\mathrm{MT}(\mathbb{Z}_\omega, A)$ (p. 592), antisymmetry of $\le_e$ (§3.3(ii), p. 593), normalization $\bar{M}[p, q] = M[p, q] - \mathrm{mind}(M)$ and stabilization $e^\sharp$ via `(S2)` sequences (§3.4, pp. 593–594), and closure $\langle \mathrm{MT}(\mathbb{Z}_\omega, A) \rangle_0^\#$ (§3.5, p. 594) all match `PROOF.md` faithfully.

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

### Section 2: Reduction from Deterministic Two-Counter Machines
- **Preprocessing:** Adding fresh $q_0, q_{\mathrm{clr},1}, q_{\mathrm{clr},2}, q_{\mathrm{fin}}$ ensures $q_0$ has no incoming transitions, $q_{\mathrm{fin}}$ has no outgoing transitions, $q_0 \neq q_{\mathrm{fin}}$ (even if $q_0^{\mathrm{orig}} = q_{\mathrm{halt}}^{\mathrm{orig}}$), and $M$ halts from $(q_0^{\mathrm{orig}}, 0, 0)$ iff the preprocessed machine has a valid run of length $L \ge 1$ from $(q_0, 0, 0)$ to $(q_{\mathrm{fin}}, 0, 0)$. The nondeterministic choice at $q_{\mathrm{halt}}^{\mathrm{orig}}$ (`dec1` vs `z1`) is unreachable unless $M$ halts and preserves exact halting equivalence.
- **Construction of $A(M)$:** Every transition $\tau \in \Delta$ gets its own distinct alphabet symbol, so every letter has at most one edge in $Q_M \times Q_M$. Weights lie in $\{-1, 0, +1\}$. Target $t^* = \langle I, M_0, F \rangle$ ($1 \times 5$ all-zero matrix with $P_0 = R_0 = \{s\}$, $P_1 = R_1 = F$) satisfies MT1–MT3.
- *(Non-blocking cosmetic nit #1)*: On line 29, the parenthetical trivial NO-instance for disconnected $q_0 \notin Q_M$ mentions a 1-state automaton with target `[1]` instead of the fixed $1 \times 5$ all-zero target $t^*$ stated in Theorem 1; using the fixed 6-state trim unambiguous automaton with $I = \{s\}$, $F = \{q_{\mathrm{fin}}', b_1, b_2, b_{\mathrm{pos},1}, b_{\mathrm{pos},2}\}$, and single transition $(s, f) \mapsto +1$ ($f \in F$) keeps the exact same fixed $1 \times 5$ all-zero $t^*$ (and halting for 2-counter machines with $q_0^{\mathrm{orig}}$ graph-connected to $q_{\mathrm{halt}}^{\mathrm{orig}}$ is already undecidable).

### Section 3: Lemma 1 (Trimness and Linear Ambiguity)
- **Trimness:** Every $q \in Q_M$ is reachable from $q_0$ and co-reachable to $q_{\mathrm{fin}}$ by pruning, so $s \xrightarrow{\tau_{\mathrm{init}}} q_0 \leadsto q \leadsto q_{\mathrm{fin}} \xrightarrow{\tau_{\mathrm{halt}}} q_{\mathrm{fin}}' \in F$. Every $x \in B$ is reached from $s$ by $\tau_{\mathrm{init}}$ and reaches $F$ via $\varepsilon$ (for $S_{\mathrm{sink}}$) or $\tau_{\mathrm{halt}}$ (for $p_i, n_i \to b_i$). Verified.
- **Ambiguity:** No edge enters $s$, leaves $q_{\mathrm{fin}}'$, or crosses between $Q_M$ and $B$; $Q_M$ is deterministic per letter; $B$ is a DAG of self-loops plus forward edges $\{p_i, n_i\} \to S_{\mathrm{sink}}$. Thus no state $x \in Q$ has two distinct paths $x \to x$ on any $v \in \Sigma^*$, so Theorem 2.1 gives polynomial ambiguity. Direct count verified: for $|w| = n \ge 1$ starting with $\tau_{\mathrm{init}}$, at most $1 + 2(2n - 1) + 2n = 6n - 1 < 6n + 5$ accepting paths (and $0$ for $w = \varepsilon$ or words not starting with $\tau_{\mathrm{init}}$).

### Section 4: Lemma 2 (Word Semantics)
- Any $w \in \Sigma^+$ with $\mu(w)[s, q_{\mathrm{fin}}'] \neq \infty$ must have the form $\tau_{\mathrm{init}} u \tau_{\mathrm{halt}}$ with $u \in \Delta^+$ (since $q_0 \neq q_{\mathrm{fin}}$).
- Track-by-track path weight computation verified:
  - $\mu(w)[s, q_{\mathrm{fin}}'] = 0 \iff u$ follows control transitions from $q_0$ to $q_{\mathrm{fin}}$;
  - $\mu(w)[s, b_{\mathrm{pos},i}] = \min(\{0\} \cup \{c_i(t) : \mathrm{op}_t = \mathrm{dec}_i\}) = 0 \iff c_i(t) \ge 0$ at every step;
  - $\mu(w)[s, b_i] = \min(\{0\} \cup \{\pm c_i(t-1) : \mathrm{op}_t = \mathrm{z}_i\} \cup \{\pm c_i(L)\}) = 0 \iff c_i(t-1) = 0$ at every zero-test and $c_i(L) = 0$.
  Exact equivalence holds.

### Section 5: Lemmas 3 and 4 (Stabilization Elimination)
- **Lemma 3 (Support and Entry Invariant):** Verified by structural induction over generators, min-plus products, and stabilizations. Crucially, the $5$-block structure $\{s\} / Q_M / \{q_{\mathrm{fin}}'\} / \{p_i, n_i\} / S_{\mathrm{sink}}$ is closed under composition and prevents any path in $Q_M^{\mathrm{ext}}$ (resp. $S_{\mathrm{sink}}$) from visiting $B$ (resp. leaving its singleton). For stabilization $e^\sharp$ with $e^\sharp[x, y] \in \mathbb{Z}$ ($x, y \in Q_M^{\mathrm{ext}}$ or $S_{\mathrm{sink}}$), any `(S2)` sequence $x = u_0, \dots, u_r = y$ stays inside $Q_M^{\mathrm{ext}}$ (resp. $S_{\mathrm{sink}}$), forcing $e[u_\ell, u_\ell] = 0$, hence $\mathrm{mind}(e) = 0$, $\bar{M} = M$, and $e^\sharp[x, y] = 0$ (while $\mathrm{mind}(e) < 0$ sends all finite entries of $Q_M^{\mathrm{ext}} \times Q_M^{\mathrm{ext}}$ to $\omega$). Completely airtight.
- **Lemma 4 (Stabilization Elimination on Control Paths):**
  - *(Non-blocking cosmetic nit #2)*: Line 82 writes `x', y' \in Q_M \cap (P_0 \cap R_0) \times (P_1 \cap R_1)`, intending `(x', y') \in (Q_M \cap P_0 \cap R_0) \times (Q_M \cap P_1 \cap R_1)`.
  - $B$-preservation subclaim ($B \subseteq P_0(g) \implies B \subseteq P_1(g)$ and $B \subseteq R_1(g) \implies B \subseteq R_0(g)$ whenever $g$ has a finite entry in $Q_M \times Q_M$) checked across base, product, and stabilization cases.
  - Product case: $t[x, y] = 0$ ($x, y \in Q_M$) forces $z \in Q_M$ with $t_1[x, z] = t_2[z, y] = 0$ by Lemma 3(1)–(2); $B$-preservation gives $B \subseteq P_{\mathrm{mid}} \cap R_{\mathrm{mid}}$; concatenability of $\widehat{t}_1, \widehat{t}_2$ follows from $\alpha(\widehat{t}_i) = \alpha(t_i)$ and Lemma 3.1.
  - Stabilization case ($t = e^\sharp$): $e^\sharp[x, y] = 0$ forces $\mathrm{mind}(e) = 0$; IH(3) ($e[p_i, p_i] + e[n_i, n_i] = 0$) combined with $e[p_i, p_i], e[n_i, n_i] \ge \mathrm{mind}(e) = 0$ forces $e[p_i, p_i] = e[n_i, n_i] = 0$; combined with IH(4)–(5) and Lemma 3(2), every path in $B \times B$ stays at its endpoints and has constant weight $e[x, y] \in \mathbb{Z} \cup \{\infty\}$, so $e^\sharp = e = \widehat{e}^K$ on all of $B \times B$ for every $K \ge 1$. On $Q_M \times Q_M$, by antisymmetry of $\le_e$ (§3.3(ii)), any shortest `(S2)` sequence $x' = z_0, \dots, z_r = y'$ for $e^\sharp[x', y'] = 0$ is either a length-1 self-loop or simple ($r \le |Q_M| - 1 < K = |Q_M| + 1$), and padding $z_\ell$ by $K - r \ge 1$ steps yields a length-$K$ $0$-weight path in $\widehat{e}$ (since $\mu(u_0^K)$ has only $\{0, \infty\}$ entries on $Q_M \times Q_M$, $\widehat{e}^K[x', y'] = 0$). Completely airtight.

### Section 6: Proof of Theorem 1
- ($\Rightarrow$): Immediate from Lemma 2 and Lemma 3.1 of Kirsten–Lombardy.
- ($\Leftarrow$): Flattening outermost products $t^* = t_1 \cdots t_r$:
  - $t_1$ cannot be a stabilization because $P_0(t_1) = \{s\}$ and $s$ has no incoming edges (violating MT3/idempotence), so $t_1 = \langle I, \mu(\tau_{\mathrm{init}}), R_1 \rangle$.
  - $t_r$ cannot be a stabilization because $q_{\mathrm{fin}}' \in P_1(t_r) \cap R_1(t_r) = F$ has no outgoing edges (violating MT3/idempotence), so $t_r = \langle P_{r-1}, \mu(\tau_{\mathrm{halt}}), F \rangle$.
  - Since $q_0 \neq q_{\mathrm{fin}}$, $r \ge 3$ and $t_{\mathrm{mid}} = t_2 \cdots t_{r-1}$ satisfies $t_{\mathrm{mid}}[q_0, q_{\mathrm{fin}}] = 0$, $P_1 = \{q_0\} \cup B$, $R_{r-1} = \{q_{\mathrm{fin}}\} \cup B$.
  - Clone analysis verified: $q_0 \in R_1 = \alpha(\mu(v)) \cdot F$ forces $v = u_R \tau_{\mathrm{halt}}$ ($u_R \in \Delta^+$), hence $B \subseteq R_1$; symmetrically $q_{\mathrm{fin}} \in P_{r-1} = I \cdot \alpha(\mu(v'))$ forces $v' = \tau_{\mathrm{init}} u_P$ ($u_P \in \Delta^+$), hence $B \subseteq P_{r-1}$.
  - Applying Lemma 4 to $t_{\mathrm{mid}}$ yields $u \in \Delta^+$ with $\langle I, \mu(\tau_{\mathrm{init}} u \tau_{\mathrm{halt}}), F \rangle = t_1 \widehat{t}_{\mathrm{mid}} t_r = t_1 t_{\mathrm{mid}} t_r = t^*$, so $M$ halts by Lemma 2. Completely airtight.

---

## 3. Verification Runs

### Target `verify.py`
Executed `.venv/bin/python -B -W error -u targets/kirsten-stacs2009.1850-mt-membership-undec/verify.py` (exit 0):
```text
OK: A(M) trim + per-letter deterministic in Q_M (Theorem 2.1, <= 6|w|+5 paths); halting 2CM yields exact t*; bad-zero-test gives M[s,b1]=-1; negative counter gives M[s,bp1]=-1; Delta_1!=0 loops stabilize Q_M diagonal to OMEGA; Delta=0 loop and OMEGA-shortcut e^K (K=|Q_M|+1) preserve B x B and 0-control entries identically; AST clean.
```

### Independent Zero-Shared-Code Audit Script (`/tmp/audit4_kirsten_independent.py`)
Executed independent verification under `.venv/bin/python -B -W error -u` (exit 0):
- **AST purity check** on `verify.py`: zero `float`, `complex`, `ast.Div`, or `ast.FloorDiv` nodes.
- **Independent DP stabilization & full clone generation:** implemented $\mathbb{Z}_\omega$ and `(S2)` stabilization via length-indexed DP tracking zero-diagonal visitation.
- **Deep BFS closure on a tricky non-halting 2-counter machine** (connected control graph with $\Delta_1 = +1$ loop, sneaky `dec1; inc1` $\Delta_1 = 0$ loop with intermediate negative counter, and bad zero-test): explored 1,307 metatransitions across products and 33 stabilizations (2 with $\mathrm{mind} = 0$ preserving all of $B \times B$ identically, 26 with $\mathrm{mind} < 0$ sending all of $Q_M \times Q_M$ to $\{\omega, \infty\}$), confirming Lemma 3 on every element, catching `e^#[p1, bp1] = -1` on the sneaky loop, and verifying $t^*$ is never reached.
- **Halting machine with stabilization:** verified a valid halting run using an idempotent `(dec1; inc1)^#` loop produces $t^*$ identically both with stabilization and upon replacing `^#` by `^(|Q_M|+1)` ($K = 9$).

---

## 4. Verdict

**`PASS`** — Exact match with Kirsten–Lombardy (*STACS 2009*, §3.5 p. 595) and all underlying definitions; the two-counter machine reduction and stabilization-elimination argument (Lemmas 1–4 and Theorem 1) are complete, self-contained, and mathematically airtight (two minor non-blocking cosmetic nits noted above); both `verify.py` and independent closure/stabilization checks pass. Ready for Gate 3 novelty/prior-art sweep.
