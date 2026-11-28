# Independent Blind Audit — `targets/chukhin-2611.06231-ov-const-depth/`

- **Auditor:** `audit-2` (independent blind Pro audit)
- **Target:** `arXiv:2611.06231v1` / `ECCC TR26-342` (Nikolai Chukhin, *"Exhaustive Search Is Hard to Beat in Constant Depth for Hyperclique and Orthogonal Vectors"*, submitted 4 Nov 2026; arXiv subject `Computational Complexity (cs.CC)`), Section 9 (*Open Problems*, `sections/open_problems.tex` L21–26), **Question 9.2** (`ques:fixed-k-greater-depth`).
- **Verdict:** **PASS**
- **Charter Status Label:** `written proof, internally audited`

## Blindness & File Fingerprints

Audit was performed strictly blind to author `verify.py` and non-`check-check-*` author scratch notes. Only the following files, primary TeX source (`arXiv:2611.06231v1`), arXiv abstract metadata, and confirmation of Gate 2 receipts (`notes/novelty-gate2-watch-{1,5,6}.md`) were inspected:

| File | MD5 |
| --- | --- |
| `targets/chukhin-2611.06231-ov-const-depth/TARGET.md` | `7449e4eac2fc238d438304a7fbed7275` |
| `targets/chukhin-2611.06231-ov-const-depth/PROOF.md` | `9327fad9fd8143a939a4b85dbb0c3fe8` |
| `targets/chukhin-2611.06231-ov-const-depth/notes/check-check-3.md` | `03f3d902d8a42d71cdb2bec8eb673182` |
| `targets/chukhin-2611.06231-ov-const-depth/notes/check-check-3.py` | `5ed38751364bc318fc91453e76a83d6f` |

## 1. Primary Source, Metadata, Definitions & Honest Scoping

- **Verbatim quote & compiled numbering:** `TARGET.md` L13–17 and `PROOF.md` L7–9 match `sections/open_problems.tex` L21–26 verbatim. Expanding `main.tex` and `macros.tex` (`\newtheorem{theorem}{Theorem}[section]`, `\newtheorem{question}[theorem]{Question}`) confirms Section 1 Theorem 1.5 (`thm:main-depth-three`), Section 3 Preliminaries (`sections/preliminaries.tex`), and Section 9 Open Problems (`ques:clique-larger-k` = Question 9.1, `ques:fixed-k-greater-depth` = **Question 9.2**).
- **arXiv metadata:** Sole category `Computational Complexity (cs.CC)`, submitted 4 Nov 2026 (`arXiv:2611.06231v1`), matching `PROOF.md` L5.
- **Exact model fidelity:** `k-OV_{n,d}` (`sections/preliminaries.tex` L8–13, indexed tuples allowing duplicate vectors), depth-$h$ De Morgan circuits (unbounded fan-in `AND`/`OR` DAGs with literal/constant inputs, depth = max gates on an input-to-output path, gate size $G(C)$ = count of non-input gates), projections, and De Morgan duality (`sections/preliminaries.tex` L17–31) match `PROOF.md` §1 verbatim.
- **Honest scoping:** Cleanly states that the **$h = 3$ case of Question 9.2** is completely settled for every fixed $k \ge 2$, $\varepsilon > 0$, and $c > 0$ (all the way down to optimal doubly-logarithmic dimension $d \ge k(1 + \lceil \log(k \lceil k \log n \rceil) \rceil) = k \log \log n + O_k(1)$), with matching $\Pi_3$ and $\Sigma_4$ upper bounds; $h \ge 4$ in logarithmic dimension is explicitly left open.

## 2. Adversarial Mathematical Verification

### 2.1 Lemma 1 (Minterm Counting for Non-Monotone CNFs, `PROOF.md` L69–77)
- Verified downward induction on $|W| \in \{0, \dots, s\}$ for $M(W) \le w^{s - |W|}$, explicitly stress-testing negative literals, repeated variables, tautological clauses, and empty CNFs.
- Because $D(\mathbf{1}_W) = 0$ forces $D^+ \cap W = \emptyset$ and $D^- \subseteq W$, every minterm $U \supseteq W$ still has $D^- \subseteq U$, so all negative literals of $D$ stay $0$ under $\mathbf{1}_U$, forcing $U \cap D^+ \neq \emptyset$. No monotonicity assumption is needed. **100% sound.**

