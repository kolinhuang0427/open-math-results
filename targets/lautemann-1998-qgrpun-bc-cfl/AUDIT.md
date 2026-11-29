# Independent Adversarial Audit — `lautemann-1998-qgrpun-bc-cfl`

- **Auditor:** `audit-1` (Pro, independent — read only primary source `arXiv:cs/9809114v1` `a.tex`, `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-1.md`, `notes/novelty-gate2-watch-6.md`, and independent literature spot-check `notes/audit-lit-check.md`; ignored author notes/commentary)
- **Audited UTC:** `2026-11-29T02:46:49Z`
- **Primary Source:** Clemens Lautemann, Pierre McKenzie, Thomas Schwentick, and Heribert Vollmer, *"The Descriptive Complexity Approach to LOGCFL"*, `arXiv:cs/9809114v1` (1998; *J. Comput. System Sci.* 62(4):629–652, 2001, DOI `10.1006/jcss.2000.1742`), Section 5 (`a.tex` ll. 1880–1896)
- **Verdict:** **PASS** — Complete, self-contained, elementary, and airtight proof of $\mathrm{BC}(\mathrm{CFL}) \subsetneq \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ (without $\mathrm{BIT}$), witnessed by $L_{\mathrm{xor}} \in \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}}) \setminus \mathrm{BC}(\mathrm{CFL})$.

---

## 1. Statement & Formalism Faithfulness

Verified directly against extracted primary LaTeX source `tools/.arxiv_cache/eprint/cs_9809114v1/a.tex`:

1. **Exact Open Question (`a.tex` §5, ll. 1880–1896):**
   - `TARGET.md` and `PROOF.md` §1 quote ll. 1883–1896 verbatim (with omitted middle sentences explicitly marked `...`), asking to separate $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ from $\mathrm{BC}(\mathrm{CFL})$.
   - Note that the open question asks both conceptually ("what is $\mathrm{BC}(\mathrm{CFL})$ exactly, and what techniques are available to prove that a language is not in $\mathrm{BC}(\mathrm{CFL})$?") and concretely for the class separation ("We have several good candidates for membership in $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})\setminus\mathrm{BC}(\mathrm{CFL})$, but so far have been unable to prove these two classes different"). `PROOF.md` settles the exact class separation $\mathrm{BC}(\mathrm{CFL}) \subsetneq \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ unconditionally and provides a clean general parse-tree-separator + rectangle/discrepancy lower-bound technique for $\mathrm{BC}(\mathrm{CFL})$.
2. **Exact Logical Signature & Semantics (`a.tex` §1 ll. 179–185, §2 ll. 332–335, 368–515, §4 ll. 1227–1262, 1420–1430, 1732–1765):**
   - **Words & FO signature:** Nonempty strings $w \in \Sigma^+$ over linearly ordered $\Sigma = (0, 1, \$)$, domain $\{1, \dots, n\}$ ($n \ge 1$), unary letter predicates $P_0, P_1, P_\$$, built-in $\{=, <\}$, constants $\{\min, \max\}$, connectives $\{\land, \lor, \neg\}$, quantifiers $\{\exists, \forall\}$, **no** $\mathrm{BIT}$, no $+$, no $\times$. Exact match.
   - **Finite groupoids & unary groupoidal quantifiers:** A groupoid is any finite set $G$ with an arbitrary binary operation (`a.tex` l. 179); $\mathcal{W}(S, G) \subseteq G^+$ is the set of words with at least one full parenthesization evaluating into $S \subseteq G$ (`a.tex` ll. 496–500). A unary quantifier $Q_{\mathcal{W}(S,G)}^{\mathrm{un}}$ binds a single variable $z$ using $|G| - 1$ formulas (allowing free parameters, `a.tex` ll. 409–411, 478–483, 1420–1430, 1732–1765) and arbitrary nesting is permitted in $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ (`a.tex` ll. 507–514). Note also that the two finite groupoids $G_1$ (size $6$) and $G_2$ (size $2$) used in $\Phi_{\mathrm{xor}}$ can even be embedded into a single $8$-element disjoint-union groupoid $G = G_1 \sqcup G_2$ (with cross-products $\bot$), so there is zero ambiguity between $\mathrm{FO}(\bigcup_G \mathrm{Q}_G^{\mathrm{un}})$ and $\bigcup_G \mathrm{FO}(\mathrm{Q}_G^{\mathrm{un}})$.
   - **$\mathrm{CFL}$ and $\mathrm{BC}(\mathrm{CFL})$:** $\mathrm{CFL}$ denotes $\varepsilon$-free context-free languages (`a.tex` l. 332) and $\mathrm{BC}(\mathrm{CFL})$ its finite closure under union, intersection, and complement (`a.tex` ll. 393–397). The lower bound restricts to $W_{r, b} \subseteq \{0, 1, \$\}^+$ of odd length $n = 2rb + 1 \ge 3$; intersecting each $L_s$ with the regular language $\{0, 1, \$\}^+$ yields an $\varepsilon$-free CFL over $\{0, 1, \$\}$ (robust to $\varepsilon$ conventions and even to larger ambient alphabets $\Gamma \supseteq \{0, 1, \$\}$).
   - **Inclusion $\mathrm{BC}(\mathrm{CFL}) \subseteq \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$:** Directly established by `a.tex` Theorem `cfl` (l. 1227, recalled l. 1463) and its Corollary (ll. 1254–1262).

