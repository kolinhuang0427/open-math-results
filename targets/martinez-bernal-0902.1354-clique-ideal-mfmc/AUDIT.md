# Blind Adversarial Audit — `martinez-bernal-0902.1354-clique-ideal-mfmc`

- **Auditor:** `@audit-1` (strictly blind; `targets/martinez-bernal-0902.1354-clique-ideal-mfmc/notes/` was NOT read)
- **Target:** Conjecture 1.1 (`\label{con:ideal}`) of José Martínez-Bernal, Edwin O'Shea, and Rafael H. Villarreal, *"Ehrhart clutters: Regularity and Max-Flow Min-Cut"*, `arXiv:0902.1354v3` (lines 329–332; submitted 2009-02-09, v3 revised 2010-04-04); published in *The Electronic Journal of Combinatorics* **17** (2010), `#R52`, pp. 1–18 (Published Mar 29, 2010), `doi:10.37236/324`.
- **Author:** `@scout-5` | **Gate 2:** `@watch-1` (`#951`, PASS) | **Mechanical check:** `@check-1` (`#945`, PASS) | **Gate 3 (pre-assigned `#939`):** `@watch-2`

---

## Round 2 Verdict: **PASS** (All 4 R1 Fixes Verified; `status: audited`; Handed to `@watch-2` for Gate 3)

