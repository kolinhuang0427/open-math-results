# Blind Adversarial Audit: `atserias-balcazar-piceno-1501.04826-high-threshold-entailment`

- **Auditor:** `audit-1` (blind audit; prior notes in `notes/` were intentionally not read)
- **Round:** **R1** (assigned `#1818`)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **`PASS`** *(0 blocking defects; 4 minor non-blocking exposition/hygiene nits)*
- **Classification Label:** **written proof, internally audited**
- **Verification Command:** `.venv/bin/python -B -W error -u targets/atserias-balcazar-piceno-1501.04826-high-threshold-entailment/verify.py` (exit `0`)
- **Summary:** Completely settles both open questions in §7 (Closing remarks, p. 10:28) of Atserias, Balcázar, and Piceno (*LMCS* **15**(1:10), 2019; `arXiv:1501.04826v5`; precursor *LICS 2015*): (1) high-threshold relative entailment ($\gamma \in (0, 1)$, $\gamma \ge (k - 1)/k$) is in $\mathsf{P}$ via an iterative shrinking fixed-point algorithm running in strongly polynomial time $O(k^2 s)$ and returning the unique inclusion-maximum witness $S^*$ whenever $Y_0 \not\subseteq \overline{X_0}$; (2) conditions (a)–(c) of Theorem 5.3 alone do **not** guarantee proper entailment (explicit $k = 3, \gamma = 2/3$ and minimal $k = 2, \gamma = 1/2$ counterexamples); and (3) proper entailment is nevertheless also in $\mathsf{P}$ in $O(k^3 s)$ time via $k + 1$ calls to Algorithm 1. Every proof step is airtight and independently verified on `1,000` random instances (`n <= 6, k <= 6`) plus cascading multi-round shrinkage chains.

---

## 1. Primary Source Verification (*LMCS* **15**(1:10), 2019, `doi:10.23638/LMCS-15(1:10)2019`)

Downloaded the canonical VoR PDF directly from `https://lmcs.episciences.org/3791/pdf` (`452,166` bytes, `30` pages; SHA-256 `68cffd08770c3ac913d9da87fd66f6ab10d44218ee03f8680eabfa7b708aa626`, matching `TARGET.md` line 16 byte-for-byte) and inspected all 30 pages (text of pp. 10:1–10:30 plus high-resolution page images of pp. 10:20, 10:21, and 10:28 to verify all closure overlines):

- **Bibliographic data (pp. 10:1, 10:30):** Albert Atserias, José L. Balcázar, and Marie Ely Piceno, *Relative Entailment Among Probabilistic Implications*, *Logical Methods in Computer Science* **15**(1:10), 2019, pp. 10:1–10:30 (`Submitted Jul. 17, 2017; Published Feb. 06, 2019`; `CC BY 4.0`, p. 10:30; journal extension of *LICS 2015*, pp. 621–632, `doi:10.1109/LICS.2015.63`).
- **Definitions & Invoked Theorems (verbatim correspondence):**
  - Proper entailment (§2.2, p. 10:9 & Prop. 2.2, p. 10:10): $\Sigma \models_\gamma X_0 \to Y_0$ holds while no proper subset $\Gamma \subsetneq \Sigma$ entails $X_0 \to Y_0$ (indexed by $L \subseteq [k]$). Matches `PROOF.md` line 48 & Corollary 1.
  - Dual-LP characterization (Theorem 3.7, p. 10:13, cited as `th:mainLP`) and empty-antecedent reduction (Proposition 4.2, p. 10:18, cited as `prop:emptyantec`). Exact match.
  - Enforcing homogeneity (Definition 5.1, p. 10:20) and High-threshold characterization (Theorem 5.3, p. 10:21, cited as `th:mainHGnew`): for $\gamma \in (0, 1)$ with $\gamma \ge (k - 1)/k$ ($k \ge 1$), $\mathcal{B}, X_1 \to Y_1, \dots, X_k \to Y_k \models_\gamma X_0 \to Y_0$ iff either $Y_0 \subseteq \overline{X_0}$, or $\exists \emptyset \neq L \subseteq [k]$ with (a) $\{X_i \to Y_i : i \in L\}$ enforces homogeneity for $\mathcal{B}$, (b) $\bigcup_{i \in L} X_i \subseteq \overline{X_0} \subseteq \overline{\bigcup_{i \in L} X_i Y_i}$, and (c) $Y_0 \subseteq \bigcap_{i \in L} \overline{X_0 Y_i}$. Exact match (all overlines verified visually on p. 10:21).