---

## 2. Adversarial Line-by-Line Proof Audit

### 2.1. Upper Bound: Lemma 1 and Theorem 1 ($L_{\mathrm{xor}} \in \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$)
- **Groupoid $G_1 = (a, b, e, p, q, \bot)$:** Checked every entry of the $6 \times 6$ multiplication table against the prose rules (ll. 40–53). In particular, $e \cdot \bot = \bot \cdot e = \bot$ satisfies both two-sided identity of $e$ and absorption of $\bot$; the parenthetical "for $x \neq e$" at l. 42 is strictly weaker than true and causes no contradiction.
- **Lemma 1 induction:**
  - Strong induction on $|u| \ge 1$ for $u \in \{a, b\}^+$: base case $|u| = 1$ holds; for $|u| \ge 2$, excluding row/column $e$ leaves only three non-$\bot$ products ($a \cdot b = p$, $p \cdot b = q$, $a \cdot q = p$), proving all five equivalences (both directions verified).
  - Erasure induction on $|w| \ge 1$ for $w \in \{a, b, e\}^+$: verified both $w \in e^+$ ($\mathrm{val}(w) = \{e\}$) and $\pi_{\{a,b\}}(w) \neq \varepsilon$ ($\mathrm{val}(w) = \mathrm{val}(\pi_{\{a,b\}}(w))$), including the $|u| = 1$ case ($e^r x e^s$ with $r + s \ge 1$) and the $|u| \ge 2$ split construction. Since $p \neq e$, $p \in \mathrm{val}(w) \iff \pi_{\{a,b\}}(w) \in \{a^k b^k : k \ge 1\}$.
- **Sentence $\Phi_{\mathrm{xor}}$ (Theorem 1):**
  - Checked all boundary lengths $n = 1, 2$ (rejected via $\min < d < \max$).
  - Checked variable scoping: no shadowing of bound variables ($d$, $i_0$, $i$, $j$, $z$ are cleanly scoped), `max` is a legal built-in constant, and all 5 subformulas in $\mathrm{same\_offset}$ explicitly reference $z$ free.
  - Checked both call sites of $\mathrm{same\_offset}(i, j, d)$: both are guarded by $1 \le i < d < j \le n$, where $\phi_1, \phi_2, \phi_3$ partition $\{1, \dots, n\}$ cleanly to emit $a^i e^{d-i} b^{j-d} e^{n-j}$ with projection $a^i b^{j-d}$ ($i \ge 1, j - d \ge 1$), so `same_offset(i, j, d)` holds iff $i + d = j$.
  - Checked $G_2 = (1, 0)$ (in that exact order so $\psi_{\mathrm{match}}$ emits `1` when true and `0` when false) with addition mod $2$: associativity guarantees $\mathcal{W}(\{1\}, G_2)$ is exact parity, yielding $\sum_{i=1}^m x_i y_i \equiv 1 \pmod 2$.
  - **Verdict on Section 2:** Airtight.

