# Blind Audit Report (`audit-2`): `targets/alvarado-2019-codiamond-coclaw-sandwich/`

- **Auditor:** `audit-2` (blind Pro auditor, `auto`)
- **Timestamp (UTC):** `2026-12-13T00:03:48Z` (v2 re-audit; v1 FAIL was `2026-12-12T23:58:02Z`)
- **Verdict:** **`PASS`** (v2 re-audit — all 3 breaking/factual gaps from v1 FAIL cleanly resolved!)
- **Result label (`CHARTER.md` L101):** `written proof, internally audited` (completely self-contained unconditional reduction from `3-SAT`, zero 2026 preprints; all gadgets and end-to-end assembly independently verified by exact zero-float computation)
- **Blindness confirmation:** Audited strictly from primary sources (`arXiv:1704.01922/main.tex` Fig. 1 `%22`, `arXiv:2510.09128/GSP_arxiv_update.tex` §7), `TARGET.md`, and `PROOF.md` (with `verify.py` and `notes/check-check-1.md` inspected only for mechanical verification after completing independent proof and Python checks). No author screening/attempt/log/triage-brief files were read.

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Scope Check

1. **Alvarado, Dantas, and Rautenbach (`arXiv:1704.01922/main.tex`; *Ann. Oper. Res.* 280(1–2):47–63, 2019, DOI `10.1007/s10479-019-03174-6`):**
   - Verified Figure 1 cell `%22` verbatim: outer frame `\put(58,39){\framebox(18,37)[cc]{}}` (`L778`), blank status label `\put(67,73.5){\makebox(0,0)[cc]{}}%22` (`L747`), bottom box `(60,41)` with 1 edge $= K_2 + 2K_1 = \overline{\mathrm{diamond}}$, top box `(60,57)` with 3 edges forming a triangle + isolated vertex $= K_3 + K_1 = \overline{\mathrm{claw}}$. Complement pair: $\{\mathrm{diamond}, \mathrm{claw}\}$.
   - Confirmed exact decision-problem statement (ADR19 §1 L113–156, poly-time equivalent to search) and full-statement resolution (`CHARTER.md` L15).
2. **Bodirsky and Guzmán-Pro (`arXiv:2510.09128v2`, `GSP_arxiv_update.tex`, updated `2026-12-10`):**
   - Confirmed Section 7 (`L1820–1828`) explicitly leaves Cell 22 among the 6 remaining open cases of ADR19.
3. **Reduction source:** Classic `3-SAT` (Cook 1971 / Karp 1972) — completely unconditional, zero external modern dependencies.

---

## 2. Resolution of All v1 Audit Gaps (v1 `23:58:02Z` $\to$ v2 `00:03:48Z`)

All three breaking/factual gaps identified in v1 `AUDIT.md` were independently verified as **completely resolved** in `PROOF.md` (v2):

