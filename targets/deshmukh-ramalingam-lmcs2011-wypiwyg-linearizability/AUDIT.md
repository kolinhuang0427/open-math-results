# Pass-2 Independent Blind Audit: `deshmukh-ramalingam-lmcs2011-wypiwyg-linearizability`

- **Verdict (Pass 2):** `PASS` (`blockers=0`, `nits=2`)
- **Audit History:** Pass 1 `NEEDS_REVISION` (`blockers=2`, `nits=3`) $\to$ Pass 2 `PASS` (`blockers=0`, `nits=2`).
- **Audited File SHA-256 Prefixes (exact):**
  - `TARGET.md`: `94627a14` (`94627a14c544048478c6c0cf7556d31de707cef86ce1500dd73d4f0f7668680a`, `40` lines)
  - `PROOF.md`: `a242cb7f` (`a242cb7f1259f0b8c6d38286d735a09fc90c65f2799b3cfd2099afc0f31a0420`, `164` lines)
  - `verify.py`: `057f3e04` (`057f3e04f76688971361384bf918373ae40c85e453950e9f4183ac61048de312`, `1022` lines, unchanged)
- **Primary Source:** Jyotirmoy Deshmukh, G. Ramalingam, Venkatesh-Prasad Ranganath, and Kapil Vaswani, *Logical Concurrency Control from Sequential Proofs*, *LMCS* **7**(3:10):1–29, 2011 (`doi:10.2168/LMCS-7(3:10)2011`, VoR PDF SHA-256 `d4a9d77d...`, `29` pp., `CC-BY-ND 2.0` p. 29 footer).

---

## 1. Resolution of Pass-1 Blockers and Nits

Independently re-read `TARGET.md` (`40` lines) and `PROOF.md` (`164` lines) in full, verified all SHA-256 digests, re-executed `verify.py` under `PYTHONHASHSEED=1, 2`, and re-ran full hygiene and math-delimiter checks.

| Pass-1 Item | Requirement | Pass-2 Verification Result | Status |
| --- | --- | --- | --- |
| **Blocker B1** | Qualify Theorem 1 headlines (`PROOF.md` line 13, `TARGET.md` line 38) for degenerate Case 2 ($\mathcal{P}(w_m)^* = \emptyset$); tighten Case 2 with $\mathrm{wlp}(p_Q, \bot)$ constancy and input-parameter-only return values; note Case 2 in Section 1.3 (`wp_tot`) | `TARGET.md` (line 38) and `PROOF.md` (Main Results line 13, Lemma part 2 line 87, Case 2 line 123, Section 1.3 line 128, Section 1.4 line 132) all cleanly distinguish $\mathcal{P}(w_m)^* \neq \emptyset$ (branch agreement & permutation property in Lemma 6.2 hold) from degenerate $\mathcal{P}(w_m)^* = \emptyset$ (explicit 2-procedure `void` example where permutation fails yet observational equivalence & linearizability hold trivially via $\mathrm{wlp}(p_Q, \bot) \equiv \bot$ and $\mathrm{wlp}(p_Q, exp = d_0) \equiv \top$ constancy across global states, handling parameter-returning procedures like `Q(int a) { return a; }`) | RESOLVED |
| **Blocker B2** | Strip internal `## Prior-Work & Novelty Receipt` section from `TARGET.md` (`0` non-exempt internal leaks) | Section completely removed (`TARGET.md` now `40` lines); zero internal pipeline leaks remain outside exempt YAML frontmatter `status:`/`owner:` | RESOLVED |
| **Nit N1** | Quote Section 6.1 Footnote 3 verbatim in `TARGET.md` | Exact character-for-character verbatim Footnote 3 excerpt added at `TARGET.md` lines 31–33 | RESOLVED |
| **Nit N2** | Align Fig. 4 concurrent/sequential branch direction in `PROOF.md` §1.4 line 132 and note `ReduceX` has no `return` statement | Line 132 cleanly updated (`ReduceX` has no `return` statement; exit predicate from `ensures x < y`; concurrent thread takes `x < y` while sequential projection takes `x >= y`) | RESOLVED |
| **Nit N3** | Cite Section 3.1 p. 11 never-falsified lock elimination (and reader-writer locks pp. 11–12) in `PROOF.md` §2.2 line 154 | Explicitly cited at `PROOF.md` line 154 | RESOLVED |

---

## 2. Mathematical Soundness Summary