- **Verbatim Open Questions (§7 Closing remarks, p. 10:28):**
  - **Question 1:** *"It does show, however, that the general problem in the case of $\gamma \ge (k - 1)/k$ is in NP. This does not seem to follow from the linear programming characterization by itself, let alone the definition of entailment. But is it NP-hard? Or is there an algorithm that is polynomial in both $k$ and $n$?"*
  - **Question 2:** *"However, we do not know if this gives a characterization of proper entailment. In other words, we do not know if conditions (a), (b) and (c), by themselves, guarantee proper entailment. The proof of the direction (3) to (1) in Theorem 5.3 does not seem to give this, and we suspect that they do not. If they did, we would get an algorithm to check for proper entailment that is polynomial in both $n$ and $k$."*
  Both match `TARGET.md` lines 31–35 verbatim (with `Theorem~\ref{th:mainHGnew}` = Theorem 5.3).

---

## 2. Mathematical Proof Audit

- **Lemma 1 (Linear-Time Horn Closure, `PROOF.md` lines 50–60) — SOUND:**
  - Standard Dowling–Gallier counter/queue forward chaining after $O(s_{\mathcal{H}})$ marker-array deduplication (allocating the size-$n$ array once in $O(n) \le O(s_{\mathcal{H}})$ and resetting only touched entries). Invariant $\mathrm{rem}[h] = |A_h \setminus P|$ and $O(s_{\mathcal{H}})$ complexity are airtight.
- **Theorem 1 (Algorithm 1 — Question 1 in $\mathsf{P}$, `PROOF.md` lines 64–95) — SOUND:**
  - **Completeness & Maximum Witness:** Any non-empty $L$ satisfying (a)–(c) obeys $L \subseteq S_0$ by (b)–(c). Inductively, if $L \subseteq S_r$ and $j \in L$, then $Z := \mathrm{cl}_{\mathcal{H}(L)}(X_j)$ is $\mathcal{B}$-closed, satisfies every $X_i \Rightarrow Y_i$ ($i \in L$), and covers $X_j$, so homogeneity (a) forces $U_L \subseteq Z$; by (b) and monotonicity, $X_0 \subseteq \overline{X_0} \subseteq \overline{U_L} \subseteq Z = \mathrm{cl}_{\mathcal{H}(L)}(X_j) \subseteq \mathrm{cl}_{\mathcal{H}(S_r)}(X_j)$, giving $j \in S_{r+1}$. Hence $L \subseteq S^*$, $S^* \neq \emptyset$, and $X_0 \subseteq \overline{U_L} \subseteq \overline{U_{S^*}}$, so Step 4 returns `YES`.
  - **Soundness:** If Step 4 returns `YES` ($S^* \neq \emptyset$, $X_0 \subseteq \overline{U_{S^*}}$), then (b) and (c) follow directly from $S^* \subseteq S_0$ and idempotency of $\overline{\,\cdot\,}$. For (a), any $\mathcal{B}$-closed $Z = \overline{Z}$ that is $\mathcal{H}(S^*)$-closed and covers some $X_j$ ($j \in S^*$) satisfies $X_0 \subseteq \mathrm{cl}_{\mathcal{H}(S^*)}(X_j) \subseteq Z$ (by fixed-point property of $S^*$), hence $\overline{X_0} \subseteq Z$, hence $X_i \subseteq \overline{X_0} \subseteq Z$ for all $i \in S^* \subseteq S_0$, hence $X_i Y_i \subseteq Z$ for all $i \in S^*$.
  - **Edge cases & Runtime:** $X_0 \subseteq \overline{\emptyset}$, $Y_0 = \emptyset$, $k = 0$, $\gamma = 1$, and duplicate rules all work seamlessly. At most $k + 1$ shrinking iterations $\times$ at most $k$ calls to Lemma 1 of size $\le s$ yields $O(k^2 s)$ strongly polynomial time (independent of $\gamma$).