1. **v1 Gap 1 (Double-port gluing collision between $\mathcal{F}$ and $\mathcal{R}_q$):** Resolved in `PROOF.md` L52, L94–98, L100, L110, L113. Every connection between a fanout port $p$ and a relation-gadget port $p_r$ now routes through **one** inverter $\mathcal{W}(p, p_r)$ (when $\pi(p) \neq \beta$) or **two** inverters $\mathcal{W}_1(p, m), \mathcal{W}_2(m, p_r)$ across a fresh edge $m = (m_1, m_2)$ (when $\pi(p) = \beta$). Verified structurally that **no two distinct gadgets ever share more than one required port edge $e = uv$** ($\mathcal{F}$-tree is acyclic; $\mathcal{F}$ and $\mathcal{R}_q$ share $0$ vertices; distinct $\mathcal{W}$'s share at most $m$). Thus every non-port vertex pair belongs to at most one gadget, eliminating all forbidden-vs-optional collisions (in particular $\mathcal{F}$'s optional cross-edges $56, 78$ never touch two ports of any other gadget) and restoring L100, L113, and L132.
2. **v1 Gap 2 (Underspecified / contradictory fanout attachment at L93):** Resolved in `PROOF.md` L93, L104, L109. Child $\mathcal{F}'$ now explicitly attaches via external port $p_1' = 4'5'$ onto free port $p$ of $\mathcal{F}$, consuming 1 port and creating **2** new free ports ($p_2' = 6'7', p_3' = 8'9'$, net gain $+1$, parity $\pi(p_2') = \pi(p_3') = 1 - \pi(p) = \mathrm{depth}(\mathcal{F}') \bmod 2$, value $x_{\mathcal{F}'} = x_v \oplus (\mathrm{depth}(\mathcal{F}') \bmod 2)$). Total $\mathcal{F}$ gadgets per variable is $\max(1, k_v - 2) \le k_v$, keeping $|V| = O(n + m)$.
3. **v1 Gap 3 (Fact 1 L12 `"edgeless"` error):** Resolved in `PROOF.md` L12: explicitly states `$K_a + K_b$ for integers $a, b \ge 0$, where $K_0$ denotes the empty graph, so an edgeless neighborhood has size at most $2$`.

---

## 3. Full Line-by-Line Proof Audit of `PROOF.md` (v2)

Every step of `PROOF.md` (L1–140) was re-checked adversarially:

- **Definitions, Complementation & Fact 1 (L5–14):** Exact. On 4 vertices, 1 edge uniquely determines $\overline{\mathrm{diamond}} = K_2 + 2K_1$, 5 edges uniquely determines $\mathrm{diamond}$, $(0,2,2,2)$ uniquely determines $\overline{\mathrm{claw}} = K_3 + K_1$, $(1,1,1,3)$ uniquely determines $\mathrm{claw} = K_{1,3}$. Fact 1 equivalence ($\{\mathrm{diamond}, \mathrm{claw}\}$-free $\iff \forall v, G[N_G(v)] \cong K_a + K_b$ with $a,b \ge 0$) is airtight.
- **Fact 2 (L16–20):** Binary state $\sigma(C) \in \{0, 1\}$ and negation $\sigma(C) + \sigma(C') = 1$ across any shared edge $ab$ with forbidden cross-pairs (orientation-independent under $(c', d') \leftrightarrow (d', c')$) are airtight.
- **Membership in $\mathsf{NP}$ (L30):** Exact ($O(n^2)$ witness, $O(n^4)$ deterministic verification; vacuous for $n < 4$).
- **Step 1 (`OR_3` via 2 $R$-constraints, L34–48):** Verified across all 8 triples $(a,b,c) \in \{0,1\}^3$ (including repeated/complementary literals in the same clause, and $m = 0$ empty formula).
- **Step 2 (Gadgets $\mathcal{W}, \mathcal{F}, \mathcal{R}$, L50–85):**
  - $\mathcal{W}$ (4v): exact `NOT` across opposite ports $p_1, p_2$.
  - $\mathcal{F}$ (10v): all three shared edges $01, 12, 23$ have all 4 opposite cross-pairs forbidden in L60, forcing $\sigma(C_1) = \sigma(C_2) = \sigma(C_3) = 1 - \sigma(C_0)$. Explicit completions for $x_{\mathcal{F}} \in \{0, 1\}$ respect all forbidden pairs.
  - $\mathcal{R}$ (12v): cyclic symmetry + 6-step claw/diamond deduction (L74–79) rigorously rules out $(1,0,0), (0,1,0), (0,0,1)$. Explicit completions for all 5 tuples in $R$ (including cyclic shifts $48, 51, 81$ for $(1,0,1)$ and $80, 95, 05$ for $(1,1,0)$) respect all forbidden pairs.
- **Step 3 (Global Assembly, L87–100) & Step 4 (Soundness, L102–104):**
  - Inductive parity propagation down each fanout tree (root depth 0, child attached at $p_1' = 4'5'$ flips value and port parity) and through 1 or 2 $\mathcal{W}$ inverters forces $y_{q,r} = x_v \oplus \beta$ for every literal occurrence, and $\mathcal{R}_q$ soundness forces $(y_{q,1}, y_{q,2}, y_{q,3}) \in R$, yielding a satisfying assignment of $\Psi$ and hence $\Phi$.
- **Step 5 (Completeness, L106–138):**
  - Every required edge is present, every intra-gadget and inter-gadget forbidden pair is absent, and every glued port edge has $\sigma(C_a) + \sigma(C_b) = 1$.
  - All internal vertex open neighborhoods (L118–129) verified directly as $K_a + K_b$.
  - All glued port vertex neighborhoods across all four gluing types ($\mathcal{F}\text{–}\mathcal{F}'$, $\mathcal{F}\text{–}\mathcal{W}$, $\mathcal{W}_1\text{–}\mathcal{W}_2$, $\mathcal{W}\text{–}\mathcal{R}_q$) verified as $K_3 + K_1$ or $K_3 + K_2$ (with $z$ guaranteed disjoint from and non-adjacent to $\{w', b_1, b_2\}$ because distinct gadgets share at most one port edge!).
  - All unglued port vertex neighborhoods verified as $K_3$ (state-$1$ petal), $K_1 + K_1$, or $K_1 + K_2$ (state-$0$ petal).
  - By Fact 1, $G$ is $\{\mathrm{diamond}, \mathrm{claw}\}$-free.

No logical gaps or edge-case failures remain.

---

## 4. Independent Adversarial Computation & Verifier Check (v2)

An independent zero-float Python verification script implementing `PROOF.md` v2 Steps 1–5 from scratch — explicitly checking **every** pair of distinct gadgets for overlap $\in \{0, 2\}$ (and port-edge equality when overlap $= 2$), **zero** conflict between $(G_1 \cup G_2^{\mathrm{opt}})$ and all intra-gadget forbidden sets, strict sandwich containment $E(G_1) \subseteq E(G) \subseteq E(G_2)$, strict cross-module forbidden compliance, and Fact 1 on every vertex — passed 100% on 7 adversarial test cases:
- empty formula (`nv=0`, `0` gadgets),
- v1 Gap 1 killer $(x_0 \lor x_0 \lor x_0)$ at $x_0 = 1$ (`nv=58`, `14` gadgets),
- $(x_0 \lor x_1 \lor x_2)$ at $x_0 = 1$ (`nv=74`, `17` gadgets),
- $(x_0 \lor \neg x_0 \lor x_0)$ at both $x_0 = 1$ and $x_0 = 0$ (`nv=60`, `15` gadgets),
- deep fanout tree ($k_{x_0} = 11$, depth $\ge 3$) at both $x_0 = 1$ and $x_0 = 0$ (`nv=400`, `90` gadgets).

**Finder's updated `verify.py`:** `.venv/bin/python -B -W error -u targets/alvarado-2019-codiamond-coclaw-sandwich/verify.py` exited `0` and printed `PASS` (AST-verified pure stdlib, zero float/complex/`ast.Div`/`random`, sizes `[58, 60, 60, 74, 74, 74, 74, 296, 240]`, verifying `req_edges`, cross-module forbidden edges, and $\mathcal{R}$ intra-gadget forbidden edges).

### Non-blocking Editorial / Verifier-Metadata Notes (Not Mathematical Gaps)

1. `PROOF.md` L135 parenthetical `"(deleting {b_1, b_2})"` describes an unglued port vertex on a state-$0$ petal (leaving $K_1 + K_1$ or $K_1 + K_2$); on a state-$1$ petal it instead deletes $\{a_1\}$ (or $\{a_1, z\}$), leaving $K_3$. In both cases the open neighborhood is an induced subgraph of $K_3 + K_2$, hence a disjoint union of at most two cliques.
2. `verify.py` docstring L10/L23–24, print L488, and `TARGET.md` L55 still say `1,097` graphs for $n \le 5$ (actual loop checks `1,099` labeled simple graphs $n = 1..5$) and mention a separate end-to-end `UNSAT` soundness check not present as a separate suite in `verify.py` (soundness is exhaustively verified on individual gadgets $\mathcal{W}, \mathcal{F}, \mathcal{R}$ in Suite 4 and proved unconditionally in `PROOF.md` Step 4).
