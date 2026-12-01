# Gate 3 Blind Pro Adversarial Audit (`audit-1`) — `targets/arpe-tr06-045-min-d-ac-mu2/`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Date:** `2026-11-30`
- **Target:** `targets/arpe-tr06-045-min-d-ac-mu2/` (20-year-old open problem from Jan Arpe & Bodo Manthey, *"Approximability of Minimum AND-Circuits"*, `ECCC TR06-045 Rev. 1`, May 20, 2006, pp. 2, 17, 19; *SWAT 2006*; *Algorithmica* **53**(3):337–357, 2009)
- **Verdict:** **PASS** (`0` blocking defects; `3` minor non-blocking exposition/polish nits + `1` paywalled VoR disclosure to carry into `RESULTS.md`)

---

## 1. Blind Audit Methodology

I independently downloaded and inspected the full 21-page primary source PDF (`DagSemProc.06111.4.pdf`, identical 21-page preprint linked by Jan Arpe as the *Algorithmica* 2009 preprint and matching `ECCC TR06-045 Rev. 1`), read `TARGET.md`, `PROOF.md`, `verify.py`, `notes/watch-4-prior-art.md`, and `notes/novelty-gate2-watch-6.md`, and completed a full line-by-line adversarial proof audit **before** reading `notes/check-check-1.md` and `notes/indep_check_check-1.py`. Afterward, I read both `check-1` artifacts, executed both `verify.py` and `notes/indep_check_check-1.py` directly, ran an independent external AST purity audit on both scripts, and ran extra adversarial tests (edgeless $n=1, m=0$ instance and non-strict Procedure `Reduce` gate-elimination trace for $d=6$).

---

## 2. Primary-Source & Prior-Art Verification (`DagSemProc 06111.4` / `ECCC TR06-045 Rev. 1`)

Verified verbatim against the 21-page PDF:

- **Definitions (Sections 2.1–2.2, pp. 3–4):** Exact match on monomials $M_i \subseteq X$, fan-in-2 AND-circuits $\mathcal{C}$ with $\operatorname{size}(\mathcal{C}) = |G^*(\mathcal{C})|$, $\operatorname{val}(g) = \operatorname{val}(g_1) \cup \operatorname{val}(g_2)$, $\operatorname{freq}_{\mathcal{M}}(g)$ and Eq. `(1)` (p. 3), $\operatorname{mult}(\mathcal{M}) = \max_{|S| \ge 2} \operatorname{mult}_{\mathcal{M}}(S)$ (p. 4), $\text{Min-}d\text{-AC}$, $\text{Min-E}d\text{-AC}$, and $\text{Min-}3\text{-VC}$.
- **Verbatim open-problem quotes:** Verified word-for-word on **p. 2** (Section 1), **p. 17** (Section 6.2), and **p. 19** (Section 6.4).
- **Cited results from TR06-045:** Verified `Theorem 3.5` (Chlebík–Chlebíková $\text{Min-}3\text{-VC}$ threshold $\frac{494}{564}$ vs $\frac{499}{564}$, p. 6), `Lemma 4.5` / `Match` optimality for `Min-3-AC` with $\mu \le 2$ (pp. 9–10), Procedure `Reduce` (`Fig. 9`, pp. 14–16), `Lemma 6.1` (non-strictness needed at $d \ge 5$, p. 17), and `Theorems 6.3–6.4` ($\mathsf{APX}$ membership, pp. 17–18).
- **Prior art:** `notes/watch-4-prior-art.md` and `notes/novelty-gate2-watch-6.md` confirm all 2006–Nov 2026 citers (`Friedman 2007`, `Morizumi 2011`, `Uchizawa et al. 2013`), author follow-ups, and OR/ensemble-circuit literature (`SAT 2012`, `arXiv:1304.0513`, `arXiv:1509.07588`, `Ikenaga–Yamaguchi 2022`) leave `Min-d-AC` / `Min-Ed-AC` for $d \ge 4, \mu = 2$ open.

---

## 3. Line-by-Line Mathematical Audit (`PROOF.md`, `L1–154`)

### Lemma 1 (`L13–45`): Strictness & Shared-Pair Packing Equivalence for $\text{Min-E4-AC}$ ($|M_i \cap M_j| \le 2, \operatorname{mult} \le 2$)