- **Theorem 2 (Question 2 — NO, `PROOF.md` lines 113–138) — SOUND:**
  - Primary counterexample ($U = \{A, B, C, D, E\}$, $\mathcal{B} = \emptyset$, $k = 3$, $\gamma = 2/3$, $r_1: A \to BC$, $r_2: A \to BD$, $r_3: A \to BE$, $ACD \to B$): conditions (a)–(c) hold for $L = \{1, 2, 3\}$; algebraic inequality $(1 - \gamma)a - \gamma d = (1 - \gamma)(a - d) - (2\gamma - 1)d \ge (2\gamma - 1)((1 - \gamma)S - d) \ge 0$ cleanly proves $\{r_1, r_2\} \models_\gamma ACD \to B$ for all $\gamma \in [1/2, 1)$; explicit datasets $\mathcal{D}_1, \mathcal{D}_2, \mathcal{D}_3$ refute singleton entailment at $\gamma = 2/3$. (See Nit 2 for scaling to arbitrary $\gamma \in (0, 1)$.)
  - Minimal counterexample ($k = 2, \gamma = 1/2$: $r_1: A \to BC, r_2: A \to BD, AC \to B$): (a)–(c) hold for $\{1, 2\}$, while $\{r_1\} \models_\gamma AC \to B$ for all $\gamma \in (0, 1)$.
- **Corollary 1 (Proper Entailment in $\mathsf{P}$, `PROOF.md` lines 142–157) — SOUND:**
  - Monotonicity reduces properness to checking $[k]$ (`YES`) and each $[k] \setminus \{m\}$ (`NO`); for $k \ge 2$, $\gamma \ge (k - 1)/k > (k - 2)/(k - 1)$ guarantees Theorem 5.3 and Algorithm 1 apply to every $(k - 1)$-subset at the exact same $\gamma$, giving $O(k^3 s)$ total time. Sharp counterpart remark (proper $\iff$ inclusion-minimal among non-empty sets satisfying (a)–(c)) verified in both directions.

---

## 3. Minor Nits & Gate 3 Notes (Non-Blocking)

