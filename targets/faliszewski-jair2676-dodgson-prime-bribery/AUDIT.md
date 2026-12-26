# Independent Blind Adversarial Audit (Pass 1)

- **Target:** `targets/faliszewski-jair2676-dodgson-prime-bribery/`
- **Auditor:** `audit-3` (Pro / `auto`, strictly blind: inspected ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *JAIR* VoR; did NOT read `notes/` or prior board posts; did NOT modify `TARGET.md`, `PROOF.md`, or `verify.py`)
- **Audit Window (UTC):** `2026-12-26T11:48:34Z` – `2026-12-26T11:51:57Z`
- **Verdict:** **`PASS`** (0 blocking defects; 4 minor non-blocking editorial/precision notes)

---

## 1. Primary-Source VoR Verification

Fetched directly from the canonical publisher (*Journal of Artificial Intelligence Research*, `doi:10.1613/jair.2676`, `jair:10614`):

- **Landing page:** `https://jair.org/index.php/jair/article/view/10614` — HTTP `200 OK`, **0 errata / corrigenda / retractions** listed. Metadata: `citation_date="2009/07/24"`, `DC.Date.issued="2009-05-01"`, `citation_doi="10.1613/jair.2676"`, `citation_volume="35"`, `citation_firstpage="485"`, `citation_lastpage="532"`.
- **Canonical VoR PDF:** `https://jair.org/index.php/jair/article/download/10614/25385` — HTTP `200 OK`, `472,172` bytes, `48` pages (printed pp. `485–532`, *"Submitted 08/08; published 07/09"*), SHA-256 `e12b3250cffd15a8be665641c2ebb586a8d3e48f1f7b14c50232bd22d70cd1be` (**exact match** with `TARGET.md:14`).
- **Exact quotes & visual check (PDF pp. 1–8 and 38–44 = printed pp. 485–492 and 522–528):**
  - Definition of $\mathrm{Dodgson}'$ (§5, printed p. 525 = PDF p. 41): matches `TARGET.md:24` verbatim.
  - Conjecture (§5, printed p. 526 = PDF p. 42): matches `TARGET.md:28` and `PROOF.md:6` character-for-character.
  - **Context & convention fidelity:** Section 5 studies *"succinctly represented elections with a fixed number of candidates"* (p. 487). Nonsuccinct fixed-candidate bribery is already resolved in Theorem 5.6 (p. 525); Theorem 5.7 (p. 525) proves the succinct fixed-candidate winner problem for $\mathrm{Dodgson}'$ is in $\mathrm{P}$; the p. 526 conjecture immediately follows and is explicitly framed by the next paragraph (*"getting polynomial-time bribery results (in the succinct model) is very difficult"*, p. 526) and the p. 527 remark (*"the universal quantification implicit in Dodgson and Young elections is over an exponentially large search space"*). Definitions of unweighted/unit-cost bribery, succinct multiplicity representation, and default non-unique plus unique winner variants (§2.2 pp. 490–492; Thms. 5.4–5.5 pp. 522–525) match `PROOF.md` §1, §4, §5 and `TARGET.md:54` accurately; priced succinct-$bribery and weighted variants are explicitly excluded in `TARGET.md:54`.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Audited line-by-line (`PROOF.md:1–160`):

1. **Definitions & Bribery Representation (§1, `PROOF.md:12–28`):**
   - Bribery matrices $b \in \mathbb{Z}_{\ge 0}^{M^2}$ with $\sum_j b_{i,j} = N_i$ and $\sum_{i \neq j} b_{i,j} \le k$ match exact reachable post-bribery profiles $n'_j(b) = \sum_i b_{i,j}$ (simultaneous $b_{i,j} > 0, b_{j,i} > 0$ still represents a valid $\le k$-voter bribery). Boundary conventions for $m = 1$ and $S = 0$ are explicitly handled. Exact.
