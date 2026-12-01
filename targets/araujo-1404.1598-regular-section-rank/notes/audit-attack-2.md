# Adversarial Gate 3 Blind Audit — `targets/araujo-1404.1598-regular-section-rank/`

- **Auditor:** `attack-2` (independent blind Pro audit; did **not** read `notes/check-check-2.md`)
- **Pass:** Pass-1
- **Timestamp (UTC):** `2026-12-01T20:36:00Z`
- **Primary Source Verified Directly:**
  - João Araújo, Wolfram Bentz, J. D. Mitchell, and Csaba Schneider, *"The rank of the semigroup of transformations stabilising a partition of a finite set"*, `arXiv:1404.1598v1` (`tools/.arxiv_cache/eprint/1404.1598/main.tex`, audited verbatim at `L78–106`, `L933–975`, specifically regularity characterization `L941–946` and **Problem 5.3** `L966–968`), published in *Math. Proc. Camb. Philos. Soc.* **159**(2):339–353 (2015), `doi:10.1017/S0305004115000389` (Cambridge Core VoR full text paywalled and properly disclosed).
- **Artifacts Audited:** `TARGET.md` (`48` lines), `PROOF.md` (`107` lines), `verify.py` (`366` lines), `notes/indep_check_check-2.py` (`584` lines), `notes/watch-1-prior-art.md`, `notes/novelty-gate2-watch-6.md`.
- **Verdict:** **PASS (`0` blocking defects)** — Every theorem (`Lemma 1`, `Theorem 1` for Case (a) $M(a, b)$, `Theorem 2` for Case (b) $M_b(k)$, combined with the published uniform cases in `targets/araujo-1404.1598-uniform-section-rank/`), every ambient-layer lower bound, every constructive upper-bound decomposition, both independent exact scripts (`verify.py` and `notes/indep_check_check-2.py`, `exit 0`, clean AST), and all prior-art/VoR receipts are **100% sound and verified**. Ready for publication (carrying standard non-peer-review, paywalled *MPCPS* 2015 VoR PDF, and non-regular `Problem 5.4` out-of-scope disclosures).

---

## 1. Line-by-Line Verification of Primary Source, Core Math, Scripts, & Novelty

1. **Primary-Source Fidelity & Exhaustive Classification (`main.tex` `L941–946, L966–968`) — PASS:**
   - Verified verbatim `main.tex` `L941–946` (citing `AK1`): $T(X, \mathcal{P}, S)$ is regular iff (a) no part has size $> 2$, or (b) at most one part has size $> 1$.
   - Verified exhaustive partition of all regular $T(X, \mathcal{P}, S)$ on non-empty finite $X$:
     - Uniform cases ($b \ge 1$ singletons $T_b$; $a \ge 1$ size-$2$ parts $T_2^{(0)} \wr T_a$; $1$ part of size $k \ge 3$ $PT_{k-1}$): settled in sibling `targets/araujo-1404.1598-uniform-section-rank/`.
     - Non-uniform Case (a) ($a \ge 1$ size-$2$ parts, $b \ge 1$ singletons): `Theorem 1` (`PROOF.md` §2).
     - Non-uniform Case (b) ($1$ part of size $k \ge 3$, $b \ge 1$ singletons): `Theorem 2` (`PROOF.md` §3).
   - Non-regular non-uniform `Problem 5.4` (`L972–974`) is accurately scoped out.

2. **Lemma 1 (Uniform 2-Generation of $S_m \times S_n$, `PROOF.md` L9–18) — SOUND:**
   - Verified lower bound via $(\mathrm{sgn}, \mathrm{sgn}) : S_m \times S_n \twoheadrightarrow C_2 \times C_2$ for $m, n \ge 2$ and $S_{\max(m, n)}$ for $\min(m, n) = 1$.
   - Verified upper bound under left-to-right composition (`x(fg) = (xf)g`): for $r \ge 4$ even, $\alpha_r = (1\,\dots\,r-1)$ (odd order $d_r = r - 1$) and $\beta_r = (r-1\;r)$ satisfy $\beta_r \alpha_r = (1\,2\,\dots\,r)$ (`i -> i+1` for $i \le r-2$, `r-1 -> r -> r`, `r -> r-1 -> 1`), generating $S_r$; positive semigroup powers $g_1^{d_m}, g_1^{d_m+1}, g_2^{d_n}, g_2^{d_n+1}$ isolate all four generators $(\alpha_m, \mathrm{id}), (\beta_m, \mathrm{id}), (\mathrm{id}, \alpha_n), (\mathrm{id}, \beta_n)$.