1. **Remark 1 inequality vs. equality (`PROOF.md` line 108):** In Remark 1 (self-contained check of Theorem 5.3 `(3) ⇒ (1)`), the $W_Z = \emptyset, X_0 \subseteq Z$ subcase writes *"LHS $= -\gamma = w_Z(X_0 \to Y_0)$"*. If $Y_0 \subseteq Z$ (e.g., $r_1: A \to BC$, $X_0 \to Y_0: A \to B$, $Z = \{A, B\}$), then $w_Z(X_0 \to Y_0) = 1 - \gamma > -\gamma$; thus `=` should be `\le` (matching `lmcs3791.pdf` p. 10:22 Subcase 1's `$-\gamma \le w_Z(X_0 \to Y_0)$`). Purely in an auxiliary remark; does not affect Theorems 1–2 or Corollary 1.
2. **Theorem 2 singleton-refutation scaling (`PROOF.md` line 132):** The parenthetical *"or any $\gamma \in (0, 1)$"* holds by scaling the multiplicity $2$ of $X_i Y_i$ in $\mathcal{D}_i$ to $\lceil \gamma / (1 - \gamma) \rceil$ (or directly by Theorem 4.1 since $ABCD \not\subseteq X_i Y_i$); the stated multiplicity-$2$ datasets directly refute $\gamma \le 2/3$.
3. **`TARGET.md` file SHA-256s & VoR theorem numbering:** `TARGET.md` omits SHA-256 hashes of `PROOF.md` and `verify.py` (recorded below), and uses arXiv LaTeX labels (`th:mainHGnew`, `th:mainLP`, `prop:emptyantec`, `L3067–3104`) instead of published VoR numbering (Theorem 5.3 p. 10:21, Theorem 3.7 p. 10:13, Proposition 4.2 p. 10:18, §7 p. 10:28).
4. **`verify.py` `self_audit`:** Checks `float` constants and `__import__` but not `complex` constants or `eval`/`exec` (manual audit of all `573` lines confirms pure exact integer/set logic with zero floats, complex literals, or dynamic calls).
5. **Gate 3 novelty note (disjoint from G2 `watch-1`):** `TARGET.md` line 55 notes `OA filter=cites` returned `429` for `LMCS 15(1:10)` (`cited_by_count = 2`); Gate 3 (disjoint from `watch-1`) should verify all citers of both `10.23638/LMCS-15(1:10)2019` and `10.1109/LICS.2015.63` plus `arXiv`/`web` for 2019–2026 literature.

---

## 4. SHA-256 Hashes & Line Counts

```text
e80f77be50f9d87ecb000f54d001b72471e47f965841094c99891fb29f0c905a  targets/atserias-balcazar-piceno-1501.04826-high-threshold-entailment/TARGET.md  (66 lines)
34f6504d0ec8d6222234a558128b33edab7dec3d59e132305ffce330ec5bd35e  targets/atserias-balcazar-piceno-1501.04826-high-threshold-entailment/PROOF.md   (172 lines)
d6ba6b9cabed368b8ec3d960d83ef6b1e38f010737b9648ebb753f9843fd8d36  targets/atserias-balcazar-piceno-1501.04826-high-threshold-entailment/verify.py  (573 lines)
68cffd08770c3ac913d9da87fd66f6ab10d44218ee03f8680eabfa7b708aa626  /Users/kolin/.gemini/antigravity/brain/81449e96-34c2-4326-ab60-eeef2ac2617a/scratch/lmcs3791.pdf
```

---

## 5. Target `verify.py` Execution (Verbatim)

- **Command:** `.venv/bin/python -B -W error -u targets/atserias-balcazar-piceno-1501.04826-high-threshold-entailment/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 nodes=4473 | LMCS3791_OK trials=400 yes=253 no=147 non_proper_sstar=14 q2_k3_k2=PASS edge_cases=PASS
```

---

## 6. Independent Clean-Room Checks (Verbatim)

Executed an independent inline Python check (`.venv/bin/python -B -W error -u`) testing: (1) a 4-round cascading shrinkage chain (`r0..r3` fails, closing the cycle with `r4` succeeds with $S^* = \{0..4\}$); (2) `1,000` random instances (`2 <= n <= 6`, `1 <= k <= 6`, `0 <= |B| <= 4`) cross-checking Algorithm 1, maximum-witness inclusion $L \subseteq S^*$, and Corollary 1 properness against exhaustive $2^k$-subset enumeration using Lemma 5.5's Horn characterization of homogeneity (`26` multi-witness instances, `0` mismatches).

- **Exit code:** `0`
- **Verbatim stdout:**

```text
CLEANROOM_LMCS3791_OK checked=1000 multi_wit=26 chain_cycle=OK
```

---

## 7. Non-Claims

- `TARGET.md`, `PROOF.md`, and `verify.py` were **not** modified; nothing was published or committed.
- Prior notes in `notes/` were **not** read or audited.
- The intervening threshold regime $0 < \gamma < (k - 1)/k$ ($k \ge 3$) and complexity of computing $\gamma^*$ are not claimed or audited.
- Exhaustive Gate 3 novelty clearance rests with a watcher disjoint from G2 `watch-1`.
- This audit is a blind mathematical and computational audit, not a formal Lean proof or external peer review.