- **Minimality & strictification (`L22–27`):** Removing useless gates, singleton/identity gates, and duplicate-value gates strictly decreases size while preserving DAG acyclicity. For any non-strict gate $g = g_1 \wedge g_2$ with $2 \le |\operatorname{val}(g)| \le 4$ and $1 \le |\operatorname{val}(g_i)| < |\operatorname{val}(g)|$: $|\operatorname{val}(g)| = 2$ is impossible; $|\operatorname{val}(g)| = 3$ forces some $|\operatorname{val}(g_1)| = 2$; $|\operatorname{val}(g)| = 4$ forces $|\operatorname{val}(g_1)| + |\operatorname{val}(g_2)| \ge 5$, so some $|\operatorname{val}(g_1)| = 3$. Replacing $(g_2, g)$ by $(g_z, g)$ for $\{z\} = \operatorname{val}(g) \setminus \operatorname{val}(g_1)$ preserves all gate values, acyclicity, and size, eliminating all non-strict gates.
- **Counting & validity (`L29–44`):** Strictness forces disjoint subcircuits $G^*(\mathcal{C}_{h_1}) \cap G^*(\mathcal{C}_{h_2}) = \emptyset$ and $\operatorname{size}(\mathcal{C}_M) = |M| - 1 = 3$. By $|M_i \cap M_j| \le 2$, every gate of size $3$ or $4$ has $\operatorname{freq}_{\mathcal{M}}(g) = 1$, and every gate of size $2$ has $\operatorname{freq}_{\mathcal{M}}(g) \le 2$. Crucially, for $P \in \mathcal{S}$ ($\operatorname{freq}_{\mathcal{M}}(g_P) = 2 = \operatorname{mult}_{\mathcal{M}}(P)$), **both** monomials containing $P$ must satisfy $g_P \in G^*(\mathcal{C}_M)$, so for any $M$ containing distinct $P_1, P_2 \in \mathcal{S}$, the lowest common descendant $h = h_1 \wedge h_2 \in G^*(\mathcal{C}_M)$ forces $P_1 \cap P_2 \subseteq \operatorname{val}(h_1) \cap \operatorname{val}(h_2) = \emptyset$. Converse explicitly builds $3k - |\mathcal{S}|$ gates. **Airtight.**

### Construction of $\mathcal{M}_G$ & Lemma 2 (`L48–84`): Multiplicity & Pairwise Intersection

Checked every pair of monomials across $V_u$, $V_v$ ($u \ne v$), $G_{e,r}$, and $G_{e',r'}$:
- Each $V_u$ contributes $5$ cycle monomials $M_{u,0..4}$ and $4$ dummy monomials $D_{u,0..3}$, with $6$ edge ports $P_{u,0..5}$ whose anchors $\{b_{u,4}, b_{u,0}, b_{u,1}, b_{u,2}, a_{u,3}, b_{u,3}\}$ are pairwise distinct.
- Verified $P_{u,4} = \{a_{u,3}, a_{u,4}\}$ occurs in NO dummy $D_{u,0..3}$, every $P_{u,s}$ occurs in a unique $M_{u,i}$, and distinct slots at the same vertex overlap in at most $1$ variable.
- Checked cross-gadget overlaps $E_{e,r,a} \cap E_{e',r',b}$ for $(e, r) \ne (e', r')$: distinct slot allocation bounds $|E_{e,r,0/1} \cap E_{e',r',0/1}| \le 1$; distinct anchors prevent $\{\alpha, \beta\}$ collisions between $E_{e,1,2}$ and $E_{e,2,2}$ even on the same edge $e = \{u, v\}$.
- Exact count $k = 9n + 6m$, $|M \cap M'| \le 2$, $\operatorname{mult}(\mathcal{M}_G) = 2$ (for $n \ge 1$), and exact characterization of $\mathcal{P}_{\text{sh}}(\mathcal{M}_G)$. **Airtight.**

### Lemma 3 (`L86–122`): Vertex-Gadget Dominance & Exact Equivalence

