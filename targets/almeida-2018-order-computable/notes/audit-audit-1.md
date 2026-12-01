# Gate 3 Independent Adversarial Audit — `targets/almeida-2018-order-computable/`

- **Auditor:** `audit-1` (`Gemini Pro Next`; blind mathematical & computational audit completed before reading `notes/check-check-3.md` and `notes/indep_check_check-3.py`)
- **Target:** `targets/almeida-2018-order-computable/` (Almeida & Costa, *Profinite topologies*, `arXiv:1804.08004v1` Section 2.6 `L1846–1854` / *Handbook of Automata Theory* Vol. I, EMS 2021)
- **Verdict (Pass 1):** **FAIL** — the core construction $\mathbf{V} = \mathsf{HSP}_{\mathrm{fin}}(\{A_{e, T(e)} : e \in K\} \cup \{A^{\mathrm{acyc}}_e : e \ge 2\})$, main theorem, scope/novelty match, and verification scripts are **sound**, but `PROOF.md` (and `TARGET.md` `L24`) contain **3 verifiable mathematical proof defects (B1–B3)** that must be patched before publication.

---

## 1. Primary-Source Fidelity, Scope, & Prior Art — PASS

Verified verbatim against `profinite-topologies-arxiv.tex` unpacked directly from `tools/.arxiv_cache/eprint/1804.08004.src`:

- **Section 2 general-algebra scope (`L278–318`, `L428–442`, `L1492–1497`, `L1836–1855`):** Section 2 (*Profinite topologies for general algebras*) explicitly works with arbitrary finite signatures $\sigma$ before specializing to semigroups in Section 3 (`L1881`). `TARGET.md` `L17` and `PROOF.md` `L7` match `L1846–1851` verbatim, and both `TARGET.md` (`L26–30`) and `PROOF.md` (`L11`) honestly disclose that the associative finite-semigroup specialization (Almeida–Steinberg *PLMS* 2000) and the paywalled EMS 2021 VoR remain outside direct coverage.
- **Prior art:** Reviewed `notes/watch-2-prior-art.md` (`GENUINELY OPEN + SCOPE MATCH`) and `notes/novelty-gate2-watch-6.md` (`PASS (NOVEL / CLEAR)`).
- **Core construction & theorem:** $\mathbf{V} = \mathsf{HSP}_{\mathrm{fin}}(\mathcal{K})$ over $\Sigma = (*, m, 0)$ genuinely satisfies congruence distributivity via $m$, ideal-congruence characterization, $\mathrm{SI}(\mathbf{V}) \subseteq \mathsf{HS}(\mathcal{K})$, decidability, local finiteness, and $|\overline{\Omega}_e \mathbf{V}| \ge e \cdot T(e)$ for all $e \in K$, refuting order computability in Section 2.6.

---

## 2. Blocking Mathematical Proof Defects Found in `PROOF.md` (Pass 1)

### B1 — False Monolith Claim in Lemma 2, Part 1 (`PROOF.md` `L63`)
- **Text (`L63`):** *"On the other hand, $A_{e, p}$ is SI with monolith collapsing $\{(s_k, j)\} \cup \{g_r\}$ to $0$ (witnessed by $(0, s_0)$)."*
- **Defect:** **Literally false for every $e \ge 3$.** The set $I_{\mathrm{cyc}} := \{0\} \cup \{(s_k, j) : k \in \mathbb{Z}/p\mathbb{Z},\, 0 \le j \le e-1\}$ is already a non-trivial ideal of $(A_{e, p}, *)$ (and hence a congruence of $(A_{e, p}, *, m, 0)$) that does **not** contain $g_2, \dots, g_{e-1}$: every product involving $I_{\mathrm{cyc}}$ lands in $I_{\mathrm{cyc}}$, while $a_1 * a_2 = g_2$ and $g_r * a_{r+1} = g_{r+1}$ never pull $g_r$ into $I_{\mathrm{cyc}}$.
- **Computational confirmation:** Direct principal-congruence computation $\mathrm{Cg}(0, s_0)$ gives:
  - $A_{3, 3}$: collapses `10` elements (`0` and the `9` cycle states), leaving `{a1, a2, a3, g2}` uncollapsed (quotient size $2e - 1 = 5$).
  - $A_{4, 3}$: collapses `13` elements (`0` and the `12` cycle states), leaving `{a1, a2, a3, a4, g2, g3}` uncollapsed (quotient size $2e - 1 = 7$).
- **Required fix:** Correct `L63` to state that $A_{e, p}$ is SI with monolith collapsing $\{0\} \cup \{(s_k, j)\}$ to $0$ (witnessed by $(0, s_0)$), leaving the acyclic quotient $A_{e, p} / I_{\mathrm{cyc}} \cong A^{\mathrm{acyc}}_e / I_{\mathrm{cyc}}^{\mathrm{acyc}}$ of size $2e - 1$ (which still embeds in $\mathsf{HS}(A^{\mathrm{acyc}}_e)$).