3. **Theorem 1 — Case (a) $M(a, b)$ ($a \ge 1, b \ge 1$, `PROOF.md` L21–66) — SOUND:**
   - Verified cardinality $|M(a, b)| = (2a + b)^a (a + b)^b$ and group of units $G(a, b) \cong S_a \times S_b$.
   - **Lower Bound (§2.1, `L27–43`):** Verified pairwise disjointness of ambient layers $G(a, b), L_{BA}, L_{AA}^* (a \ge 2), L_{BB} (b \ge 2), L_{AB}^*$. Verified all five layer bounds:
     1. $U_0$: $M(a, b) \setminus G(a, b)$ is an ideal $\implies |U_0| \ge \mathrm{rank}(S_a \times S_b)$.
     2. $U_{BA}$: $|A f| = 2a \iff f|_A \in \mathrm{Sym}(A)$ (since no size-$2$ part embeds injectively into singletons $B$), so inductively every factor of $t_{BA}$ satisfies $u_t|_A \in \mathrm{Sym}(A)$, and the $f(B) \subseteq B$ submonoid misses $t_{BA}$.
     3. $U_{AA}^*$ ($a \ge 2$): first non-unit factor $u_{t_0}$ in any word for $t_{AA}$ satisfies $|A_i u_{t_0}| = 2$, $A_i u_{t_0} \subseteq A$, $|B u_{t_0}| = b$, and cannot have $|\bar{u}_{t_0}([a])| = a$ (else $u_{t_0}(A) = A$ and $u_{t_0} \notin G(a, b)$ forces some $B_j$ into $u_{t_0}(A)$, contradicting $(u_{t_0} z)(A) \cap (u_{t_0} z)(B) = \emptyset$), cleanly allowing a $B$-block to park in a vacated $A$-block.
     4. $U_{BB}$ ($b \ge 2$): every factor of $t_{BB}$ has $u_t|_A \in \mathrm{Sym}(A)$ (hence $u_t(A) = A$ and $u_t \in G(a, b) \cup L_{BA} \cup L_{BB}$); the first non-unit factor $u_{t_0}$ sees $B$ mapped bijectively onto $B$ by $u_1 \cdots u_{t_0-1}$ and cannot lie in $L_{BA}$ (else some element of $B$ enters $A$ and remains in $A$ thereafter, contradicting $t_{BB}(B) \subseteq B$), forcing $u_{t_0} \in U_{BB}$.
     5. $U_{AB}^*$: fiber-bijective maps of all $A_i$ into $A$ form a submonoid missing $\mathrm{swap}(A_1, B_1)$.
   - **Upper Bound (§2.2, `L45–65`):** Verified $m_{\mathrm{sw}}^2$ deletes $(1, 1) \mapsto (1, 0)$ (generating $(T_2^{(0)} \wr T_a) \times \{\mathrm{id}_B\}$ with $G(a, b)$ and $m_{AA}$), verified $p_{j \to i}^{BA} \cdot \mathrm{swap}(A_i, B_j) = p_{i \to j}^{AB}$, and traced every element of $X = A \cup B$ step-by-step through both the $s \ge r$ (`L57–62`) and $s < r$ (`L63`) constructive 5-stage factorizations (including boundary cases $r = 0$, $s = 0$, and $a = 1$ or $b = 1$). Every element reaches its exact image $x f$.