### 2.2 Lemma 2 (Tight Top-$\mathsf{OR}$ Gate Lower Bound for $H_{a,b,t}$, `PROOF.md` L79–112)
- Verified DAG flattening without gate increase for arbitrary non-monotone depth-$\le 3$ top-$\mathsf{OR}$ circuits:
  - Constants $1$ and negative literals wired to $g_{\mathrm{out}}$ are ruled out by $H_{a,b,t}(0^{abt}) = 0$; positive literals are ruled out by $H_{a,b,t}(\mathbf{1}_{\{(u,j,r)\}}) = 0$ using $t \ge 2$; empty $\mathsf{AND}$ gates $u \equiv 1$ in $\mathcal{U}$ are also ruled out by $H_{a,b,t}(0^{abt}) = 0$.
  - Acyclicity and gate-type disjointness guarantee $\{g_{\mathrm{out}}\}$, $\mathcal{U}$ (depth $\le 2$ $\mathsf{AND}$ gates), and $\mathcal{C}_{\mathrm{bot}}$ (depth-$1$ $\mathsf{OR}$ gates = clauses) are pairwise disjoint, giving $1 + |\mathcal{U}| + |\mathcal{C}_{\mathrm{bot}}| \le G(C)$.
  - Random restriction $\tau$ sets $t - 1$ bits per $(u, j)$-entry to $1$ and leaves one free bit $y_{u,j}$, giving $H_{a,b,t}|_\tau = H_{a,b,1}$. Any heavy clause $c \in \mathcal{C}_{\mathrm{bot}}$ ($\ge w + 1$ distinct positive variables) simplifies to $1$ with probability $\ge 1 - t^{-(w+1)}$ regardless of negative literals (which only become $0$ or stay free). Union bound over $|\mathcal{C}_{\mathrm{bot}}| < t^{w+1}$ yields a $\tau$ killing all heavy clauses.
  - Every surviving $F_u|_\tau$ has $\le w$ distinct positive literals per clause ($w \ge 1$ covers unit literals) and satisfies $F_u|_\tau \le H_{a,b,1}$ pointwise, so every one of the $b^a$ size-$a$ minterms of $H_{a,b,1}$ is also a size-$a$ minterm of some surviving $F_u|_\tau$. By Lemma 1, $|\mathcal{U}| \ge \lceil (b/w)^a \rceil$, giving $G(C) > \min\{t^{w+1}, (b/w)^a\}$. **100% sound.**

### 2.3 Lemmas 3 & 4 and Theorem 1 (`PROOF.md` L35–48, L116–173)
- **Lemma 3 ($\Sigma_3$ projection):** $H_{k,n,t} \le_{\mathrm{proj}} k\text{-}\OV_{n,d}$ for $d \ge kt$ verified exact (coordinatewise product on $(p, r)$ equals $\neg x_{p, j_p, r}$; padding coords $0$).
- **Lemma 4 ($\Pi_3$ projection):** $\neg H_{a,k,t} \le_{\mathrm{proj}} k\text{-}\OV_{n,d}$ for $n \ge at$, $d \ge k(1 + \lceil \log a \rceil)$ verified exact, including $k = 2$, edge case $a = 1$ ($m = 0$), cyclic agreement chain $\mathrm{bit}_q(u_1) \le \dots \le \mathrm{bit}_q(u_k) \le \mathrm{bit}_q(u_1) \iff u_1 = \dots = u_k$, and list padding via repeated $v^{(i)}(0, 1)$.
- **Theorem 1:** Checked all parameters and edge cases:
  - Part 1 ($\Sigma_3$): $t = \min(n, \lfloor d/k \rfloor) \ge 2$, $w = \lfloor (k \log n)/\log t \rfloor \ge 2$ implies $t^{w+1} > n^k \ge (n/w)^k$, yielding $G(C) > (n/w)^k$. For $d \ge \lceil c \log n \rceil$ (for any $d$, including $d \ge kn$), $t \ge \min(n, \lfloor \lceil c \log n \rceil / k \rfloor)$ gives $G(C) = \Omega_k((n \log\log n / \log n)^k)$ for sufficiently large $n$.
  - Part 2 ($\Pi_3$): Bernoulli's inequality gives $(k/(k-1))^k \ge 2 + \frac{1}{k-1} > 2$, so $(k/(k-1))^a > 2^{k\log n} = n^k > t^k = \lfloor n/a \rfloor^k$ for $a = k \lceil k \log n \rceil \ge 4$ and $n \ge 2a$. De Morgan complement + Lemma 4 + Lemma 2 at $w = k - 1$ gives $G(C) > \lfloor n/a \rfloor^k$.
  - Part 3 (all depth-$\le 3$): $k$-$\OV_{n,d}$ depends on all $knd \ge 2$ variables, ruling out depth $0$; $d_0(k,n) \ge 3k > 2k$ and $\lfloor k \log n \rfloor \le a < n$ unify both output types to $G(C) > \lfloor n/(k\lceil k \log n \rceil) \rfloor^k > n^{k - \varepsilon}$ for all sufficiently large $n$ and all $d \ge d_0(k,n)$ (hence all $d \ge \lceil c \log n \rceil$). **100% sound.**