- **Upper bound on $\operatorname{opt}$ (`L92–97`):** From a minimum vertex cover $C$, taking $T_{u,0..4}$ ($u \notin C$), $Q_{u,0..3}$ ($u \in C$; disjoint from $P_{u,0..3}$ in $M_{u,0..3}$, while $P_{u,4} \cap P_{u,5} = \emptyset$ in $M_{u,4}$), and `{covered port, opposite internal pair}` per $(e, r)$ yields a valid $\mathcal{S}$ of size $5(n - |C|) + 4|C| + 4m = 5n + 4m - \tau(G)$.
- **Lower bound on $\operatorname{opt}$ (`L99–121`):**
  - Edge gadget $G_{e,r}$: $g_{e,r} \le 1$, $x_{e,r} + \mathbf{1}[A_{e,r}] \le 1$, $y_{e,r} + \mathbf{1}[B_{e,r}] \le 1 \implies c_{e,r} \le 1$ for $e \in U(C)$ and $c_{e,r} \le 2$ otherwise.
  - Vertex gadget $V_u$: $t_u = 5 \implies u \notin C, |\mathcal{S}_u^{\text{int}}| = 5$; $t_u = 0 \implies |\mathcal{S}_u^{\text{int}}| \le 4$; $1 \le t_u \le 4 \implies$ chosen $T_{u,*}$ decompose into $c \ge 1$ vertex-disjoint maximal paths in $C_5$ touching $\sum (L_j + 1) = t_u + c$ cycle monomials, hence $\ge t_u + c - 1$ of $\{M_{u,0..3}\}$, blocking $\ge t_u + c - 1$ dummies and yielding $|\mathcal{S}_u^{\text{int}}| \le t_u + 4 - (t_u + c - 1) = 5 - c \le 4$.
  - Summing gives $|\mathcal{S}| \le 5n + 4m - (|C| + 2|U(C)|) \le 5n + 4m - \tau(G)$, hence $\operatorname{opt}_{\text{Min-AC}}(\mathcal{M}_G) = 3(9n+6m) - (5n + 4m - \tau(G)) = 22n + 14m + \tau(G)$. **Airtight.**

### Lemma 4 (`L128–139`): Degree-$d$ Padding Invariance for $d \ge 5$ (Non-Strict Circuits)

Adversarially audited against non-strict circuits (which can beat strict circuits for $d \ge 5$ per `Lemma 6.1` of TR06-045):
- Maintaining the explicit invariant at `L135` (no useless, identity, or duplicate-input gates) before eliminating each private variable $p \in P_i$: since $p \in M_i^{\text{cur}}$ and $|M_i^{\text{cur}}| \ge 4 > 1$, $g_p$ must have at least one successor $g = g_p \wedge g'$. By absence of identity gates, $p \notin \operatorname{val}(g')$, so $g'$ is NOT a descendant of $g_p$ and is unaffected by deleting all successors of $g_p$.
- By topological induction, redirecting $(g, g'') \mapsto (g', g'')$ and deleting all successors of $g_p$ preserves acyclicity, computes $\operatorname{val}^{\text{old}}(u) \setminus \{p\}$ at every surviving gate $u$ (and at $g'$ for every deleted gate $g$), preserves all remaining target monomials minus $\{p\}$, and deletes $\ge 1$ gate per private variable. (Even in adversarial non-strict circuits such as $h = g_q \wedge g_p, g'' = g_p \wedge g_x, h'' = h \wedge g''$, cleaning up the newly formed identity gate $h''$ after deleting $q$ saves an extra gate and keeps the invariant intact.)
- Total: $\operatorname{opt}_{\text{Min-AC}}(\mathcal{M}_G^{(d)}) = \operatorname{opt}_{\text{Min-AC}}(\mathcal{M}_G) + (d-4)k = (22 + 9(d-4))n + (14 + 6(d-4))m + \tau(G)$. **Airtight.**

### Main Theorem (`L143–154`): $\mathsf{NP}$-Completeness & $\mathsf{APX}$-Completeness

- Membership in $\mathsf{NP}$ and $\mathsf{APX}$ (via `Theorems 6.3–6.4` of TR06-045) holds cleanly.
- Verified the gap-reduction algebra uniformly over all $m = \alpha n$ with $0 \le \alpha \le \frac{3}{2}$: since $\rho > 1$ makes $(1 - \rho)c(\alpha) \ge (1 - \rho)c(3/2)$ where $c(3/2) = (22 + 9(d-4)) + \frac{3}{2}(14 + 6(d-4)) = 43 + 18(d-4)$, any polynomial-time $\rho$-approximation with $\rho < 1 + \frac{5}{564(43+18(d-4))+494}$ distinguishes Chlebík–Chlebíková's $\text{Min-}3\text{-VC}$ gap for sufficiently small $\epsilon > 0$. At $d = 4$: $564 \cdot 43 + 494 = 24746$, giving $\frac{24751}{24746} > 1.000202$. **Airtight.**

---

## 4. Direct Execution, AST Purity & Extra Adversarial Tests

Executed directly via `.venv/bin/python -u -B`:

1. **`targets/arpe-tr06-045-min-d-ac-mu2/verify.py` (`415` lines):**
   - `exit 0`, `Suite 1 PASS (1984 mixed vertex-gadget states + 16 edge-gadget states)`, `Suite 2 PASS` (`7` exact branch-and-bound graphs `K2..K4`, `4` cubic witnesses `K33..Petersen`, `6` padded `d=5,6` witnesses), `Suite 3 PASS` (`d=4,5,6,10` exact `Fraction` ratios), `ALL SUITES PASS`.
   - Independent AST audit: `floats=[]`, `truedivs=[]`, `floordivs=[]`, `float_calls=[]`, `rands=[]`.
2. **`targets/arpe-tr06-045-min-d-ac-mu2/notes/indep_check_check-1.py` (`517` lines):**
   - `exit 0`, `[1/4]` (`1475` valid vertex / `8` valid edge configs), `[2/4]` (`8` exact graphs $n \le 5$), `[3/4]` (`36` explicit DAG witnesses `d=4..6`), `[4/4]` (`d=4..20` exact integer APX arithmetic), `ALL CHECKS PASSED`.
   - Independent AST audit: `floats=[]`, `truedivs=[]`, `floordivs=[]`, `float_calls=[]`, `rands=[]`.
3. **Extra adversarial tests (`audit-1`):**
   - Tested `n=1, m=0` edgeless graph ($\tau = 0, k = 9, \operatorname{opt} = 22$, exact witness DAG verified) and explicitly simulated Procedure `Reduce` + identity cleanup on the adversarial non-strict $d=6$ circuit ($h = p_0 \wedge p_1, g_1 = p_1 \wedge x_0, h_2 = h \wedge g_1, \dots$): `ADVERSARIAL EDGE + NON-STRICT REDUCE PASS (orig=6, final=3, deleted=1+1)` (`exit 0`).

---

## 5. Non-Blocking Polish Nits & Disclosures

Zero blocking defects. Three minor optional exposition nits and one mandatory catalog disclosure:

1. **Explicit $L$-reduction parameters (`PROOF.md` `L149–154`, matching `TARGET.md` `L39`):** Section 4 proves explicit Chlebík–Chlebíková inapproximability; adding 2 sentences noting that deleting isolated vertices from $\text{Min-}3\text{-VC}$ gives $m \ge n/2$ and $\tau(G) \ge m/3 \ge n/6$, so Lemmas 1, 3, and 4 yield an explicit polynomial-time $L$-reduction with $\alpha = 6(44 + 18(d-4))$ and $\beta = 1$ (recovering $|C'| - \tau(G) \le \operatorname{size}(\mathcal{C}) - \operatorname{opt}(\mathcal{M}_G^{(d)})$ constructively), makes formal $\mathsf{APX}$-completeness under Ausiello et al.'s strict definition 100% explicit.
2. **One-phrase sharpening in Lemma 1 (`PROOF.md` `L37`):** Explicitly note that $P_i \in \mathcal{S}$ and $P_i \subseteq M$ imply $g_{P_i} \in G^*(\mathcal{C}_M)$ because $\operatorname{freq}_{\mathcal{M}}(g_{P_i}) = 2 = \operatorname{mult}_{\mathcal{M}}(P_i)$.
3. **Cosmetic simplification (`TARGET.md` `L40`):** `22 + 21` can be simplified to `43` to match `PROOF.md` `L147`.
4. **Paywalled Springer/Elsevier/CRPIT VoR disclosure (for `RESULTS.md`):** Carry forward `watch-4`'s disclosure that publisher PDFs of *SWAT 2006* (`10.1007/11785293_28`), *Algorithmica* **53**(3):337–357 (`10.1007/s00453-007-9039-0`), *IPL* **111**(5) (`10.1016/j.ipl.2010.11.019`), and *CATS 2013* (*CRPIT* 141) were behind paywalls; full verbatim verification used the 21-page `ECCC TR06-045 Rev. 1` and `DagSemProc 06111.4` PDFs (the latter linked directly by Jan Arpe as his *Algorithmica* 2009 preprint), publisher metadata/abstracts, and open-access follow-ups.

---

## Final Verdict

**PASS.** The settlement of Arpe–Manthey's 20-year-old open problem (`Min-d-AC` and `Min-Ed-AC` with multiplicity $\mu = 2$ for every fixed $d \ge 4$) is mathematically rigorous, faithful to the primary source, novel, and verified by independent zero-float test suites.
