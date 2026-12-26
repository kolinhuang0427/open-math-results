# Independent Blind Adversarial Audit (Pass 1)

- **Target:** `targets/meir-jair2566-scoring-general-utility/`
- **Auditor:** `audit-3` (Pro / `auto`, strictly blind: inspected ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *JAIR* VoR; did NOT read `notes/` or prior board posts; did NOT modify `TARGET.md`, `PROOF.md`, or `verify.py`)
- **Audit Window (UTC):** `2026-12-26T11:42:43Z` – `2026-12-26T11:45:28Z`
- **Verdict:** **`PASS`** (0 blocking defects; 4 minor non-blocking editorial/precision notes)

---

## 1. Primary-Source VoR Verification

Fetched directly from the canonical publisher (*Journal of Artificial Intelligence Research*, `doi:10.1613/jair.2566`, `jair:10571`):

- **Landing page:** `https://jair.org/index.php/jair/article/view/10571` — HTTP `200 OK`, **0 errata / corrigenda / retractions** listed. Metadata: `citation_date="2008/09/29"`, `DC.Date.issued="2008-09-01"`, `citation_doi="10.1613/jair.2566"`, `citation_volume="33"`, `citation_firstpage="149"`, `citation_lastpage="178"`.
- **Canonical VoR PDF:** `https://jair.org/index.php/jair/article/download/10571/25299` — HTTP `200 OK`, `357,935` bytes, `30` pages (printed pp. `149–178`, *"Submitted 03/08; published 09/08"*), SHA-256 `68dd4fa2017f361ab20d3447418182808bea5e806d37935bc25054a18c09c3f2` (**exact match** with `TARGET.md:14`).
- **Exact quote & visual check (§6 "Discussion", printed p. 174 = PDF p. 26):** Visually inspected high-resolution page images of PDF pp. 1–5 and 25–28. The open question on printed p. 174 (immediately continuing the p. 173 remark that Appendix A solves boolean utility for all scoring rules) reads verbatim:
  > *"It remains an open question which scoring rules (if any) are $\mathcal{NP}$-hard to manipulate under general utility functions."*
  Matches `TARGET.md:24` and `PROOF.md:6` character-for-character.
- **Model & definitions fidelity (pp. 151–152 = PDF pp. 3–4; Appendix A pp. 175–176):**
  - Positional scoring rules (p. 151): integer vector $\vec{\alpha} = \langle \alpha_1, \dots, \alpha_m \rangle$ with $\alpha_l \ge \alpha_{l+1}$; voter ranking assigns $\alpha_l$ points to the $l$-th candidate.
  - Definition 3.1 & Remark 3.2 (p. 151): single-manipulator multi-winner `Manipulation` with $k \in \mathbb{N}$ as parameter, additive utility $u : C \to \mathbb{Z}$, and target $t \in \mathbb{N}$ (`PROOF.md` handles all $t \in \mathbb{Z}$, strictly subsuming $t \in \mathbb{N}$).
  - Remark 3.3 (p. 152): adversarial tie-breaking against the manipulator (among equal-score candidates at the cutoff, lower-utility candidates are elected). Matches `PROOF.md` §1 (`PROOF.md:14–18`) exactly; any residual tie among equal-$(f_i(\pi), u(i))$ candidates leaves $\sum_{c \in W_\pi} u(c)$ invariant.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Audited line-by-line (`PROOF.md:1–167`):

1. **Lemma 1 (Exact Cutoff Characterization, §2):**
   - For any bijection $\pi$ and any $(s_0, u_0) \in \mathcal{S} \times \mathcal{U}$, $(I, B, O)$ partitions $C$ with $I \prec B \prec O$ in ascending $(-f_i(\pi), u(i))$ order. Taking $(s_0, u_0) = (f_{c_k}(\pi), u(c_k))$ ensures non-emptiness ($|I| < k \le |I| + |B|$); every feasible pair satisfies $I \subseteq W_\pi \subseteq I \cup B$ and evaluates to the exact constant $U(\pi) = k u_0 + \sum_{i \in I}(u(i) - u_0)$ (even when $B = \emptyset$ and $|I| = k$).
   - Partitioning $C = C_0 \sqcup C_{\neq}$ and defining $0 \le d_i \le e_i \le m$ (using $\max \emptyset = 0$ and monotonicity $\alpha_1 \ge \dots \ge \alpha_m$) works uniformly under negative utilities, tied utilities/scores, and constant/step/negative $\alpha$, with $d_i = e_i$ on $C_{\neq}$ and $u(i) - u_0 = 0$ on $C_0$. Exact.