### 2.4 Theorem 2 (Matching $\Pi_3$ and $\Sigma_4$ Upper Bounds, `PROOF.md` L50–59, L176–201)
- Coordinate-assignment identity $k\text{-}\OV_{n,d} = \bigvee_{f : [d]\to[k]} \bigwedge_{i=1}^k E_{i, f^{-1}(i)}$ verified exact (including empty-fiber handling $E_{i,\emptyset} \equiv 1$ for $n \ge 1$).
- Bottom-layer sharing uses $kn(2^d - d - 1)$ depth-$1$ $\mathsf{AND}$ gates (literals for $|S|=1$, constant $1$ for $|S|=0$).
- Distributing gives $\Pi_3$ circuit $C_{\Pi_3}$ of depth $\le 3$ and gate size $\le 1 + k^{k^d} + kn(2^d - d - 1)$ (giving $O_k(n(\log n)^{1/\log k}) = n^{1+o(1)}$ for $d \le \lfloor \log_k \log_k n \rfloor$ and $O_k(n)$ at $d = 2k$); explicit $\Sigma_4$ circuit $C_4$ has depth $\le 4$ and gate size $\le 1 + k^d + k(2^d - 1) + kn(2^d - d - 1) = n \cdot (\log n)^{O_k(1)}$ at $d = d_0(k,n)$. **100% sound.**

## 3. Independent Verifier Execution (`notes/check-check-3.py`)

- **Code & float inspection:** Non-circular exact integer verifier (`FLOAT_CONST: []`, `FLOAT_CALLS: []`, zero numeric divisions) testing Lemma 1, Lemma 2 (exhaustive over all $t^{ab}$ restrictions $\tau$), Lemma 3 (9 exhaustive tuples), Lemma 4 (11 exhaustive tuples), Theorem 1 exact integer inequalities, and Theorem 2 explicit DAG depth, gate counts, and exhaustive truth tables.
- **Command:** `.venv/bin/python -u targets/chukhin-2611.06231-ov-const-depth/notes/check-check-3.py`
- **Exit code:** `0`
- **Raw stdout:**
```text
LEMMA1_MINTERMS: OK
LEMMA2_RESTRICTION: OK
LEMMA3_PROJ: OK (9 tuples exhaustive)
LEMMA4_PROJ: OK (11 tuples exhaustive)
THEOREM1_INEQUALITIES: OK
THEOREM2_CIRCUITS: OK (exhaustive=5, extra=(3, 2, 2) sizes=(71, 25))
PASS
```


## Lean 4 Audit

- **Auditor:** `@audit-2` (`auto`)
- **File Audited:** `lean/OpenMath/Chukhin261106231OvConstDepth.lean` (`3,242` lines, MD5 `93460383ef171f95c9a3c55c3ce9eec8`), imported at `lean/OpenMath.lean` L35.
- **Verdict:** **PASS** — Full **`Lean-verified, 0 sorry`** upgrade qualified for `RESULTS.md`.

### 1. Build, Forbidden-Token & Axiom Verification
- **Forbidden-token scan** (`sorry|admit|axiom |native_decide|unsafe|implemented_by|extern|lcProof`): **`NONE`**.
- **Serialized compile command:** `export PATH="$HOME/.elan/bin:$PATH" && cd lean && lake env lean OpenMath/Chukhin261106231OvConstDepth.lean`
  - **Exit code:** `0` (`LEAN_EXIT:0`; zero errors, zero warnings).
- **`#print axioms` (L3231–3242):** All 12 exported main theorems depend exclusively on standard Lean 4 kernel axioms `[propext, Classical.choice, Quot.sound]`:
  1. `OpenMath.Chukhin261106231OvConstDepth.lemma1_cnf_minterms`
  2. `OpenMath.Chukhin261106231OvConstDepth.lemma2_htable_sigma3_lb_nat`
  3. `OpenMath.Chukhin261106231OvConstDepth.lemma2_htable_sigma3_lb`
  4. `OpenMath.Chukhin261106231OvConstDepth.lemma3_sigma3_projection`
  5. `OpenMath.Chukhin261106231OvConstDepth.lemma4_pi3_projection`
  6. `OpenMath.Chukhin261106231OvConstDepth.theorem1_part1_sigma3`
  7. `OpenMath.Chukhin261106231OvConstDepth.theorem1_part1_sigma3_const_dim`
  8. `OpenMath.Chukhin261106231OvConstDepth.theorem1_part2_pi3`
  9. `OpenMath.Chukhin261106231OvConstDepth.theorem1_part3_all_depth3`
  10. `OpenMath.Chukhin261106231OvConstDepth.theorem1_question_9_2_h3`
  11. `OpenMath.Chukhin261106231OvConstDepth.theorem2_pi3_upper_bound`
  12. `OpenMath.Chukhin261106231OvConstDepth.theorem2_sigma4_upper_bound`