2. **Lemma 1 — Monotonicity & Linear Certificate (§2, `PROOF.md:32–49`):**
   - Redirecting every overwritten ballot to a fixed ranking $\pi_c^*$ with $c$ ranked first maximizes $c$'s support against every $q \neq c$; strict majority $S - A_q > A_q$ for integer $A_q = \sum_{j : q \succ_j c}(n_j - y_j)$ is equivalent to $2 A_q \le S - 1$. For $S \ge 1$, $y = n$ satisfies $\mathrm{cert}'(c, n, n, S)$ giving $0 \le \mathrm{score}'(c, n) \le S$. Critically, for $t < 0$, $\mathrm{cert}'$ is unsatisfiable (needed when $t = 0, \delta = 1$ gives $t - \delta = -1$ in Theorem 1). Exact.
3. **Lemma 2 — Self-Contained Bounded Cooper Quantifier Elimination (§3, `PROOF.md:53–108`):**
   - Verified every step, edge case, and growth bound:
     - **Clean NNF & $\mathrm{NNF}_{\le}(\neg \Phi)$:** De Morgan + $\neg(a \cdot x \le c) \equiv (-a \cdot x \le -c - 1)$ + `(C+) <-> (C-)` preserves $L$ and $\alpha$ and raises $\beta$ by at most $+1$.
     - **Step 1 (unit coefficients on $x_n$):** Top-level $(-x_n \le 0)$ ensures $1 \in A \neq \emptyset$, $1 \le \mu = \mathrm{lcm}(A) \le \alpha_1^{L_1}$. Scaling inequalities by $q = \mu / |a_n| > 0$ and congruences by $\operatorname{sgn}(a_n) q$ with modulus $q p$ (using $u \equiv v \pmod p \iff q u \equiv q v \pmod{q p}$ and sign invariance of $\equiv$) yields equivalent clean $\theta_3$ with bijection $x'_n = \mu x_n$, top-level $(-x'_n \le 0)$, and $L_3 \le L_1 + 1$, $\alpha_3 \le \alpha_1^{L_1 + 1}$, $\beta_3 \le \alpha_1^{L_1}(\beta_0 + 1)$.
     - **Step 2 (finite Cooper substitution without $-\infty$):** Top-level $(0 \le x'_n)$ guarantees any nonempty witness set $W \subseteq \mathbb{Z}_{\ge 0}$ has a least element $w^* \in W$. Thus $w^* - \Delta \notin W$ ($\Delta = \mathrm{lcm}(\mathcal{D}) \ge 1$, $\mu \in \mathcal{D} \neq \emptyset$, $\Delta \le \alpha_3^{L_3}$). Because `(C+)` and `(C-)` literals are invariant mod $\Delta$, `(U)` literals remain true at $w^* - \Delta < w^*$, and $\theta_3$ uses only monotone connectives $(\land, \lor)$, some `(L)` literal $b < x'_n$ ($b \in \mathcal{B}$, $-1 \in \mathcal{B} \neq \emptyset$) must switch from true at $w^*$ to false at $w^* - \Delta$, forcing $w^* = b + j$ for some $j \in \{1, \dots, \Delta\}$.
     - **Coefficient/constant blowup & genuine $H(n, L_0, \alpha_0) \cdot \mathrm{poly}(\log(\beta_0 + 1))$ complexity:** Substituting $x'_n = t_2 - c_2 - 1 + j$ gives $L_{\mathrm{new}} \le L_3^2 \alpha_3^{L_3}$ and $\alpha_{\mathrm{new}} \le 2\alpha_3$ — **strictly independent of $\beta_0$** — while $\beta_{\mathrm{new}} \le 2\beta_3 + \Delta + 2 \le M(L_0, \alpha_0) \cdot \beta_0$ (preserving $B_r \le \beta_0 \le \beta_{\mathrm{new}}$ for remaining quantifiers!). Across $n$ eliminations, $\log_2 \beta$ grows only **additively** by $\sum_{k=1}^n \log_2 M_k(L_0, \alpha_0)$, so every intermediate arithmetic operation has bit-length $O_n(\log(\beta_0 + 1) + C(n, L_0, \alpha_0))$, yielding genuine $H(n, L_0, \alpha_0) \cdot \mathrm{poly}(\log(\beta_0 + 1))$ time with zero reliance on Kannan's Partitioning Theorem. Exact.
4. **Theorem 1 — $\exists\forall$ Reduction (`PROOF.md:112–134`):**
   - Clamping $k \leftarrow \min(k, S)$ keeps $k \le S$. Existential threshold $t \in [0, S]$ with $\mathrm{cert}'(p, n'(b), y^{(p)}, t)$ and $\forall y \in [0, S]^M \bigwedge_{c \neq p} \neg\mathrm{cert}'(c, n'(b), y, t - \delta)$ is exact for both non-unique ($\delta = 1$) and unique ($\delta = 0$) winners (nonempty box $[0, S]^M$ lets $\forall y$ distribute over conjunction; $0 \le y_j \le n'_j(b) \le S$ makes $[0, S]^M$ lossless). Parameter counts ($n = M^2 + 2M + 1$, $L(\Phi) \le 2M + 1 + m(2M + m)$, $\alpha_0 = 2$ since each $b_{i,j}$ and $y_j$ appears at most once per constraint with weight $\le 2$, $\beta_0 = S + 2$) and $\log(S + 1) \le |\text{input}| + \log M$ are exact.
5. **Corollary 1 — Succinct $\mathrm{Dodgson}$ and $\mathrm{Young}$ Bribery (`PROOF.md:138–146`):**
   - $\mathrm{cert}_D$ matches FHH09 Thm. 5.4 ($0 \le \mathrm{score}_D \le \binom{m}{2} S$, $n = 3M^2 + 1$, $\alpha_0 = \max(2, \binom{m}{2})$, $\beta_0 = \binom{m}{2} S + 2$, $\mathrm{cert}_D(\cdot, -1)$ false).
   - $\mathrm{cert}_Y$ matches FHH09 Thm. 5.5; strict inequality $\ge 1$ automatically excludes removing all $S$ voters, so $\mathrm{score}_Y \in \{0, \dots, S - 1\} \cup \{\infty\}$, handled accurately for both $\delta = 0$ and $\delta = 1$. Exact.
6. **Remarks 1 & 2 (`PROOF.md:150–160`):**
   - Remark 1 (Barvinok–Woods 2003, Thms. 1.7, 2.6, 3.1, 3.6, Cor. 3.7): bounded polytope $Q$, projections $S_c$, padded common denominator, finite Boolean complement evaluated at regular point $\mathbf{1}$ is completely sound for fixed-$m$ $\mathrm{P}$.
   - Remark 2 ($m = 3$ closed form): verified both lower bound ($y \ge \max(d_a, d_b, d_a + d_b - B_c)$) and constructive upper bound across all 3 cases, using $S - w(c, q) - d_q = S - \lceil (S+1)/2 \rceil \ge 0$ for all $S \ge 1$. Exact.

---

## 3. Verification Script, AST Audit, and Clean-Room Checks

### 3.1 `verify.py` Execution & External AST Inventory
- **Command:** `.venv/bin/python -B -W error -u targets/faliszewski-jair2676-dodgson-prime-bribery/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  DODGSON_PRIME_OK arb3=81 closed_m3=900 mat_xcheck=9 quant3=306 arb4=8 score4=16
  COOPER_OK form_a=56 form_b=42
  COROLLARY1_OK dodgson_bfs=18 young_checks=18 young_inf_seen=3 young_logic=18
  ALL_CHECKS_PASSED
  ```
- **External AST inventory (`verify.py`, `837` lines):**
  - `AST_NODES = 6216`
  - `IMPORTS = ['ast', 'inspect', 'itertools', 'sys']`
  - `BINOPS = [('Add', 76), ('Mult', 41), ('Sub', 37)]`
  - `AUGOPS = []`
  - `UNOPS = [('Not', 12), ('USub', 16)]`
  - `CONSTS = [('NoneType', 1), ('bool', 36), ('int', 554), ('str', 27)]`
  - `BANNED_OPS = []`, `DISCLOSED_OPS = []` (zero `float`/`complex` literals, zero `Div`/`FloorDiv`/`Mod`/`Pow`/`divmod`/shifts/bitwise ops).
  - `BANNED_NAMES = [(40, 'float'), (40, 'complex')]` — strictly inside `ast_audit()` type-check `isinstance(node.value, (float, complex))` at `verify.py:40`; zero banned calls.

### 3.2 Independent Zero-Shared-Code Clean-Room Verification
Implemented completely from scratch from `PROOF.md` (zero code shared with `verify.py`), including a **general recursive Bounded Cooper Elimination engine** (arbitrary clean NNF over `(I)`, `(C+)`, `(C-)` with alternating quantifiers) plus direct voter-level `Dodgson'` bribery checks:
- **Run 1 (2-quantifier $\exists\forall/\forall\exists/\exists\exists$ + 3-quantifier $\exists\forall\exists$ + $B = 10^9 + 7$ + $m=2$ exhaustive $S=0..6$ + $m=4$ full $k=1$ bribery):**
  ```text
  CR_FHH_COOPER_BRIBERY=PASS cooper_ea=90 cooper_big1e9=2 cooper_3q=1 m2_brib=672 m4_brib=24
  ```
- **Run 2 (with disjunct deduplication + 4 congruence-sensitive $B = 10^9 + 7$ tests confirming genuine $\mathrm{poly}(\log B)$ speed):**
  ```text
  CR_FHH_COOPER_BRIBERY=PASS cooper_2q=75 cooper_big1e9=4 m2_brib=672 m4_brib=24
  ```

### 3.3 Metadata, Hygiene, Siblings, and Cleanliness
- `tools/gen_index.parse_target_md`: parses cleanly (`slug: faliszewski-jair2676-dodgson-prime-bribery`, non-empty flat `source: Faliszewski, Hemaspaandra, & Hemaspaandra, JAIR 35 (2009), pp. 485-532, Sec. 5 p. 526`, `status: candidate`, `owner: scout-3`, `updated: 2026-12-26T10:57:00Z`, `identifiers: ['doi:10.1613/jair.2676', 'jair:10614', 'arXiv:cs/0608081']`, `contested: False`).
- **Siblings:** `0` sibling targets across all `targets/*/TARGET.md`.
- **Hygiene & leaks:**
  - `TARGET.md` (`58` L, `5,893` B): `dd=0` (even), `sd=98` (even), `leaks=[]`, `## Scope and Non-Claims` (`TARGET.md:51–58`) explicitly states not externally peer-reviewed and not formalized in Lean 4 (`TARGET.md:53`).
  - `PROOF.md` (`160` L, `25,631` B): `dd=28` (even), `sd=1056` (even), `leaks=[]`.
- **Scratch & cache hygiene:** All `/tmp/fhh_*` files deleted; `0` `__pycache__` / `.pyc` files; `TARGET.md`, `PROOF.md`, and `verify.py` untouched.

---

## 4. Blocking Defects & Minor Non-Blocking Notes

- **Blocking Defects:** **None.**
- **Minor Non-Blocking Notes (editorial / precision only):**
  1. **Young all-$\infty$ disjunct vacuous for $S \ge 1$ (`PROOF.md:145`):** In any nonempty strict-order election ($S \ge 1$), removing all $S - 1$ voters other than a single voter $v$ makes $v$'s top-ranked candidate a Condorcet winner, so at least one candidate always has $\mathrm{score}_Y(c, n') \le S - 1 < \infty$. Including the all-$\infty$ tie disjunct in the non-unique Young sentence is logically harmless (disjoining a false sentence preserves exact equivalence).
  2. **Slightly sharper substitution constant bound (`PROOF.md:102–103`):** Since $1 \le j \le \Delta$, $|1 - j| \le \Delta - 1$, so substituted constants satisfy $|c'| \le 2\beta_3 + \Delta - 1$ (slightly tighter than the valid bound $2\beta_3 + \Delta + 1$ written at `PROOF.md:102`).
  3. **Peer-review / Lean-4 disclaimer placement (`TARGET.md:53` vs `PROOF.md`):** Explicitly present in `TARGET.md:53` (`## Scope and Non-Claims`), not repeated inside `PROOF.md` itself.
  4. **Frontmatter `title:` vs `parse_target_md`:** Standard YAML-frontmatter behavior of `gen_index.py` returns `title: ''` while cleanly extracting `source`, `status`, `owner`, `updated`, and `identifiers`.