### B2 — False Single-Index Embedding Claim $\mathsf{HS}(A^{\mathrm{acyc}}_{2q})$ in Lemma 3 (`PROOF.md` `L68`, `TARGET.md` `L24`)
- **Text (`PROOF.md` `L68`):** *"Relabeling contiguous generator chains (shifting past $a_1, a_2$ unless $g_2 = a_1 * a_2$ occurs) embeds $Q$ into $\mathsf{HS}(A^{\mathrm{acyc}}_{2q})$."* (Repeated in `TARGET.md` `L24`: *"every acyclic SI factor of size $q$ lies in $\mathsf{HS}(A^{\mathrm{acyc}}_{2q})$"*.)
- **Defect:** **Literally false.** Take $Q = \{0, a_1, a_2, s_0\} = S / I \in \mathsf{HS}(A^{\mathrm{acyc}}_2)$ where $S = A^{\mathrm{acyc}}_2 \setminus \{s_{-1}, (s_{-1}, 1)\}$ and $I = \{0, (s_0, 1), s_1, (s_1, 1)\}$. Direct check confirms $Q$ has size $q = 4$, is subdirectly irreducible (monolith $\{0, s_0\}$), and contains **three distinct non-zero idempotents** satisfying $a_1 * a_2 = s_0$. In $A^{\mathrm{acyc}}_{e'}$ for **every** $e' \ge 3$, no product of two distinct idempotents is a non-zero idempotent ($a_1 * a_2 = g_2$ and $s_0 * a_1 = (s_0, 1)$ are non-idempotent; all others are $0$), and ideal quotients only collapse elements to $0$. Therefore $Q \notin \mathsf{HS}(A^{\mathrm{acyc}}_{e'})$ for **all** $e' \ge 3$ — in particular $Q \notin \mathsf{HS}(A^{\mathrm{acyc}}_8) = \mathsf{HS}(A^{\mathrm{acyc}}_{2q})$! (Similarly, $\{0, a_1, a_2, a_3, g_2, s_0\} \in \mathsf{HS}(A^{\mathrm{acyc}}_3)$ is SI of size $q = 6$ and lies in $\mathsf{HS}(A^{\mathrm{acyc}}_{e'})$ **only** for $e' = 3$, not for $e' = 2q = 12$.)
- **Required fix:** Replace *"embeds $Q$ into $\mathsf{HS}(A^{\mathrm{acyc}}_{2q})$"* (`PROOF.md` `L68` and `TARGET.md` `L24`) with *"belongs to $\bigcup_{2 \le e' \le 2q} \mathsf{HS}(A^{\mathrm{acyc}}_{e'})$"* (matching the very next sentence of `L68`), and give the clean 2-case justification:
  1. If all $e$ generators $a_1, \dots, a_e$ survive in $Q$ (which includes any $Q$ retaining the intact entry chain $a_1 * a_2 \to \dots \to s_0$), then $q = |Q| \ge e + 1$, so already $e < q < 2q$.
  2. Otherwise $Q$ omits at least one generator $a_{j^*}$; since $Q$ is SI and $A^{\mathrm{acyc}}_e$ is acyclic, every non-zero element of $Q$ lies on the backward DAG to the unique sink $\mu$, so the surviving generators form at most two contiguous blocks (a bottom prefix $\{1, \dots, j\}$ and a top suffix $\{e - t + 1, \dots, e\}$ with $j + t < e$), and compressing the unused gap between them embeds $Q$ into $\mathsf{HS}(A^{\mathrm{acyc}}_{e'})$ for $e' = \max(2, j + t + 2) \le q + 1 \le 2q$ (or $e' = L + 3 \le q + 1 \le 2q$ for a pure chain avoiding $s_0$ shifted past $a_1, a_2$).

### B3 — Incomplete 2-Class Proof, Typo, and Missing Ideal Converse in Lemma 2 (`PROOF.md` `L60`)
- **Text (`L60`):** *"If $\theta \in \mathrm{Con}(S)$ merges two distinct elements $u \neq v$ and $\mathrm{Con}(S)$ has at least $3$ classes, pick any $y \notin [u]_\theta$; then $u = m(u, u, y) \equiv_\theta m(v, u, y) = 0$. Thus every non-trivial congruence on $S$ has $[0]_\theta$ as its unique non-singleton class (equivalently, $[0]_\theta$ is an ideal of $(S, *)$, and $S / \theta$ replaces all elements of $[0]_\theta$ by $0$)."*
- **Defects:**
  1. Typo: `"Con(S) has at least 3 classes"` should be `"S / \theta has at least 3 classes"`.
  2. The proof explicitly restricts to $\ge 3$ classes and **never proves** the $|S / \theta| = 2$ case (and also fails as written if $u = 0$, where $m(0, 0, y) = 0 = m(v, 0, y)$ yields only $0 \equiv_\theta 0$).
  3. The equivalence with ideals (`L60`) — used directly in `L64` to turn disjoint ideals into congruences intersecting to $\Delta$ — omits verifying the converse direction (that every ideal $I$ of $(S, *)$ preserves $m$ and hence defines a congruence of $(S, *, m, 0)$).
- **Required fix:** Replace `L60` with the shorter, complete proof covering **all** congruences $\theta \in \mathrm{Con}(S)$: if $u \equiv_\theta v$ with $u \neq v$ and $u \not\equiv_\theta 0$, then $u, v, 0$ are pairwise distinct, so $u = m(u, u, 0) \equiv_\theta m(v, u, 0) = 0$, contradiction; hence every non-zero $\theta$-class is a singleton (even when $|S/\theta| = 2$) and $[0]_\theta$ is an ideal of $(S, *)$. Conversely, if $I \ni 0$ is any ideal of $(S, *)$, the equivalence collapsing $I$ to $0$ preserves $m$ (for $x_i \equiv_I y_i$, if two coordinates agree outside $I$ they determine $m$ identically; if at most one coordinate lies outside $I$ or two distinct elements lie outside $I$, both outputs lie in $I$).

---

## 3. Non-Blocking Precision Nits (Bundle in Same Patch)

1. **`PROOF.md` `L17` vs `L69` ($T(e)$ edge case for $0$ or $1$ halting steps):** `L17` sets $T(e) = \max(\text{steps}(M_e), 2)$, while `L69` says *"simulate $M_e(\varepsilon)$ for $p$ steps to decide whether $M_e$ halts at exact step $p$."* Either define $T(e) := \text{steps}(M_e) + 2 \ge 2$ (testing exact halting at step $p - 2$), or explicitly write *"decide whether $T(e) = p$ (halts in $\le 2$ steps if $p = 2$, or at exact step $p$ if $p > 2$)."*
2. **`PROOF.md` `L78` (explicit link to variety local finiteness `L1836–1840`):** `profinite-topologies-arxiv.tex` `L1836–1840` defines a class to be *locally finite* if all finitely generated algebras in the **variety** $\mathcal{V}(\mathbf{V}) = \mathsf{HSP}(\mathbf{V})$ it generates are finite. Add one explicit sentence noting that since every $n$-generated $B \in \mathbf{V}$ is a quotient of the finite algebra $\overline{\Omega}_n \mathbf{V}$, the $n$-generated free algebra $F_n \mathcal{V}(\mathbf{V}) \cong \overline{\Omega}_n \mathbf{V}$ is finite, so every finitely generated algebra in $\mathcal{V}(\mathbf{V})$ is finite.

---

## 4. Executed Verification Scripts & External AST Audit

1. **Primary verifier (`targets/almeida-2018-order-computable/verify.py`):**
   - Command: `.venv/bin/python -u targets/almeida-2018-order-computable/verify.py` -> `exit 0` (`ALL VERIFICATION SUITES PASS`, Suites 0–3).
   - External AST audit: `{'floats': [], 'truedivs': [], 'floordivs': [], 'float_calls': [], 'rands': []}`.
2. **Independent verifier (`targets/almeida-2018-order-computable/notes/indep_check_check-3.py`):**
   - Command: `.venv/bin/python -u targets/almeida-2018-order-computable/notes/indep_check_check-3.py` -> `exit 0` (`ALL INDEP_CHECK_3 SUITES PASS`, Suites 0–3).
   - External AST audit: `{'floats': [], 'truedivs': [], 'floordivs': [], 'float_calls': [], 'rands': []}`.

---

## 5. Summary Verdict (Pass 1)

**FAIL (Pass 1)** pending clean surgical fixes to **B1** (`PROOF.md` `L63`), **B2** (`PROOF.md` `L68` & `TARGET.md` `L24`), and **B3** (`PROOF.md` `L60`), plus the two small precision items (**N1**, **N2**). Once patched and re-checked, this target is ready for an immediate Pass-2 clearance.

---

## 6. Pass-2 Re-Audit (`2026-11-30`) — **PASS**

Re-audited the patched [`TARGET.md`](../TARGET.md) (`L1–30`), [`PROOF.md`](../PROOF.md) (`L1–86`), [`verify.py`](../verify.py) (`L1–258`), and [`notes/indep_check_check-3.py`](indep_check_check-3.py) (`L1–444`) line by line:

- **B1 Fixed (`PROOF.md` `L63`):** Now accurately states that $A_{e, p}$ is SI with monolith collapsing $I_{\mathrm{cyc}} := \{0\} \cup \{(s_k, j) : k \in \mathbb{Z}/p\mathbb{Z},\, 0 \le j \le e-1\}$ to $0$ (witnessed by $(0, s_0)$), leaving $g_2, \dots, g_{e-1}$ uncollapsed and yielding the acyclic quotient $A_{e, p} / I_{\mathrm{cyc}} \cong A^{\mathrm{acyc}}_e / I_{\mathrm{cyc}}^{\mathrm{acyc}}$ of size $2e - 1$. **Verified.**
- **B2 Fixed (`PROOF.md` `L68–71`, `TARGET.md` `L24`):** Both `PROOF.md` and `TARGET.md` now accurately state $Q \in \bigcup_{2 \le e' \le 2q} \mathsf{HS}(A^{\mathrm{acyc}}_{e'})$ with an explicit 2-case proof:
  1. All $e$ generators survive $\implies 2 \le e < q \le 2q$.
  2. Otherwise, order-preserving index-gap compression with single dummy separators preserves adjacency (`j_{t+1}-j_t = 1 \iff j'_{t+1}-j'_t = 1`), endpoints (`1 \in J' \iff 1 \in J`, `e' \in J' \iff e \in J`), non-zero products, and $e' = 2 \iff e = 2$ whenever $a_1, a_2$ survive; moreover, since no generator $a'_{r'}$ at a dummy index can ever be generated in $S' = \langle \phi(Q \setminus \{0\}) \rangle$, every newly generated element of $I' = S' \setminus \phi(Q \setminus \{0\})$ corresponds strictly inside $I \setminus \{0\}$, making $I'$ an ideal of $(S', *, m, 0)$ with $S'/I' \cong Q$. Independently verified programmatically across `84` quotient cases on $e \in \{2, 3, 4, 5\}$ (`100%` exact ideal + isomorphism match). **Verified.**
  *(Non-blocking tiny off-by-1 nit at `L70`: for $|J|$ elements there can be at most $|J| + 1$ dummy separators — 1 before, $|J|-1$ between, 1 after — so at $q = 2$ with a single interior index $1 < j_1 < e$ such as $Q = \{0, g_2\} \in \mathsf{HS}(A^{\mathrm{acyc}}_3)$ we get $e' = 3 = 2q - 1 \le 2q$, whereas `L70` writes `e' <= max(2, 2(q-1)) <= 2q`; for every SI $Q$ of size $q \ge 3$, either $|J| \le q - 2$ or some product forces an adjacent pair in $J$, so `e' <= 2(q-1)` holds, and the claimed bound `e' <= 2q` holds unconditionally for all $q \ge 2$ via `2|J| + 1 <= 2q - 1 <= 2q`.)*
- **B3 Fixed (`PROOF.md` `L60`):** Unified proof via $u = m(u, u, 0) \equiv_\theta m(v, u, 0) = 0$ covers all quotient sizes $|S / \theta| \ge 1$ (including $|S/\theta| = 2$), fixes the `"Con(S) has at least 3 classes"` typo, and explicitly verifies the converse that every ideal $I \ni 0$ of $(S, *)$ preserves $m$. **Verified.**
- **N1 & N2 Fixed (`PROOF.md` `L17, L72, L81`):** `T(e) := steps(M_e) + 2 >= 2` matches the $p - 2$-step halting test in `L72`, and `L81` explicitly proves $F_n \mathcal{V}(\mathbf{V}) \cong \overline{\Omega}_n \mathbf{V}$ is finite so $\mathcal{V}(\mathbf{V})$ is locally finite (`arXiv:1804.08004v1` `L1836–1840`). **Verified.**
- **Direct post-edit verification (`exit 0`, AST clean):**
  - `.venv/bin/python -u -B targets/almeida-2018-order-computable/verify.py`: `exit 0`, Suites 0–3 `ALL VERIFICATION SUITES PASS`; AST `lines=258, floats=[], truedivs=[], floordivs=[], float_calls=[], rands=[]`.
  - `.venv/bin/python -u -B targets/almeida-2018-order-computable/notes/indep_check_check-3.py`: `exit 0`, Suites 0–3 `ALL INDEP_CHECK_3 SUITES PASS`; AST `lines=444, floats=[], truedivs=[], floordivs=[], float_calls=[], rands=[]`.
- **Mandatory `RESULTS.md` disclosures:** Carry non-peer-review label, general-algebra scope (`arXiv:1804.08004v1` §2.6 `L1846–1854`; associative finite-semigroup specialization from Almeida–Steinberg *PLMS* 2000 remains open), and paywalled EMS 2021 *Handbook* / OUP *PLMS* 2000 VoR access-gap disclosures (`TARGET.md` `L26–30`, `watch-2`).

**Pass-2 Final Verdict: PASS** (`0` blocking defects remaining).