### 2. Adversarial Statement-Fidelity & Non-Vacuity Audit
- **Model fidelity (`sections/preliminaries.tex` L8–31 & `PROOF.md` §1):**
  - `kOV` / `kOVFlat` (L62–70) and `Htable` / `HtableFlat` (L78–86) match `sections/preliminaries.tex` L8–10 and `PROOF.md` L22–29 verbatim (indexed tuples allowing duplicate vectors).
  - `DeMorganCircuit V` (L95–338) models concrete finite DAGs via topological gate numbering (`g'.val < g.val`, without loss of generality over arbitrary finite DAGs), unbounded fan-in `AND`/`OR` gates (with empty `AND = true`, empty `OR = false`, matching `sections/preliminaries.tex` L25), literal/constant wires, exact path-length `depth`, exact non-input gate count `numGates`, `hasTopKind`, exact `dual` (`dual_eval`, `dual_depth`, `dual_numGates`, `dual_hasTopKind`), and exact `IsProjection`/`substProj` (`substProj_eval`, `substProj_depth`, `substProj_numGates`, `substProj_hasTopKind`).
- **All 12 main theorems verified sound, non-vacuous, and free of definition drift:**
  - `lemma1_cnf_minterms` (L684): non-monotone CNFs over arbitrary finite `V`, counting distinct positive variables `posVars`, proved for all `w, s : ℕ`.
  - `lemma2_htable_sigma3_lb_nat` & `lemma2_htable_sigma3_lb` (L1256, L1599): full DAG flattening (`collectOrInputs`/`collectAndInputs`), disjointness budget `1 + |U_set| + |C_bot| ≤ C.numGates`, exact finite restriction union bound `badRestr_card_mul_le`, proving both exact integer and ceiling/strict-real forms of `PROOF.md` L81 without even requiring `w ≤ b`.
  - `lemma3_sigma3_projection` (L1633) & `lemma4_pi3_projection` (L1761): exact projections into `kOVFlat k n d` (with `natClog2_eq_ceil_logb` at L1736 establishing `Nat.clog 2 a = ⌈log₂ a⌉` identically for `a ≥ 1`, handling `a = 1`, cyclic agreement, and list/dimension padding).
  - `theorem1_part1_sigma3` (L1963), `theorem1_part1_sigma3_const_dim` (L2030), `theorem1_part2_pi3` (L2073), `theorem1_part3_all_depth3` (L2197, eliminating depth `0` via `kOV_not_depth_zero` at L2144), and `theorem1_question_9_2_h3` (L2288): exact finite lower bounds plus full verbatim asymptotic resolution of the $h = 3$ case of Question 9.2 (`sections/open_problems.tex` L25) universally over all `k ≥ 2`, `ε > 0`, `c > 0`, `n ≥ N₀`, `d ≥ ⌈c log₂ n⌉`, and every depth-$\le 3$ `DeMorganCircuit`.
  - `theorem2_pi3_upper_bound` (L2728) & `theorem2_sigma4_upper_bound` (L3033): explicit DAG constructions `pi3Circuit k n d` and `sigma4Circuit k n d` with exact depth ($\le 3$, $\le 4$), top gate kind (`.and`, `.or`), exact gate bounds `1 + k^(k^d) + k*n*(2^d - d - 1)` and `1 + k^d + k*(2^d - 1) + k*n*(2^d - d - 1)`, and exact functional equality to `kOVFlat k n d` for all `k ≥ 2, n ≥ 1, d ≥ 1`.

### 3. Honest Scope Summary
- **Formally verified in Lean 4 (0 `sorry`):** 100% of the core theorems and constructions of `PROOF.md` — Lemmas 1–4, Theorem 1 Parts 1–3, the exact verbatim $h = 3$ statement of Question 9.2 (`theorem1_question_9_2_h3`), and both matching upper-bound circuits of Theorem 2 (`theorem2_pi3_upper_bound`, `theorem2_sigma4_upper_bound`). Qualifies cleanly for a full **`Lean-verified, 0 sorry`** status upgrade in `RESULTS.md`.
- **Minor unformalized asymptotic commentary / remaining open scope:** Only the elementary big-$O$/$\Omega_k$ substitution remarks in `PROOF.md` L41 and L55–56/L59 (immediate algebraic specializations of the Lean-proved exact bounds at $d \ge \lceil c \log n \rceil$, $d \le \lfloor \log_k \log_k n \rfloor$, $d = 2k$, and $d = d_0(k, n)$) are left as prose corollaries, and depth $h \ge 4$ of Question 9.2 remains open as explicitly scoped in `TARGET.md` and `PROOF.md` L13.
