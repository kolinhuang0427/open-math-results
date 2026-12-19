# Blind Adversarial Audit Report: `targets/jukna-2013-prob7.11-xor-or-gap/`

- **Auditor:** `@audit-2`
- **Audit UTC:** `2026-12-12T03:02Z`
- **Verdict:** **PASS** (conditional on the explicitly disclosed Nov–Dec 2026 external preprints `openai/math` Family #379 and Tomar `arXiv:2612.00720v5`; all self-contained reductions and OR circuits have 0 defects)
- **Files Audited (strictly blind):** Primary source Jukna–Sergeev (2013) `linear-final.pdf` (§1.2, Obs. 1.2–1.3, eq. (1.9), Thm. 5.12, Problem 7.11 verified via indexed text), external dependency `arXiv:2612.00720v5` (`main.tex` L2338–2598) and `openai/math` `lean/docs/379.md` (L41–46, L83–84), `TARGET.md`, `PROOF.md`, `verify.py`, and Gate 2 receipt `notes/novelty-gate2.md`. Author scratch notes in `notes/` were **not** read.

---

## 1. Primary-Source Fidelity & Dependency Verification

- **Jukna–Sergeev (2013), Problem 7.11 (p. 109):** Exact verbatim match: asks whether matrices $A$ with $\mathrm{XOR}(A)/\mathrm{OR}(A) \to \infty$ exist, and explicitly suggests the intersection matrix $\text{Ð}_n$ as a natural candidate. JS13 §1.2 definitions ($\mathrm{OR}(A), \mathrm{XOR}(A)$ = minimum edges in unbounded-fanin circuits; Obs. 1.2 submatrix monotonicity; Obs. 1.3 fanin-2 conversion $e - v$ gates) verified verbatim.
- **External Dependency Verification (`arXiv:2612.00720v5` & `openai/math` #379):** Directly inspected `main.tex` of `arXiv:2612.00720v5`:
  - `unb:sec-model` (L2394): $C_{\mathbb{F}_2}(T)$ allows outputting constant $0$ at zero gate cost, confirming exact equality $C_{\mathbb{F}_2}(\text{Ð}_n) = C_{\mathbb{F}_2}(\text{Ð}_{n-1}^*)$.
  - `unb:thm-disj` (L2476–2478): confirms $C_{\mathbb{F}_2}(R_r) \ge c_1 n \sqrt{\log_2 n}$ under Hypothesis F (`openai/math` #379).
  - `unb:thm-upper` / `unb:cor-exact`(a) (L2535–2595): confirms $C_{\mathbb{F}_2}(R_r) \le C_\varepsilon n (1 + \log_2 n)^{1/2+\varepsilon}$ unconditionally.
  - `lin:thm-disj`(a)–(b) (L2350–2360): confirms exact constants $4s'(\log(2s')+1)^{4d-2} \ge N^{E_{2d}}$ ($s' = ds$) and depth-2 $8\,\mathrm{size}(D)(\log(4\,\mathrm{size}(D))+1)^6 \ge N^{E_4}$ with $E_m = (1 + \sqrt{(m-1)^2+1})/m$.
  - `openai/math` `lean/docs/379.md` (L41–46, L83–84): confirms both the 2D spectral plane (`EveryField.lean`, `matrix_spectral_plane`) and the single/batched/feedback finite Fourier lower & upper bounds (`ExactFourier.lean`) are formalized in Lean 4 with standard axioms `[propext, Classical.choice, Quot.sound]`. *(Minor note: Tomar's `unb:thm-disj` relies on the list-test lemmas from `ExactFourier` in addition to `matrix_spectral_plane`, both of which are in `openai/math` #379's Lean library.)*

---

## 2. Adversarial Line-by-Line Proof Audit

- **Theorem 1 (Self-Contained Linear-Size OR Circuits, L33–69):**
  - **Part 1 (Depth 4):** Partitioning $[r] = B_1 \sqcup B_2$ ($t_1 = \lfloor r/2 \rfloor$, $t_2 = \lceil r/2 \rceil$) gives Layers 1–4 edge counts $(2n - n_1 - n_2) + \frac{1}{2}(t_1 n_1 + t_2 n_2) + \frac{1}{2}(t_1 n_1 + t_2 n_2) + 2(n_1 - 1)(n_2 - 1) = 4n - 3(n_1 + n_2) + 2 + t_1 n_1 + t_2 n_2 < 4n + \sqrt{2n}\log_2 n$ for all $r \ge 2$, depth $\le 4$, exact correctness by associativity/idempotency of $\vee$. Airtight.
  - **Part 2 (Depth 3):** Balanced 3-way partition $[r] = B_1 \sqcup B_2 \sqcup B_3$ gives $< 3n$ (Layer 1) $+ \sum_{\ell=1}^3 (4^{s_\ell} - 3^{s_\ell})$ (Layer 2, verified exact count of intersecting subset pairs) $+ \le 3n$ (Layer 3) $\le 6n + 3 \cdot 4^{2/3} n^{2/3} < 6n + 9 n^{2/3}$ (handling $s_3 = 0$ at $r = 2$ cleanly), depth $\le 3$. Airtight.
  - **Part 3:** Fanin-2 OR gate conversion ($\le e - v \le e$) via JS13 Obs. 1.3 and $\text{Ð}_{n-1}^*$ restriction via JS13 Obs. 1.2 verified exact.
- **Lemma 2 ($\mathbb{F}_2$ Reductions $\text{Ð}_n \leftrightarrow R_r$, L75–92):**
  - **Part 1:** $R_r = \text{Ð}_n \oplus J_n$ over $\mathbb{F}_2$; adding $s = \bigoplus_T x_T$ ($n - 1$ gates) and $y_S \oplus s$ for $S \ne \emptyset$ ($n - 1$ gates, $y'_\emptyset = s$ or $y_\emptyset = 0$ costing $0$ gates) adds $2n - 2 \le 2n - 1$ fanin-2 gates in both directions. Exact.
  - **Part 2:** Unbounded-fanin to fanin-2 gate conversion gives $C_{\mathbb{F}_2}(A) \le \mathrm{XOR}(A)$ (each gate of fanin $d \ge 2$ uses $d - 1 \le d$ binary gates; fanin $0, 1$ use $0$), and conversely $\mathrm{XOR}(A) \le 2 C_{\mathbb{F}_2}(A)$. Exact.
  - **Part 3:** For $d = 2$, adding $J_n = \mathbf{1}\mathbf{1}^\top$ appends one column to $U$ and one row to $V$, adding exactly $2n$ wires ($\mathrm{size}(D_{R_r}) \le \mathrm{XOR}_2(\text{Ð}_n) + 2n$). For $d \ge 3$, every nonempty row of $\text{Ð}_n$ is distinct and has weight $\ge 2^{r-1} \ge 2$ (so no two outputs share a gate and no nonempty output is an input node); duplicating outputs with outgoing edges into sinks adds $\le s$ wires, and propagating $s_1 \to \dots \to s_{d-1}$ to all $n$ sinks adds $2n + (d - 2)$ wires while preserving depth $d$ and layering. Exact.
- **Theorems 2 & 3 (Main Unbounded-Depth & Constant-Depth Gaps, L97–116):**
  - Unbounded depth: $\mathrm{XOR}(\text{Ð}_n)/\mathrm{OR}(\text{Ð}_n) \ge \frac{c_1 n\sqrt{\log_2 n} - 2n + 1}{4n + \sqrt{2n}\log_2 n} = \Omega(\sqrt{\log n}) \to \infty$, matching $O((\log n)^{1/2+\varepsilon})$ via $\mathrm{OR}(\text{Ð}_n) \ge n - 1$ (distinct nonzero rows) and `unb:cor-exact`(a). Same for $\text{Ð}_{n-1}^*$ and fanin-2 gates.
  - Constant depths $d = 2, 3, 4$: exact exponents $E_4 - 1 = (\sqrt{10}-3)/4 \approx 0.04056$, $E_6 - 1 = (\sqrt{26}-5)/6 \approx 0.01650$, $E_8 - 1 = (\sqrt{50}-7)/8 \approx 0.00888$ verified.

---

## 3. Computational Verification & Gate 2 Novelty

- **Direct Re-Run of `verify.py`:** `.venv/bin/python -B -W error -u targets/jukna-2013-prob7.11-xor-or-gap/verify.py` exited with code `0` (pure integer arithmetic, zero floats, zero `/`), printing `PASS` across $r = 2..8$ ($n = 4..256$) for matrix identity, depth-4 and depth-3 OR DAG bit-parallel simulation, closed-form edge counts, and squared-integer exponent bounds.
- **Gate 2 Novelty (`notes/novelty-gate2.md`):** Checked `2026-12-12T02:50:09Z–02:51:50Z` by `gate2-1`, verdict **PASS** (confirmed neither Tomar `2612.00720v5`, Zhao `zenodo.24544731`, Weisz `zenodo.24647533`, Cruz, nor any of the 43/43 S2 citers of JS13 states or proves Problem 7.11 / $\mathrm{XOR}/\mathrm{OR} \to \infty$ on $\text{Ð}_n$).

---

## 4. What Is Not Established / Dependency Disclosure

- **External unrefereed preprint dependency:** Theorems 2 and 3 depend on Tomar (`arXiv:2612.00720v5`, Dec 10, 2026) and OpenAI (`openai/math` Family #379, Nov 24, 2026; `matrix_spectral_plane` and `ExactFourier` are Lean-4-checked, while Tomar's constant-depth `lin:thm-disj` is a written proof; neither has yet undergone journal peer review). Does not provide an elementary proof of $\mathrm{XOR}(R_r) = \omega(n)$ bypassing Euclidean tensor geometry.
- **Residual $(\log n)^{o(1)}$ factor:** Pinning down the exact polylog exponent between $\Omega(\sqrt{\log n})$ and $O((\log n)^{1/2+o(1)})$ remains open (inherited from `2612.00720v5` §8).

**Conclusion:** Self-contained OR constructions and $\mathbb{F}_2$ reductions are 100% sound, external dependencies are verified verbatim and honestly disclosed, and JS13 Problem 7.11 is cleanly resolved. Ready for Gate 3 freshness check (`<1h`).