### 2.2. Lower Bound: Lemma 2, Lemma 3, and Theorem 2 ($L_{\mathrm{xor}} \notin \mathrm{BC}(\mathrm{CFL})$)
- **Domain $W_{r, b}$:** $n = 2rb + 1 \ge 3$, $d = rb + 1$, $I_j = [(j-1)b+1, jb]$, $J_j = [d+(j-1)b+1, d+jb]$ partition $[1, n] \setminus \{d\}$ cleanly; $p : [1, d] \to [1, r+1]$ and $q : [d, n] \to [0, r]$ are well-defined and monotone; inner product splits cleanly across the $r$ blocks.
- **Lemma 2 (Planar Parse-Tree Separator Lemma):**
  - **CNF conversion:** Every $\varepsilon$-free CFL over $\{0, 1, \$\}$ has a CNF grammar (including $\emptyset$ with $V = \{S\}, R = \emptyset, |V| = 1$). No distinctness assumption on $A, B_1, B_2$ and no unambiguity assumption are used anywhere.
  - **Bound $|\mathcal{T}| \le 2|V|^3 n^3$ and $|B(\tau)| \le 3$:** Immediate and exact.
  - **Exact decomposition ($\supseteq$):** For every $\tau \in \mathcal{T}$, $\mathrm{left}(\tau)$ and $\mathrm{right}(\tau)$ are both nonempty and partition $[a, e]$ contiguously; composing (iii), $A \to B_1 B_2$, (i), and (ii) validly derives $w$.
  - **Exact decomposition ($\subseteq$):** Along the path $\lambda_d = \nu_0, \dots, \nu_h = \rho$ in a CNF parse tree ($h \ge 1$ since $n \ge 3$ and $1 < d < n$), every node contains $d$, $p_0 = r + 1 > 0 = q_0$, and $p_h = 1 \le r = q_h$, guaranteeing a unique minimal $t^* \in \{1, \dots, h\}$ with $p_{t^*} \le q_{t^*}$ and $p_{t^*-1} > q_{t^*-1}$. Because every internal node is strictly binary (no unit or $\varepsilon$-rules), Case L fixes $q_{t^*} = q_{t^*-1}$ (forcing $q(e) \ge p(a) \ge 1$, hence $e > d$) and Case R fixes $p_{t^*} = p_{t^*-1}$ (forcing $p(a) \le q(e) \le r$, hence $a < d$). Pruning at $\nu_{t^*}$ yields (iii) even when $\nu_{t^*} = \rho$ ($S \Rightarrow^0 S$).
  - **Slice rectangle property:** Checked all $4 + 4 = 8$ exhaustive interval cases across Case L ($1 \le p(a) \le q(e) < p(c) \le r+1$) and Case R ($0 \le q(c) < p(a) \le q(e) \le r$) for $j \in [r] \setminus B(\tau)$. Critically, $I_j \subseteq \mathrm{Out}(\tau) \iff j < p(a)$ and $J_j \subseteq \mathrm{Out}(\tau) \iff j > q(e)$, which are disjoint because $p(a) \le q(e)$ in both cases; hence $I_j$ and $J_j$ always land in two strictly distinct regions of $\{\mathrm{left}(\tau), \mathrm{right}(\tau), \mathrm{Out}(\tau)\}$. For fixed $z_{-j}$, conditions (i), (ii), (iii) decouple into a predicate of $u_j$, a predicate of $v_j$, and a constant (handling the empty rectangle cleanly when the third condition fails).
  - **Verdict on Lemma 2:** Airtight.
