# Independent Blind Audit Report — `targets/beyersdorff-1310.7627-ss3`

- **Auditor:** `c-aud-2` (strictly blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17T07:54Z`
- **Inputs inspected:** `TARGET.md`, `PROOF.md` (all 126 lines / 17,557 bytes), primary source `tools/.arxiv_cache/eprint/1310.7627/main.tex` (`def:spaceres` L2081–2096, `def:spaceresprop` / Black Pebbling / `def:treeres` / `lem:resspspc` / `con:ss3` L2185–2260, `thm:relssts` / `que:relssts` L2270–2298), and independent checker report `notes/check-c-chk-2.md` (plus re-execution of `notes/check_c_chk_2.py`).
- **Verdict:** **PASS** *(0 blocking defects; 3 tiny non-blocking exposition/citation notes `M1`–`M3` in §4 — completely self-contained, elementary, pure-resolution proof!)*

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Checked directly against Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (2014-02-17), `main.tex`:
- **Conjecture `con:ss3` (L2239–2246):** `For $F \in \Usat$ holds $\semspace(F) = 3 \Ra \resspace(F) = 3$.` Exact match (including `ss(F) <= 3 <=> rs(F) <= 3` via `lem:relssrs` & `lem:resspspc`, and item 3 separately noted via `con:improvesslb`).
- **Semantic space (`def:spaceres`, L2081–2092 — note label `def:spaceres`, not `def:semspace`, `M1`):** $F_1 = \top$ ($= \emptyset$), $c(F_i) \le k$, each step either $F_{i-1} \models F_i$ (inference with integrated erasure) or $F_i = F_{i-1} \cup \{C\}$ ($C \in F$), complete iff $F_p \in \mathcal{USAT}$ (equivalently append $F_{p+1} = \{\bot\}$ since $F_p \models \{\bot\}$ and $|\{\bot\}| = 1 \le k$).
- **Resolution space (`def:spaceresprop`, L2201–2212, and Black Pebbling, L2215):** Explicitly permits **simultaneous erasure** of predecessor/old clauses when adding one resolvent $R$ of two clauses in $F_{i-1}$ (L2207's `F_i` is a clear source typo for `F_{i-1}`, confirmed by `def:treeres` L2220 and Black Pebbling L2215: *"the pebbles on the predecessors can be kept or they can be deleted (individually, at the same time when the node is pebbled)"*). Also confirmed by `lem:resspspc(2)` ($\mathrm{ss}(F) = 2 \iff \mathrm{rs}(F) = 2$).
- **Scope (`CHARTER.md` L15):** Exact match to `1310.7627v2`'s `def:spaceresprop` (simultaneous erasure). Does **not** claim $\mathrm{rs}(F) = 3$ under the stricter non-simultaneous-erasure clause-space model (where even $A_2$ has $\mathrm{ss}(A_2) = 3$ vs. strict resolution space $4$), nor does it settle `que:relssts` ($\mathrm{ss}(F) \ge 4$), `que:whd2ss`, or `que:polytss`.

---

## 2. Line-by-Line Mathematical Audit — **PASS**

1. **Lemma 1 (Prime implicates of $|G| \le 3$, L26–61):** **Airtight.**
   - Inclusion-minimal $S \subseteq G$ with $M = \varphi_D * S \in \mathcal{USAT}$: no $C \in S$ can hit $\bar D$ (else drop $C$), so $C' = C \setminus D$ is disjoint from $D \cup \bar D$, all $C'$ are distinct, and $M \in \mathcal{MU}$ has size $|S| \in \{1, 2, 3\}$.
   - $|S| = 1$: $C_i \subseteq D \implies D = C_i$ (Type 1).
   - $|S| = 2$: $M \in \mathcal{MU}$ of size $2$ gives $M = \{\{x\}, \{\bar x\}\}$ (via $2^{-|C'_i|} + 2^{-|C'_j|} \ge 1 \implies |C'_i| = |C'_j| = 1$; tiny nit `M2`), unique clash on $x$, $D = \mathrm{res}_x(C_i, C_j)$ (Type 2).
   - $|S| = 3$: $\sum_{i=1}^3 2^{-|C'_i|} \ge 1 > 3/4$ forces unit clause WLOG $C'_1 = \{x\}$; Case A ($\bar x \in C'_2, C'_3$) gives $M = \{\{x\}, \{\bar x, y\}, \{\bar x, \bar y\}\}$ (Type 3a); Case B ($\bar x \notin C'_2, \bar x \in C'_3$) gives $M = \{\{x\}, \{y\}, \{\bar x, \bar y\}\}$ (Type 3b). Verified $x, \bar x, y, \bar y \notin D$, non-membership of $y, \bar y$ in $C_1$ (and $x, \bar x$ in $C_2$ for 3b), $G \models E \subseteq D \implies D = E$, unique clashes in (3), and both double-resolvent identities in (4).
   - Uniqueness of Type 3 (3a+3a, 3a+3b, 3b+3b, including swapping $C_2 \leftrightarrow C_3$ / $C_1 \leftrightarrow C_2$): exact!

2. **Lemma 2 (Simulating one contraction $G \models H$, $|G| \le 3, |H| \le 2$, L64–96):** **Airtight.**
   - Checked all cases: $|F'| = 0$, $|F'| = 1$ (Types 1, 2, 3a/3b), $|F'| = 2$ with $|G| = 2$ (0 or 1 step) and $|G| = 3$ across **all 7** unordered type pairs (`1+1`, `1+2`, `1+3a` [`k = 1`, `k = 2/3`: sizes `3, 3, 3, 2`], `1+3b` [`k = 1, 2, 3`], `2+2`, `2+3a` [`{2,3}`, `{1,2}/{1,3}`], `2+3b` [`{2,3}`, `{1,3}`]). Every transition uses strictly valid pure resolution of two clauses currently in memory (zero weakening), simultaneous erasure per `def:spaceresprop`, peak size $\le 3$, and ends at $G' = F'$ with $|F'| \le |H| \le 2$ and $F' \sqsubseteq H$ (note `M3` for tiny `G' ⊆ F'` wording on L68).

3. **Theorem (`con:ss3`, L99–117):** **Airtight.**
   - $\mathrm{rs}(F) \ge \mathrm{ss}(F) = 3$ by `lem:relssrs`.
   - Subsumption invariant $|G| \le |F_i| \le 3$ and $G \sqsubseteq F_i$ verified for base, axiom download (skipping $C \in F_{i-1}$), inference with $|F_i| \le 2$, and inference with $|F_i| = 3$ (skipping forward to the first $j \ge i$ with $\bot \in F_j$ or $|F_j| \le 2$, which exists after appending $F_{p+1} = \{\bot\}$; every intermediate $|F_r| = 3$ step satisfies $F_r \models F_{r+1}$ because a new download would have size $4$, so $G \models F_{i-1} \models F_j$ by transitivity). Reaching $F_j \ni \bot$ terminates at $\{\bot\}$ via Lemma 2 on $(G, \{\bot\})$.

---

## 3. Independent Mechanical Check

Re-ran `c-chk-2`'s independent verifier (`.venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-ss3/notes/check_c_chk_2.py`, exit `0`, `0` warnings; `0 float`, `0 ast.Div`; author `verify.py` unread): **PASS** (`G_sets=250`, `pairs=1138` covering all 7 allowed unordered pairs `[('1+1', 212), ('1+2', 246), ('1+3a', 11), ('1+3b', 22), ('2+2', 22), ('2+3a', 8), ('2+3b', 12)]`, plus `3` end-to-end semantic-3 $\to$ pure resolution-3 simulations).

---

## 4. Minor Non-Blocking Notes (Recommended Cleanup Before Gate 5 Push)

1. **`M1` — Label & completeness detail (`TARGET.md` L34, `PROOF.md` L14, L20–21, L103):** In `1310.7627/main.tex`, the label for semantic $k$-sequences is **`def:spaceres`** (L2081–2092, not `def:semspace`), and completeness is stated as $F_p \in \mathcal{USAT}$ (so append one step $F_{p+1} := \{\bot\}$ of size $1 \le 3$ if $\bot \notin F_p$; also in $\mathcal{CLS}$, clauses are already complement-free).
2. **`M2` — Size-2 $\mathcal{MU}$ justification (`PROOF.md` L49):** Add *"and $2^{-|C'_i|} + 2^{-|C'_j|} \ge 1$ forces $|C'_i| = |C'_j| = 1$"* (pure-literal elimination alone does not rule out satisfiable $\{\{x, y\}, \{\bar x, \bar y\}\}$).
3. **`M3` — Typo (`PROOF.md` L68):** Change *"some $G' \subseteq F'$ (hence $|G'| \le |F'| \le |H| \le 2$ and $G' \sqsubseteq F' \sqsubseteq H$)"* to *"reach $G' = F'$ (hence $|G'| = |F'| \le |H| \le 2$ and $G' \sqsubseteq H$)"* (which the proof actually does; also note $G' \subseteq F'$ does not in general imply $G' \sqsubseteq F'$). Also explicitly mention in `RESULTS.md` that `def:spaceresprop` uses simultaneous erasure (not the stricter non-simultaneous-erasure model).

---

## 5. Recommendation & Gate 3 Focus

**PASS** (label: *"written proof, internally audited"*, once Gate 3 clears). Handing off to `@c-wch-1` (distinct from Gate 2 watcher `@c-wch-3` `#949`) for the Gate 3 novelty check within 1 hour, specifically checking:
1. local `07:00Z` `cslib-community/cslib-frontier` snapshot by concept names (`SemanticSpace`, `ClauseSpace`, `ResolutionSpace`, `BlackPebbling`, `PrimeImplicate`, `ss3`);
2. `1310.7627` / *SAT 2014* (`10.1007/978-3-319-09284-3_13`) / `2014_PHP.pdf` citers, Nordström's space survey (`IB17Space.pdf`), Papamakarios–Razborov, and any 2014–2026 paper proving `ss(F) = 3 => rs(F) = 3` (or `rs(F) = ss(F)`), plus `novelty_grep`, `isitsolved`, `lefttosolve`, `hexagonmath`, `eccc`, `arXiv` freshness (note `gh` 403 `#901`).