- **Theorem 1 (Section 6.4 Conjecture, VoR PDF p. 25 — `TRUE`):**
  - Case 1 ($\mathcal{P}(w_m)^* \neq \emptyset$): Pulling any $r \in \mathcal{P}(w_m)^*$ and $\neg r \in \mathcal{P}(w_m)^*$ backward via `wlp` along $p_1$ (indexed by step position for loops) yields positive Boolean formulas $\psi_a^\pm$ over $\mathcal{P}(w_a)^*$; assuming $(\sigma'_k, t) \models \neg c$ forces $(\sigma_j, t) \models \psi_0^+ \wedge \psi_0^-$ by monotonicity, which propagates along $p_1$ via interference-freedom and `wlp` semantics to the contradiction $r \wedge \neg r$. Replaces the branch-condition step of Lemma 6.2 (VoR PDF p. 24), preserving both branch agreement and the permutation property.
  - Case 2 ($\mathcal{P}(w_m)^* = \emptyset$): `wp`-closure across $\mathit{exit}_P \to q$ makes every concrete predicate in $\mathcal{P}(q)^*$ constant on global states; pulling $\bot$ and $exp = d_0$ backward along any feasible path $p_Q$ from $(\sigma_g, \vec{a})$ shows $p_Q$ is enabled and returns $d_0$ from every global state, so return values depend solely on input parameters and linearizability holds trivially.
  - Section 1.3 (`wp_tot` variant): Airtight under its explicit terminating else-branch assumptions, with Case 2 explicitly noted.
  - Independent existing-proof subtlety disclosure (Lemma 6.2 quiescent-switch paragraph, VoR PDF p. 24) and negation-closure role remain transparent and accurate.
- **Theorem 2 (Section 6.1 Footnote 3, VoR PDF p. 16):**
  - Reading A (specification-level linearizability — `TRUE`): Airtight under Section 6.1.1 (VoR PDF p. 17).
  - Reading B (implementation-level atomicity / cumulative effects — `FALSE`): Refuted by `Toggle()` (`mayFalsify = empty`, zero locks by Section 3.1 p. 11, concurrent `(0, 0)` impossible sequentially).

---

## 3. Mechanized Verification Audit (`verify.py`)

Re-executed `.venv/bin/python -u -B -W error targets/deshmukh-ramalingam-lmcs2011-wypiwyg-linearizability/verify.py` under `PYTHONHASHSEED=1` and `2`:

- **SHA-256:** `057f3e04f76688971361384bf918373ae40c85e453950e9f4183ac61048de312` (`sha8=057f3e04`, byte-identical to Pass 1).
- **Metrics:** `1022` lines, `7583` AST nodes, `fdiv=0`, `RC=[0, 0]`, `DET=BYTE_IDENTICAL`, `0` `__pycache__`.
- **Stdout:**
  - `SUITE1_CLOSED_LIBS=PASS libs=7 visited=144 branch_checks=30`
  - `SUITE2_TOGGLE=PASS mayFalsify=0 seq_outs=2 conc_00_reachable=True spec_ok=True`
  - `SUITE3_NEG_WPTOT=PASS nc1_no_neg_flip=OK nc2_nolock_nl=OK nc3_toggle_lock=OK wp_tot_checks=28`
  - `AST_AUDIT=PASS imports=ast,signal,sys nodes=7583 div=0 pow=0 float=0 cli=0`
  - `OVERALL=PASS`
- **Rule compliance:** Strict `{ast, signal, sys}` imports only, zero `ImportFrom`, zero `/`, `//`, `**`, `float`, `complex`, `pow`, `random`, `eval`, `exec`, `input`, or `argv`, `signal.alarm(30)` active, single `open(__file__)` self-audit, zero tautological stubs.

---

## 4. Residual Non-Blocking Nits (`2`, Cosmetic Only)

- **Blockers:** `0`.
- **Nits (`2`):**
  1. **[P2-N1 — `PROOF.md` Section 3 Summary table, line 162]:** The condensed first row of the summary table still reads *"Branch agreement (and the permutation property) still holds in Lemma 6.2 under both `wlp` and `wp_tot`"* without repeating the *"whenever $\mathcal{P}(w_m)^* \neq \emptyset$ (and linearizability holds trivially when $\mathcal{P}(w_m)^* = \emptyset$)"* qualification already stated in `Main Results`, the Lemma, Case 2, Section 1.3, Section 1.4, and `TARGET.md`.
  2. **[P2-N2 — `PROOF.md` Case 2, line 123]:** Writes *"Pulling both $\bot$ ... and `ret' == d_0` backward"* where `ret' == ret` instantiated at `ret' = d_0` is `ret == d_0` (immediately clarified by $\mathrm{wlp}(p_Q, exp = d_0)[\vec{x} \mapsto \vec{a}] \equiv \top$ in the following sentence).

---

## 5. Hygiene & Regression Lint Summary

- **Absolute host paths:** `0` across `TARGET.md`, `PROOF.md`, `verify.py`, and `AUDIT.md`.
- **Local file-URI links:** `0` across all four files.
- **Raw TeX/source file references:** `0` across all four files.
- **Stray at-signs:** `0` across all four files.
- **Internal pipeline leaks:** `0` across all four files (exempt YAML frontmatter `status:`/`owner:` in `TARGET.md` untouched).
- **Math delimiters (`$` / `$$`):** Balanced across `TARGET.md` (`0` `$$`, `6` `$`), `PROOF.md` (`16` `$$`, `686` `$`), and `AUDIT.md`.
- **Bytecode cache (`__pycache__`):** `0`.

**Pass-2 Final Verdict:** `PASS` (`blockers=0`, `nits=2`).