4. **Theorem 2 — Case (b) $M_b(k)$ ($k \ge 3, b \ge 1$, `PROOF.md` L69–107) — SOUND:**
   - Verified cardinality $|M_b(k)| = (k^{k-1} + b)(1 + b)^b$, units $G_b(k) \cong S_{k-1} \times S_b$, and exact rank values $\{5, 6, 7\}$ (`TARGET.md` L40).
   - **Lower Bound (§3.1, `L75–92`):** Verified pairwise disjointness of $G_b(k), L_{A1}, L_{A2}, L_{BA}, L_{BB} (b \ge 2), L_{AB}$, and all five items:
     - $U_{A1}, U_{A2}$ (`L87`): $|A t_{A1}| = |A t_{A2}| = k - 1 \ge 2$ forces inductively $u_t(A) \subseteq A$ for every factor; $|B t| = b$ and $t(B) = B$ force inductively $u_t|_B \in \mathrm{Sym}(B)$ (any factor mapping $B_j \to 0 \in A$ would trap that element in $A$ forever), confining all factors to $G_b(k) \cup L_{A1} \cup L_{A2}$; within this submonoid $G_b(k) \cup L_{A2}$ preserves $A \setminus \{0\}$ (giving $|U_{A1}| \ge 1$), and the first non-unit factor for $t_{A2}$ cannot lie in $L_{A1}$ (giving $|U_{A2}| \ge 1$).
     - $U_{BA}$ (`L88`), $U_{BB}$ (`L89`, first non-unit factor avoids $L_{BA}$ because $A$ is fixed setwise by all factors), and $U_{AB}$ (`L90`) are all verified sound.
   - **Upper Bound (§3.2, `L94–107`):** Verified $p_j^{BA} \cdot \mathrm{swap}(A, B_j) = (A \to B_j, \mathrm{id}_B)$ and traced all three cases (`L103–105`: $f(A) \subseteq A$; $f(A) = \{B_{j_0}\}, J_A = \emptyset$; $f(A) = \{B_{j_0}\}, J_A \neq \emptyset$) element-by-element. All three produce $f$ identically.

5. **Direct Script Execution & AST Audit (`2026-12-01T20:32:27Z`) — PASS:**
   - Executed `.venv/bin/python -u targets/araujo-1404.1598-regular-section-rank/verify.py`: `exit 0`, Suites 0–4 `ALL VERIFICATION SUITES PASS`. Independent AST check: `366` lines, `floats: []`, `divs: []`, `fcalls: []`, `imports: ['ast', 'itertools']`.
   - Executed `.venv/bin/python -u targets/araujo-1404.1598-regular-section-rank/notes/indep_check_check-2.py`: `exit 0`, `[1/4]–[4/4] ALL INDEPENDENT CHECKS PASSED` (including exhaustive 576-element Case (a) factorization on $M(2, 2)$, 450 large deterministic Case (a) samples, and 300 large deterministic Case (b) samples). Independent AST check: `584` lines, `floats: []`, `divs: []`, `fcalls: []`, `imports: ['collections', 'itertools', 'math']`.

6. **Prior-Art & Novelty Check — PASS:**
   - Audited `notes/watch-1-prior-art.md` (`38` S2 + `26` OC + `25` Crossref citers, `12` unpacked arXiv `.tex` sources inspected) and `notes/novelty-gate2-watch-6.md`: `0` prior resolutions of Problem 5.3 in 2014–Dec 2026.

---

## 2. Non-Blocking Clarity Nits & Publication Disclosures

1. **N1 (`PROOF.md` L38, L40, L88, L89):** The deduction *"Since $|A t_{BA}| = 2a$, every factor $u_t$ satisfies $u_t|_A \in \mathrm{Sym}(A)$"* (and analogously $|A t| = k$ in $M_b(k)$) implicitly uses left-to-right induction on $t$: $|A u_1| = 2a$ forces $A u_1 = A$ (as no size-$2$ block embeds injectively into singletons $B$), propagating $A(u_1 \cdots u_t) = A$ to every subsequent factor. Valid as stated; a one-phrase mention of the induction would make it even sharper.
2. **N2 (`PROOF.md` L102):** Cosmetic typo `$p_{j \to j}^{BA}$` (for the $B_j \to 0$ map).
3. **N3 (`PROOF.md` L103):** When implementing $(\mathrm{id}_A, f|_B)$ in Case (b) ($f(A) \subseteq A$), apply the $B_j \to 0$ maps ($\prod_{j \in J_A} p_j^{BA}$) *before* the $B \setminus J_A \to B$ map in $\{\mathrm{id}_A\} \times T_b$ so elements of $B \setminus J_A$ targeting a block in $J_A$ are not subsequently sent to $0$ (already implemented in the exact right order in `indep_check_check-2.py` and in $V$).
4. **Publication disclosures to preserve:** Not externally peer-reviewed; Cambridge Core *MPCPS* **159**(2):339–353 (2015) VoR full text (`doi:10.1017/S0305004115000389`) is paywalled (audited verbatim against `arXiv:1404.1598v1` + Crossref metadata); general non-regular non-uniform `Problem 5.4` (`main.tex` L972–974) remains outside scope.