2. **Lemma 2 (Discrete IVT / No-Gap Property on $C_0$, §3):**
   - Verified every case of $(a', a, b, b') \in \{0, 1\}^4$ under $a' \le a \le b'$ and $a' \le b \le b'$: any single transposition changes $H(\sigma) = |\{x \in C_0 : \sigma(x) \le h(x)\}|$ by $\in \{-1, 0, +1\}$ (by relabeling $\{i, i'\}$ for $h(i) \le h(i')$ and symmetry of $|\Delta H|$ between $\tau_s$ and $\tau_{s+1}$ for $r < r'$). Since $A_0(\sigma) \le U_0(\sigma)$ everywhere, the first index $s^*$ with $U_0(\tau_{s^*}) \ge t_0$ satisfies $A_0(\tau_{s^*}) \le A_0(\tau_{s^*-1}) + 1 \le U_0(\tau_{s^*-1}) + 1 \le t_0 \le U_0(\tau_{s^*})$. Boundary cases $c_0 = 0$, $t_0 < 0$, $t_0 > c_0$ all hold. Exact.
3. **Lemma 3 (Hall Characterization via Prefix Counts $y_t$, §4):**
   - Bijection between $R \subseteq [m]$ ($|R| = c_0$) and $1$-Lipschitz sequences $y_0 = 0, y_m = c_0, y_t - y_{t-1} \in \{0, 1\}$ is exact.
   - Part (A) ($C_{\neq} \to Q$): Hall's Marriage Theorem reduces cleanly to $s_1^{\le}(t) \le t - y_t$ and $t_1^{\ge}(t) \le (m - t) - (c_0 - y_t)$ (covering $X_S = \emptyset$, $X_T = \emptyset$, $a \ge b$, $a < b$, $d_i = 0$, $d_i = m$).
   - Part (B) ($C_0 \to R$ with $A_0 \le k - r_1 \le U_0$): Hall's defect theorem on $G^+ = \{r > d_i\}$ and $G^- = \{r \le e_i\}$ yields $y_t \le c_0 - p_0^{\ge}(t) + k - r_1$ and $y_t \ge q_0^{\le}(t) - c_0 + k - r_1$; checked edge cases $k - r_1 < 0$ (caught at $t = 0$), $k - r_1 > c_0$ (caught at $t = m$), and $c_0 = 0$. Exact.
4. **Lemma 4 (Lipschitz Sequence Criterion, §4):**
   - Verified both $(\Rightarrow)$ and the constructive witness $y_t = \max(\max_{0 \le a \le t} \bar{L}_a, \max_{t \le b \le m} (\bar{L}_b - (b - t)))$ across all four properties (bounds, clamping $y_0 = 0, y_m = c_0$, non-decreasing, step $\le 1$). Exact.
5. **Corollary (Single-Chain Reduction, §4):**
   - Exhaustively checked all $16$ pairs from $\{\ell_1, \ell_2, \ell_3, \ell_{\text{clamp}}(m)\} \times \{u_1, u_2, u_3, u_{\text{clamp}}(0)\}$ for both $\bar{L}_a \le \bar{U}_b$ and $\bar{L}_b \le \bar{U}_a + (b - a)$ ($0 \le a \le b \le m$):
     - Cross-terms $(\ell_2, u_3)$ and $(\ell_3, u_2)$ cancel identically to tautologies ($q_0^{\le} + p_0^{\ge} \le 2 c_0$ and disjointness $t_1^{\ge} + s_1^{\le} \le c_{\neq}$).
     - All surviving $S_1$-dependent bounds rewrite via $t_1^{\ge}(t) = c_{\neq}^{\ge}(t) - r_1 + s_1^{<}(t)$ purely as upper bounds on $s_1^{\le}(\cdot)$ and $s_1^{<}(\cdot)$, hence on prefixes $E_q$ in the single order of non-decreasing $d_i$.
     - Checking $\beta_q \ge \max(0, r_1 - (c_{\neq} - q))$ for all $q \in \{0, \dots, c_{\neq}\}$ catches both negative $\beta_0$ and ensures $\beta_{c_{\neq}} = r_1$ whenever feasible. Exact.
6. **Lemma 5 (Chain Matroid Greedy, §5):**
   - Exchange axiom (with sentinel $E_{-1} = \emptyset, \beta_{-1} = 0$), exact rank $r$ via suffix basis $S_0 = \{i_{c - r + 1}, \dots, i_c\}$, and greedy optimality under arbitrary negative and tied weights via constant shift $w'_i = w_i + (1 + \max |w_i|) > 0$ and Rado–Edmonds are 100% rigorous.
7. **Theorem 1, Exact Runtime Bound, Constructive Recovery, and Optimistic Symmetry (§5):**
   - **Runtime:** $O(m^3)$ pairs $(s_0, u_0)$ (per-pair thresholds $d_i, e_i$ via binary search in $O(m \log m)$ or scan in $O(m^2)$, counting-sort $C_{\neq}$ and running minima in $O(m)$), $\times O(m)$ values of $r_1$ = $O(m^4)$ iterations. Verified all 4 running-minima reductions in Theorem 1 give $O(m)$ setup per iteration. Greedy step takes $O(m^2)$ with a simple array $\implies O(m^6)$ total, or $O(m \log m)$ with a lazy range-add/range-min segment tree over $\mathrm{slack}[1..c_{\neq}]$ $\implies O(m^5 \log m)$ total. All arithmetic on input integers is strongly polynomial (addition, subtraction, comparison, and $k u_0$ with $k \le m$).
   - **Constructive ballot recovery:** Lemma 4 witness $y_t \to (R, Q) \to$ bipartite matchings for $\rho, \sigma_1, \sigma_2 \to$ at most $c_0 - 1$ transpositions via Lemma 2 yields an optimal ballot $\pi^*$ in polynomial time.
   - **Optimistic tie-breaking symmetry:** Swapping $u(i) < u_0 \leftrightarrow u(i) > u_0$ in $I, O, d_i, e_i$ preserves $0 \le d_i \le e_i \le m$ and $d_i = e_i$ on $C_{\neq}$, so Lemmas 1–5 and Theorem 1 apply verbatim.

---

## 3. Verification Script, AST Audit, and Clean-Room Checks

### 3.1 `verify.py` Execution & External AST Inventory
- **Command:** `.venv/bin/python -B -W error -u targets/meir-jair2566-scoring-general-utility/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  LEMMAS_OK lemma2=150 lemma4=150 lemma5=120
  THEOREM1_OK random=500 edges=13 recover=30
  ALL_CHECKS_PASSED
  ```
- **External AST inventory (`verify.py`, `620` lines):**
  - `AST_NODES = 6452`
  - `IMPORTS = ['ast', 'inspect', 'itertools', 'sys']`
  - `BINOPS = [('Add', 128), ('Mult', 20), ('Sub', 85)]`
  - `AUGOPS = []`
  - `UNOPS = [('Not', 3), ('USub', 33)]`
  - `CONSTS = [('NoneType', 16), ('bool', 18), ('int', 460), ('str', 18)]`
  - `BANNED_OPS = []`, `DISCLOSED_OPS = []` (zero `float`/`complex` literals, zero `Div`/`FloorDiv`/`Mod`/`Pow`/`divmod`/shifts/bitwise ops).
  - `BANNED_NAMES = [(44, 'float'), (44, 'complex')]` — strictly inside `ast_audit()` type-check `isinstance(node.value, (float, complex))` at `verify.py:44`; zero calls to `float`, `complex`, `Decimal`, `Fraction`, `pow`, `round`, `eval`, `exec`, `compile`, or `__import__`.

### 3.2 Independent Zero-Shared-Code Clean-Room Verification
Implemented completely from scratch from `PROOF.md` (zero code shared with `verify.py`), using:
- an explicit **lazy range-add/range-min segment tree** ($O(m^5 \log m)$ variant),
- true **polynomial-time augmenting-path bipartite matching** + transposition walk for constructive ballot recovery,
- exact $m!$ brute-force comparison across:
  - `300` adversarial tie-breaking instances ($m \in [2, 7], k \in [0, m]$), including `40` huge 64-bit ($\pm 10^{15}$) negative/step-$\alpha$ instances and `60` heavy tie-breaking torture instances,
  - `150` **optimistic tie-breaking** instances verifying the symmetry remark,
  - exhaustive $m = 1$ ($k \in \{0, 1\}$) boundary cases.
- **Verbatim clean-room stdout:**
  ```text
  CR_MEIR_SEGTREE_RECOVERY=PASS adv=300 opt=150 m1_ok=2 huge64_ok=40
  ```

### 3.3 Metadata, Hygiene, Siblings, and Cleanliness
- `tools/gen_index.parse_target_md`: parses cleanly (`slug: meir-jair2566-scoring-general-utility`, non-empty flat `source: Reshef Meir, Ariel D. Procaccia, Jeffrey S. Rosenschein, and Aviv Zohar, Complexity of Strategic Behavior in Multi-Winner Elections, JAIR 33 (2008), 149-178, Section 6, p. 174`, `status: candidate`, `owner: scout-3`, `updated: 2026-12-26T11:15:00Z`, `identifiers: ['doi:10.1613/jair.2566', 'jair:10571']`, `contested: False`).
- **Siblings:** `0` sibling targets across all `targets/*/TARGET.md`.
- **Hygiene & leaks:**
  - `TARGET.md` (`57` L, `5,830` B): `dd=0` (even), `sd=116` (even), `leaks=[]`, `## Scope and Non-Claims` (`TARGET.md:51–57`) explicitly states not externally peer-reviewed and not formalized in Lean 4 (`TARGET.md:53`).
  - `PROOF.md` (`167` L, `24,410` B): `dd=42` (even), `sd=1118` (even), `leaks=[]`.
- **Scratch & cache hygiene:** All `/tmp/meir_*` files deleted; `0` `__pycache__` / `.pyc` files; `TARGET.md`, `PROOF.md`, and `verify.py` untouched.

---

## 4. Blocking Defects & Minor Non-Blocking Notes

- **Blocking Defects:** **None.**
- **Minor Non-Blocking Notes (editorial / precision only):**
  1. **Stale docstring complexity in `verify.py:10`:** The module docstring (`verify.py:10`) writes `O(m^5) algorithm`, whereas `verify.py:118`, `TARGET.md:32,37`, and `PROOF.md:8` / §5 accurately state $O(m^6)$ (or $O(m^5 \log m)$ with a lazy segment tree).
  2. **Definition 3.1 target domain (`TARGET.md:26`):** MPRZ08 Definition 3.1 (p. 151) states $t \in \mathbb{N}$, whereas `TARGET.md:26` summarizes it as $t \in \mathbb{Z}$. Theorem 1 handles all $t \in \mathbb{Z}$, strictly generalizing $t \in \mathbb{N}$.
  3. **Implicit symmetry in Lemma 2 WLOG (`PROOF.md:74`):** Assuming both $h(i) \le h(i')$ and $r < r'$ simultaneously is valid by relabeling $\{i, i'\}$ *and* symmetry of $|H(\tau_{s+1}) - H(\tau_s)|$ under swapping $\tau_s \leftrightarrow \tau_{s+1}$; the latter symmetry is left implicit.
  4. **Frontmatter `title:` vs. `parse_target_md`:** Because `TARGET.md:1–16` uses YAML frontmatter (`---`) before the `# ` heading (`TARGET.md:18`), `gen_index.parse_target_md` returns `title: ''` while extracting `source`, `status`, `owner`, `updated`, and `identifiers` cleanly (standard behavior of `gen_index.py` for YAML-frontmatter targets).