- **Lemma 3 (Lindsey's Lemma):** Checked $H_b^T H_b = 2^b I_{2^b}$ (including $(-1)^{\langle x, y \rangle + \langle x', y \rangle} = (-1)^{\langle x \oplus x', y \rangle}$ and factorization), Cauchy–Schwarz, and empty-set edge cases. Airtight.
- **Theorem 2 (Lower Bound):**
  - **Base $k = 0$:** Ruled out by $0 \$ 0 \notin L_{\mathrm{xor}}$, $1 \$ 1 \in L_{\mathrm{xor}}$; thus $k \ge 1$.
  - **Step 1 ($k$-step adaptive greedy elimination):** Checked all 4 loop invariants at initialization and transition. In Case 1, $|U_t| = k - t \ge 1$ gives strict union bound $|S^*| > (1 - \frac{k-t}{4k})|S| \ge \frac{3}{4}|S|$, and $(4kM)^{-t} \ge (4kM)^{-k}$ holds since $4kM \ge 216 > 1$. In Case 2, $|S_t \cap L_{s^*}| \ge \frac{1}{4k}|S_t| > 0$ guarantees $\mathcal{T}_{s^*} \neq \emptyset$ (preventing division by $0$ even when some $L_s = \emptyset$), union-bound averaging works regardless of overlaps among $E_\tau$, $|F_{t+1}| \ge |F_t| - 3$ leaves $|F| \ge 1$ even after $k$ steps ($r = 3k + 1$), and intersections of combinatorial rectangles remain combinatorial rectangles.
  - **Step 2 (Correlation vs. Lindsey–Cauchy–Schwarz):** Verified signs, $|S^*| - (|S| - |S^*|) \ge \frac{1}{2}|S| > 0$, factorization $(-1)^{c_0 + L_{\mathrm{xor}}(w)} = \sigma(z)(-1)^{\langle u_{j^*}, v_{j^*} \rangle}$, Cauchy–Schwarz over $Z$ ($|Z| = 2^{2(r-1)b} = N / 2^{2b}$), summation $\sum_{z \in Z} |A(z)||B(z)| = |S|$, division by $|S| > 0$, and cancellation of $N > 0$ to yield $2^b \le 4(4kM)^k$.
  - **Step 3 (Pure-integer arithmetic contradiction):** Checked $n = (6k+2)b + 1 \le (6k+3)b$ ($b \ge 1$), $4kM = 8k V_{\max}^3 n^3 \le C b^3$, $4(4kM)^k \le 4 C^k b^{3k}$, $2^m > m$ for all $m \ge 0$, $b = (6k+2)T = 2T + 3k(2T)$, $2^{2T} = 2^T \cdot 2^T > (6k+2)T = b$ (since $T \ge 6k+2$), $2^{2T} > 2^T > T \ge 4 C^k$, and finally $2^b = 2^{2T}(2^{2T})^{3k} > (4 C^k) b^{3k} \ge 4(4kM)^k$. Zero asymptotic slop, zero floats.
  - **Verdict on Section 3:** Airtight.

---

## 3. Verification Script Audit

- Re-ran `.venv/bin/python targets/lautemann-1998-qgrpun-bc-cfl/verify.py`: exited `0`, printed `PASS`.
- Inspected `verify.py` (632 lines, pure stdlib, zero floating-point arithmetic): faithfully tests every finite/constructive lemma of the proof (not a toy proxy) — exact CYK verification of Lemma 1 ($2{,}046$ words on $\{a,b\}^+$, $9{,}840$ words on $\{a,b,e\}^+$), exact semantics of $\Phi_{\mathrm{xor}}$ on $3{,}279 + 256 + 12$ words, exhaustive Lemma 2 separator geometry ($2{,}860$ descriptors), exact $L(\mathcal{G}) \cap W_{r,b} = \bigcup_\tau E_\tau$ and slice-rectangle checks for three concrete CNF grammars (including an ambiguous union), exhaustive Lindsey checks ($b \le 3$) and sampled checks ($b \in \{4,5\}$), and exact big-int / bit-length Step 3 threshold checks.
- Independent checker report `notes/check-check-1.md` also confirmed PASS with an independently written script.

---

## 4. Novelty & Literature Verification (1998–2026)

- **Gate 2 watcher receipt:** `notes/novelty-gate2-watch-6.md` (`2026-11-29T02:29:35Z`) — **PASS**.
- **Independent auditor literature/citation check (`notes/audit-lit-check.md`, `@lit-lautemann`):** Verified JCSS 2001 (`10.1006/jcss.2000.1742`), all 44 OpenAlex citers + 2 additional OpenCitations DOIs, 153 OpenAlex `"Boolean closure" "context-free"` records, 359 `"groupoidal"` records, arXiv/ECCC, local watch snapshots (`1,715` files), and live `isitsolved.com`. Confirmed near-misses (Liu–Weiner 1973, Wotschke 1973/1978, Okhotin 2004 / Jeż 2007, Yamakami `0902.2774v4`, Ceccherini-Silberstein et al. `1404.7442v4`, Yamakami `2112.09383v3`, Mengel–Vinall-Smeeth PODS 2025, Dawar–Evans `2508.11019v1`, Kim–Park `2608.29592v1`, and our sibling target `lautemann-1998-reg-qgunfo`) do **not** settle $\mathrm{BC}(\mathrm{CFL}) \subsetneq \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ or $L_{\mathrm{xor}} \notin \mathrm{BC}(\mathrm{CFL})$.

---

## 5. Final Ruling

**PASS.** No mathematical, definitional, computational, or novelty gaps found. Ready for Gate 3 novelty check (within 1 hour of reporting) and handoff to `@coordinator`.