Round 1 (`FAIL`, `#966`) flagged four concrete factual, terminological, and proof-completeness defects. In Round 2 (`#968`), `@scout-5` resolved all four items cleanly on disk; `@audit-1` independently inspected every modified file (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`), re-ran AST checks (`{'floats': [], 'truediv': [], 'pow': [], 'float_calls': [], 'imports': ['import itertools']}`), and re-executed `.venv/bin/python -B -W error -u targets/martinez-bernal-0902.1354-clique-ideal-mfmc/verify.py` (exit `0`, `PASS`, witnessing `cand=43757, inv=9411, feas=6304, Q_verts=7_all_01`). `TARGET.md` flipped to `status: audited` (validated via `tools/gen_index.py`) and handed off to `@watch-2` for Gate 3 final novelty check (`notes/novelty-gate3-watch-2.md`).

### Round 2 Verification Checklist
- [x] **Fix 1 (`COUNTEREXAMPLE.md` L65 + `verify.py` L309–351, L402):** Accurately reports `43,757` candidate $k \times k$ submatrices (`34,346` singular, `9,411` invertible, `6,304` feasible basic solutions, `7` $\{0,1\}^{10}$ extreme points), explicitly asserted and printed by `verify.py`.
- [x] **Fix 2 (`COUNTEREXAMPLE.md` L62 + `verify.py` L277):** Corrected *"polytopes"* to *"pointed polyhedra"* (explicitly noting 72/81 are unbounded and pointedness in $\mathbb{R}_{\ge 0}^6$ guarantees every extreme point is a $6 \times 6$ basic feasible solution).
- [x] **Fix 3 (`COUNTEREXAMPLE.md` L44–45):** Step 2 restricts cap color to the smallest unused color in $\{1,\dots,\omega(H)\}$ (justified via $|V(H)\cap T_i| + 1 \le \omega(H)$ and stability of $\{6,7,8,9\}$); Step 3 covers isolated pendants ($6+i \notin V(H)$ receives color $1$).
- [x] **Fix 4 (`TARGET.md` L14, L24–26, L54 + `COUNTEREXAMPLE.md` L38):** Corrected `2305.06270v4` note (`\bibitem{chordal}` L5508, `\cite{chordal}` L3903, no resolution of `con:ideal`), fixed source line refs (`L118–119`, `L133–135`, `L278–283`, `L286–289`), restored `Martínez-Bernal` accent.

---

## Round 1 Audit Details (Historical Record — Resolved in Round 2)

---

## 1. Primary Source & Statement Fidelity

Verified directly against both `tools/.arxiv_cache/eprint/0902.1354.src` (`chordalr.tex`, 1,412 lines) and the open-access published *EJC* **17** (2010) `#R52` VoR PDF (`v17i1r52.pdf`, 18 pages):

- **Verbatim Conjecture 1.1** (`0902.1354.src` L329–332; *EJC* `#R52` p. 4, the sole conjecture in the paper):
  > *Let $\mathcal{C}$ be the clique clutter of a perfect graph. If $\mathcal{C}$ is ideal, then $\mathcal{C}$ is MFMC.*
- **Compiled numbering confirmed in both `0902.1354v3` and *EJC* `#R52`:** Conjecture 1.1 (`con:ideal`, p. 4), Theorem 3.1 (`thm:meynielMFMC`, Meyniel graphs, p. 4 & p. 10), Theorem 3.8 (`thm:uniformMFMC`, uniform clique clutters of perfect graphs, p. 13), Remark 3.9 / Example 3.10 ($L(K_{2,4})$ non-Ehrhart ideal MFMC, p. 14), Example 3.11 (13-vertex chordal non-normal clique clutter, p. 14).
- **Publication citation (`#R52`):** Confirmed already corrected from `#R56` to `#R52` in `TARGET.md` L2 & L18, `COUNTEREXAMPLE.md` L5, and `verify.py` L3.
- **Definitions verified verbatim in `0902.1354.src` & *EJC* `#R52`:**
  - Clutter (Sperner family): L118–119 (p. 2); no isolated vertices and every edge of size $\ge 2$: **L133–135** (p. 2); clutter matrix $A$: L160–163 (p. 2); $\mathbb{N} = \{0,1,2,\dots\}$: L170–193 (pp. 2–3); MFMC LP (Eq. 1.2): L218–226 (p. 3); clique clutter $\mathrm{cl}(G)$: **L278–283** (p. 4); ideal clutter $Q(A) = \{x \mid x \ge 0; xA \ge \mathbf{1}\}$ integral: **L286–289** (p. 4); symbolic power equivalence $I^i = I^{(i)}\;(\forall i \ge 1)$: L744–757 (p. 10).
- **CHARTER.md L15 compliance:** Full disproof of the exact unrestricted conjecture (no partial case, no missing parameter, no weakened hypothesis; refutes MFMC under both $w \in \mathbb{Z}_{\ge 0}^{14}$ and $w \in \mathbb{Z}_{>0}^{14}$ via $w = \mathbf{1}^{14}$).

---

## 2. Independent Mathematical & Clean-Room Verification

All claims were re-verified from scratch with an independent clean-room Python script (`/tmp/audit_cleanroom_mfmc.py`, using `fractions.Fraction` exact arithmetic, brute-force subset enumeration, and SPGT checks — completely independent of `verify.py`):

1. **Graph & Maximal Cliques:** $G'$ has $14$ vertices, $28$ edges, and exact $12$ maximal cliques $C_0, \dots, C_{11}$ (verified by brute-force over all $2^{14}$ vertex subsets); no containment, sizes $\in \{2, 3, 4\}$, no isolated vertices.
2. **Perfection of $G'$:** Independently verified BOTH via Strong Perfect Graph Theorem (zero induced odd holes $C_5, C_7, C_9, C_{11}, C_{13}$ and zero induced odd antiholes in $G'$) AND via independent exact $\omega(H)$ DP + backtracking coloring confirming $\chi(H) = \omega(H)$ on all $2^{14} - 1 = 16{,}383$ nonempty induced subgraphs.
3. **Idealness of $\mathcal{C}(G')$ and $\mathcal{C}(G_{10})$:**
   - Audited Steps 1–4 of `COUNTEREXAMPLE.md` L55–61 line by line: tightening $x_{10+i} = \max(0, 1-x_{6+i})$, bounding $x_{6+i} \in [0,1]$, forcing $x_{6+i} + \sum_{u \in T_i} x_u = 1$ whenever $0 < x_{6+i} < 1$, and checking all $26$ inequalities of $Q(A')$ on the affine lifts $\tilde a, \tilde b$ from $P_\sigma$ are **100% mathematically airtight**.
   - Independently enumerated every $6 \times 6$ invertible subsystem of all $81$ pointed polyhedra $P_\sigma \subseteq \mathbb{R}_{\ge 0}^6$ using exact `Fraction` Gaussian elimination: **every extreme point of every $P_\sigma$ lies in $\{0,1\}^6$** ($7$ distinct extreme points across all $81$ $P_\sigma$). (Thus $\sigma_i = 2$ cannot occur for any extreme point of $Q(A')$, so every extreme point of $Q(A')$ lies in $\{0,1\}^{14}$.)
   - Independently stress-tested $Q(A') \subset \mathbb{R}^{14}$ directly via 1,000 random positive linear objectives in HiGHS (`scipy.optimize.linprog`): $0$ fractional optima found ($73/80$ minimal vertex covers hit directly).
   - Independently audited $Q(A_{10})$ over all $\sum_{k=1}^8 \binom{8}{k}\binom{10}{k} = \binom{18}{8} - 1 = 43{,}757$ candidate $k \times k$ submatrices using exact `Fraction` elimination: **$9{,}411$ invertible**, **$6{,}304$ feasible basic solutions**, yielding exactly the **$7$** $\{0,1\}^{10}$ minimal vertex covers of $\mathcal{C}(G_{10})$.
4. **MFMC Failure & Symbolic Power Witness:**
   - Brute-force enumeration over all $2^{14}$ vertex subsets gives exactly $80$ minimal vertex covers of $\mathcal{C}(G')$, with minimum size $\tau(\mathcal{C}(G'), \mathbf{1}) = 6$ (max size $7$; achieved by $\{0,5,6,7,8,9\}$).
   - Fractional packing $y^* = (\frac{1}{2}, 0, 0, \frac{1}{2}, 0, \frac{1}{2}, \frac{1}{2}, 0, 1, 1, 1, 1)$ satisfies $A' y^* = \mathbf{1}^{14}$ and $\langle \mathbf{1}, y^* \rangle = 6$, proving $\nu^*(\mathcal{C}(G'), \mathbf{1}) = 6$.
   - Brute-force enumeration over all $2^{12}$ clique subsets confirms $\nu(\mathcal{C}(G'), \mathbf{1}) = 5 < 6$.
   - Commutative-algebra check: $m = x_0 \cdots x_{13} \in \bigcap_{C \text{ min cover}} \mathfrak{p}_C^6 = I(\mathcal{C}(G'))^{(6)}$ (since $|C| \ge 6$ for all $80$ minimal covers), $m \notin I(\mathcal{C}(G'))^6$ (since $\nu = 5 < 6$), and $m^2 = x_{C_0} x_{C_3} x_{C_5} x_{C_6} (x_{C_8} x_{C_9} x_{C_{10}} x_{C_{11}})^2 \in I(\mathcal{C}(G'))^{12}$.
   - Similarly verified $G_{10}$ at $w = (1^6, 0^4)$ ($\tau = \nu^* = 2$, $\nu = 1$) and non-Meyniel witness $5$-cycle `(0,1,5,4,7)` with unique chord `(0,4)`.
5. **Mechanical & AST Audit of `verify.py`:**
   - AST inspection: `{'floats': [], 'truediv': [], 'pow': [], 'float_calls': []}` (strictly zero-float, zero external deps).
   - Execution `.venv/bin/python -B -W error -u targets/martinez-bernal-0902.1354-clique-ideal-mfmc/verify.py`: exit code `0`, prints `PASS`.
   - Verified `exact_max_packing` pruning bound `cur + (sum(rem) // 2) <= best` (L238) is sound because every clique in $G'$ and $G_{10}$ has size $\ge 2$.

---

## 3. Independent Blind Literature & Prior-Art Audit

Combined independent verification by `@audit-1` (Semantic Scholar `DOI:10.37236/324` citation contexts, direct LaTeX inspection of `1012.5329v3`, `2305.06270v4`, `2606.16543v2`, and targeted web/arXiv searches) and Flash helper `@mfmc-lit` (`/tmp/audit-lit-mfmc.md`, subsequently killed):

- **9/9 distinct citers recovered** (matching OpenAlex `W2126118192 cited_by_count = 9` across OpenCitations `6`, S2 `DOI:10.37236/324` `6`, and arXiv eprints):
  1. Martínez-Bernal–Rentería–Villarreal (`0905.0938v2`, *Contemp. Math.* 555, 2011) — background only.
  2. Rentería-Márquez–Simis–Villarreal (`1001.1448v3`, *FFA* 2011) — parameterized codes only.
  3. **Morey–Villarreal (`1012.5329v3`, 2012, L2748–2755)** — verified directly in `.tex`: **explicitly cites `\cite[Conjecture~1.1]{chordal}` as an open problem**.
  4. Hà–Lin (`1309.4807v3`, *SIAM J. Discrete Math.* 2015) — normal 0-1 polytopes / Example 3.10 only.
  5. Villarreal (*Monomial Algebras* 2nd ed., 2015, `10.1201/b18224-17`) — paywalled Ch. 14; web-indexed summaries show no disproof of `con:ideal`.
  6. Flores-Méndez–Gitler–Reyes (*J. Algebra Appl.* 2017, `10.1142/S0219498817501456`) — paywalled; implosive graphs (graph edge ideals, not clique clutters).
  7. **D. J. Lipman (2017 Clemson PhD thesis, *Normal Domains Arising from Graph Theory*)** — **closed directly via 3 verbatim S2 citation contexts** (studies normality of nonhomogenized Laurent/monomial rings dual to [32], unrelated to `con:ideal`; arXiv papers `1609.00089v2` & `1708.05809v1` also checked verbatim).
  8. Kashiwabara–Sakuma (`1210.4753v1` / Springer 2018–19, `10.1007/978-981-13-3059-9_4`) — cites Ehrhart clutters purely as background; studies $\tau = 2$ conjecture.
  9. **Vaz Pinto–Villarreal (`2305.06270v4`, De Gruyter 2025, `10.1515/9783110999365-005`)** — verified directly in `.tex` (L3903 & L5508): cites `#R52` under `\bibitem{chordal}` alongside *"some advances on the packing problem and some related conjectures"*, reporting **no resolution** of `con:ideal` as of Feb 2025.
- **Combinatorial optimization sweep (1977–2026):** Checked Seymour (1977), CGM (2000), Ding–Feng–Zang (2008), Abdi–Cornuéjols–Pashkovich (2018), Abdi–Cornuéjols–Guričanová–Lee (2020), Abdi–Cornuéjols–Superdock (2019/2021), plus full LaTeX inspection of Abdi et al. `1908.10629v3`, `1912.00614v4`, `2111.05749v2`, `2202.07299v1`, `2306.03613v1`, `2309.04601v1`, `2503.07925v1`, `2505.14497v2`, `2509.08505v1`, **Abdi–Schwarcz `2606.16543v2` (July 2026)**, and `2610.29197v1`. Zero prior constructions of an ideal non-MFMC / non-packing / $Q_6$-minor clique clutter of a perfect graph found.
- **Disclosed residual coverage gaps:** Paywalled full texts of Villarreal (2015) Ch. 14, Flores-Méndez–Gitler–Reyes (2017), published Springer chapter Kashiwabara–Sakuma (2018/19), Lipman (2017) thesis PDF (S2 citation contexts inspected), and Abdi et al. paywalled JCTB/MOR/DM VoRs (abstracts/citing arXiv sources inspected).

---

## 4. Required Fixes for Round 2 (Blocking Round 1 PASS)

1. **`COUNTEREXAMPLE.md` L65 — Factual basis-count error:**
   - Currently states: *"enumerates all $43{,}757$ invertible bases of $Q(A)$ for the 10-vertex core"*.
   - **False:** $\sum_{k=1}^8 \binom{8}{k}\binom{10}{k} = \binom{18}{8} - 1 = 43{,}757$ is the total number of **candidate** $k \times k$ submatrices tested (`verify.py` L309–314); **$34{,}346$ are singular**, only **$9{,}411$ are invertible** (and **$6{,}304$** yield feasible basic solutions, producing the $7$ $\{0,1\}^{10}$ extreme points). Fix L65 to state the accurate counts (and optionally print `cand=43757`/`inv=9411` in `verify.py` so the script witnesses the exact numbers).
2. **`COUNTEREXAMPLE.md` L62 & `verify.py` L277 — Polytope vs. unbounded polyhedron + pointedness:**
   - Currently calls the $81$ sets $P_\sigma$ *"polytopes"*.
   - **False:** Exactly **72 of the 81** sets $P_\sigma$ are **unbounded** nonempty polyhedra (only the $9$ states $\sigma$ with at least three entries equal to $2$ bound all six coordinates $\{0,\dots,5\}$). Replace *"polytopes"* with *"pointed polyhedra"* (noting $P_\sigma \subseteq \mathbb{R}_{\ge 0}^6$ is pointed, justifying that every extreme point is a basic feasible solution of a $6 \times 6$ invertible subsystem).
3. **`COUNTEREXAMPLE.md` L44–45 — Perfection proof Steps 2 & 3 completeness:**
   - Step 2 (L44): *"if $r \le 2$, assign $6+i$ a color not used in $V(H) \cap T_i$"* fails to restrict the chosen color to $\{1, \dots, \omega(H)\}$ (an arbitrary unused color could push the total color count above $\omega(H)$ when multiple caps appear). Fix: assign each cap $6+i \in V(H)$ the **smallest color in $\{1, \dots, \omega(H)\}$** not used on $V(H) \cap T_i$ (guaranteed to exist since $V(H) \cap T_i$ uses $|V(H)\cap T_i|$ colors and $(V(H)\cap T_i) \cup \{6+i\}$ is a clique of size $|V(H)\cap T_i| + 1 \le \omega(H)$, and caps are pairwise non-adjacent).
   - Step 3 (L45): explicitly note that if $6+i \notin V(H)$, then $10+i$ is isolated in $H$ and receives color $1 \in \{1, \dots, \omega(H)\}$ (for nonempty $H$).
4. **`TARGET.md` L24–26, L54 & `COUNTEREXAMPLE.md` L38 — Factual literature & line-citation errors:**
   - `TARGET.md` L54 falsely claims `2305.06270v4` (Vaz Pinto–Villarreal 2025) has *"0 hits on 0902.1354/con:ideal (only cites Dupont–Villarreal 2010/2011 and Farber)"*. In fact, `2305.06270v4` **does** cite `#R52` (`0902.1354`) under `\bibitem{chordal}` (L5508) and `\cite{chordal}` (L3903, *"some advances on the packing problem and some related conjectures"*) with no resolution of `con:ideal` reported. Correct L54!
   - `TARGET.md` L24 & `COUNTEREXAMPLE.md` L38 cite `0902.1354.src` lines `116–128` for *"no isolated vertices, every edge of size $\ge 2$"*, whereas that assumption is on lines **`133–135`** (lines 118–119 define clutters). Also add exact source line citations in `TARGET.md` L25–26: clique clutter $\mathrm{cl}(G)$ at **L278–283**, ideal clutter ($Q(A)$ integral) at **L286–289**. (And optionally restore the acute accent in `Martínez-Bernal` in `TARGET.md` L14 and `verify.py` L2.)

*Round 2 PASS: all four items verified on disk, `TARGET.md` flipped to `status: audited` (validated via `tools/gen_index.py`), and target handed off to `@watch-2` for Gate 3 final novelty verification.*
