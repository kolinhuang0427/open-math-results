# Independent Blind Pro Audit — R1 (`bouchy-0911.3405-3-purely-dcm-undec`)

- **Auditor:** `audit-1` (Gemini Pro Next / `auto`, strictly blind: `targets/bouchy-0911.3405-3-purely-dcm-undec/notes/` was **not** read)
- **Date (UTC):** 2026-12-29
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Verification Command:**
  - `python3 -W error targets/bouchy-0911.3405-3-purely-dcm-undec/verify.py` (`EXIT=0`, `ALL_CHECKS_PASSED`)
  - `.venv/bin/python -B -W error -u targets/bouchy-0911.3405-3-purely-dcm-undec/verify.py` (`EXIT=0`, `ALL_CHECKS_PASSED`)

---

## 1. Audited Artifact & Primary-Source SHA-256 Digests

| File | SHA-256 |
|---|---|
| `targets/bouchy-0911.3405-3-purely-dcm-undec/TARGET.md` | `cd50bc4e7ecefb1d02879a1c25c7afc9205b063d93e0323fd7db69216265af56` |
| `targets/bouchy-0911.3405-3-purely-dcm-undec/PROOF.md` | `c941c65b4b28629c46b9fc49073c0828d700104876376048bdba0f421e449b85` |
| `targets/bouchy-0911.3405-3-purely-dcm-undec/verify.py` | `c59f81da02877aff89a131840710c3a8188e9d070d9d078529b6705b65d99ce0` |
| Primary source `arXiv:0911.3405v1` tarball (`0911.3405v1.src`, EPTCS 10 VoR) | `e28a29afc64a6626b37cb3838aeb653dcec5895889479ec55c6bdcc31c2a052a` |
| Primary source `arXiv:0911.3405v1` PDF (`0911.3405v1.pdf`, 20 pp., EPTCS 10, pp. 3–22) | `917924e19918f8479c074ad3abeca63cd5dd5b4d602c7f7022112a8f4b057a95` |
| Journal version OA deposit *TCS* **542** (2014), pp. 17–31 (`hdl.handle.net/11311/960199`, `tcs2014_polimi.pdf`, 15 pp.) | `0e8b253747b47078437a08dd573b8d7c4cfddb130cf03c6864eadf077bb5aa03` |

---

## 2. Primary-Source Fidelity & `CHARTER.md` L15 Assessment

Every definition, line reference, and open-problem quotation in `TARGET.md` and `PROOF.md` was checked directly against the downloaded `arXiv:0911.3405v1` LaTeX source (`defs.tex`, `decid.tex`, `intro.tex`, `mixed.tex`, `conclu.tex`, `appendix.tex`, `eptcsdata.tex`) and rendered PDF (`EPTCS 10, 2009, pp. 3–22`, `doi:10.4204/EPTCS.10.1`), and cross-checked against co-author Pierluigi San Pietro's open-access repository copy of the expanded 2014 journal version (*Theoretical Computer Science* **542**, July 2014, pp. 17–31, `doi:10.1016/j.tcs.2014.04.029`, `re.public.polimi.it/bitstream/11311/960199/3/...`):

1. **Exact Open Problem (`decid.tex:4, 40–65`; PDF p. 11 / printed p. 13; unchanged in *TCS* 2014 p. 8 / printed p. 24):**
   - The classification table of state reachability (`"?"` = unknown, `"U"` = undecidable, `"D"` = decidable, `"C"` = computable binary reachability) lists row `purely dense-choice`, `3` counters, Column 2 `bounded k-DCM` as **`?`** (`decid.tex:52`).
   - Surrounding text at `decid.tex:65` matches `TARGET.md` verbatim: *"Notice that the seven open problems could be solved by only two or three proofs that subsume other results. However, the intuitions about 1 or 4 counters do not fit the case of 2 or 3 counters, and the proof techniques get even more complex when we use $k$-testable counters."*
   - `conclu.tex:15` (and *TCS* 2014 §6 p. 15) explicitly reaffirms that the missing items in the table remain open.
   - Prior `Proposition 3.1` (`prp:undec`, `decid.tex:90–101`; *TCS* 2014 Prop. 3.1 p. 9) establishes undecidability for **4** purely dense-choice `1`-bounded `1`-testable counters (two counters storing a fixed $\delta_0$, two storing $k_1\delta_0, k_2\delta_0$).
   - **L15 Completeness:** Cell `(3, 2)` is one of the primary source's explicitly named standalone open problems (yes/no decidability for a fixed finite model class, not a numerical record or parametrized step). Settling cell `(3, 2)` as **`U`** is a complete settlement of that exact open problem.

2. **Exact Formal DCM Semantics (`defs.tex:122–156, 276, 394–397`; `decid.tex:71–78`):**
   - **Syntax (`Def. 2.4`, `defs.tex:122–128`; *TCS* 2014 `Def. 2.5` p. 5):** $\mathcal{M} = \langle S, T \rangle$ with $s_{\mathrm{fin}} \in S$, $T \subseteq S \times \Sigma \times S$, $\Sigma = (G \times \mathbb{Z} \times A)^n$ (*TCS* 2014: $G^n \times \mathbb{Z}^n \times A^n$), $A = \{1, \Delta\}$.
   - **Integer factors $\boldsymbol{\lambda} \in \mathbb{Z}^n$ (`defs.tex:131–132`; *TCS* 2014 p. 5):** Explicitly permits arbitrary fixed integers $\lambda_i \in \mathbb{Z}$, illustrated verbatim in **both** 2009 and 2014 by `x > 0 ∧ x := x + 3δ` ($\lambda_i = 3, a_i = \Delta$).
   - **Transition semantics (`Def. 2.5`, `defs.tex:142–156`; *TCS* 2014 `Def. 2.6` p. 5):** $C = S \times \mathbb{R}_+^n$; $(s, \mathbf{x}) \xrightarrow{\mathbf{g}, \boldsymbol{\lambda}, \mathbf{a}} (s', \mathbf{x}')$ iff $(s, (\mathbf{g}, \boldsymbol{\lambda}, \mathbf{a}), s') \in T$ and $\exists \delta \in \mathbb{R}$ with $0 < \delta < 1 \land \mathbf{x} \models \mathbf{g} \land \mathbf{x}' = \mathbf{x} + \boldsymbol{\lambda}\mathbf{u}$, where $\mathbf{u} = \mathbf{a}[\Delta \leftarrow \delta]$. A single $\delta \in (0, 1)$ is shared across all counters on a transition (also confirmed in `intro.tex:93–94` and `fig:copy/add/minus`). Zero-effect transitions ($\boldsymbol{\lambda} = \mathbf{0}$) are explicitly used throughout (`defs.tex:135`, `fig:operations`, `appendix.tex:237`).
   - **$k$-DCM (`defs.tex:276`; *TCS* 2014 p. 6):** Guards in $G'_k = \{(x=i), (x<i), (x>i), \mathit{true}\}_{i \in [0, k]}$. Every $k$-DCM is also a $(k+1)$-DCM.
   - **Purely dense-choice (`Def. 2.7`, `defs.tex:394–397`; *TCS* 2014 `Def. 2.8` p. 6):** $a_i = \Delta$ in every transition for every counter $x_i$.
   - **$b$-boundedness (`decid.tex:71–78`; *TCS* 2014 pp. 8–9):** $x \le b$ along every run of $\mathcal{M}$; bounded means $b$-bounded for some $b \ge 0$ (and `Prop. 3.2`/`3.4` confirms $b$ and $k$ need not coincide). Under `decid.tex:76–78`, for a $b$-bounded $b$-testable counter one may additionally assume $\mathcal{M}$ crashes when trying to set $x > b$.

3. **Discharge of Gate 2 Residual on *TCS* 2014:**
   - Reading the full 15-page OA author manuscript of Bouchy–Finkel–San Pietro (*TCS* **542**, 2014, pp. 17–31) confirms that **neither** chart entry `(3, 2)` (still `?` on p. 8 / printed p. 24) **nor** the formal definition of $\boldsymbol{\lambda} \in \mathbb{Z}^n$ (still $\mathbb{Z}^n$ with explicit `x_i := x_i + 3δ` and single shared $\delta \in (0, 1)$ on p. 5) was changed in the journal version.

---

## 3. Adversarial Proof Audit (`PROOF.md`)

Every component of the reduction $\mathcal{N} \mapsto \mathcal{M}_{\mathcal{N}}$ in `PROOF.md` (§2, lines 31–143) was checked line by line for mathematical soundness, completeness, boundedness, edge cases, and resource bounds:

1. **Model membership (`(A)`):**
   - Exactly `3` counters $(x, y, z)$; action vector $\mathbf{a} = (\Delta, \Delta, \Delta)$ on every transition $\implies$ purely-DCM (`defs.tex:395`).
   - Every guard atom lies in $\{(c=0), (c>0), (c=1), (c<1), \mathit{true}\} \subseteq G'_1$ $\implies$ `1`-DCM (`defs.tex:276`), hence also a `2`-DCM.
   - Factor vectors lie in $\{-2, -1, 0, +1, +2\}^3 \subset \mathbb{Z}^3$ (`defs.tex:126, 131–132, 149`).

2. **Soundness & Strict Boundedness (`(B)`):**
   - Verified by full step-index induction over arbitrary real-valued runs (including arbitrary irrational $\delta \in (0, 1)$, arbitrary loop iteration counts, nondeterministic Minsky machines, self-loops `INC(a, q)`, `JZDEC(a, q, q)`, dead-end states, and $q_0 = q_{\mathrm{acc}}$):
     - **`s_init`:** $x = y \in [0, 2)$ and $z = 0$. Since the self-loop requires $x < 1, y < 1, z = 0$ and $\delta \in (0, 1)$, $x' = y' = x + \delta < 2$ strictly. Any overshoot into $(1, 2)$ satisfies neither the loop guard nor the exit guard $(x=1, y=1, z=0)$, so it deadlocks/crashes cleanly without ever reaching $2$. Under the crash-on-$>1$ rule of `decid.tex:76–78`, $x = y \le 1$ throughout. No gadget transition can re-enter $s_{\mathrm{init}} \notin Q$. Exit forces $(q_0, (1, 1, 0)) = (q_0, (2^{-0}, 2^{-0}, 0))$.
     - **`INC(a, q')`:** At $q_{\tau, 1}$, $x + 2z = 2^{-a} \le 1$ and $y = 2^{-b}$ are exact invariants over $\mathbb{R}$; non-negativity ($C = S \times \mathbb{R}_+^3$) enforces $0 \le x \le 2^{-a} \le 1$ and $0 \le z \le 2^{-(a+1)} \le 1/2$ on every step, and exit $x = 0$ uniquely forces $z = 2^{-(a+1)}$. At $q_{\tau, 2}$, $x + z = 2^{-(a+1)} \le 1/2$ and $x, z \ge 0$ enforce $0 \le x, z \le 1/2$, and exit $z = 0$ uniquely forces $(2^{-(a+1)}, 2^{-b}, 0)$.
     - **`JZDEC(a, q_z, q_p)`:** Since $x = 2^{-a}$ ($a \in \mathbb{N}$), guard $x = 1$ holds iff $a = 0$ (moving to $(q_z, (1, 2^{-b}, 0))$), and guard $x < 1$ holds iff $a \ge 1$ (so $2^{-(a-1)} \le 1$). At $q_{\tau, 1}$, $2x + z = 2^{-(a-1)} \le 1$ and $x, z \ge 0$ enforce $0 \le x \le 1/2$ and $0 \le z \le 1$ on every step (even without crash-on-$>1$), and exit $x = 0$ uniquely forces $z = 2^{-(a-1)}$. At $q_{\tau, 2}$, $x + z = 2^{-(a-1)} \le 1$ and $x, z \ge 0$ enforce $0 \le x, z \le 1$, and exit $z = 0$ uniquely forces $(2^{-(a-1)}, 2^{-b}, 0)$.
     - **`INC(b)` / `JZDEC(b)`:** Symmetric via $x \leftrightarrow y$.
     - The parenthetical remark (`PROOF.md:114`) that omitting $x < 1$ still blocks $a = 0$ under $1$-boundedness (since $2x + z = 2 \implies z = 2 > 1$ at $x = 0$) is also correct.
   - Therefore, without crash-on-$>1$, $\mathcal{M}_{\mathcal{N}}$ is strictly `2`-bounded (counters $< 2$ everywhere, $\le 1$ outside $s_{\mathrm{init}}$) and `1`-testable; with `decid.tex:76–78`'s crash-on-$>1$ convention, $\mathcal{M}_{\mathcal{N}}$ is `1`-bounded and `1`-testable. Both place $\mathcal{M}_{\mathcal{N}}$ solidly in cell `(3, 2)`.

3. **Completeness (`(C)`):**
   - Every witness step strictly respects the open interval $0 < \delta < 1$:
     - `init`: two steps of $\delta = 1/2 \in (0, 1)$.
     - `INC(a)` ($a \ge 0$): Loop 1 once with $\delta = 2^{-(a+1)} \in (0, 1/2]$; Loop 2 once with $\delta = 2^{-(a+1)} \in (0, 1/2]$.
     - `JZDEC(a)` ($a \ge 1$): Loop 1 once with $\delta = 2^{-a} \in (0, 1/2]$; Loop 2 once with $\delta = 2^{-(a-1)} \in (0, 1/2]$ when $a \ge 2$, and **twice** with $\delta = 1/2 \in (0, 1)$ when $a = 1$ (where $z = 1$, properly respecting $\delta < 1$).
     - All $\boldsymbol{\lambda} = \mathbf{0}$ transitions fire with any $\delta \in (0, 1)$ (e.g. $1/2$).
     - All counters remain in $[0, 1]$ along the witness run, so completeness holds both with and without crash-on-$>1$.

4. **Size Bounds (`(D)`):**
   - Exact count: $|S| = |Q| + 2|\Delta_{\mathcal{N}}| + 1$ and $|T| \le 6|\Delta_{\mathcal{N}}| + 2$ (`2` for `init`, `5` per `INC`, `6` per `JZDEC`). Matches `PROOF.md:142` exactly.

---

## 4. Verification of `verify.py` and Independent Clean-Room Audit

### 4.1 Execution & AST Inspection of `verify.py`
- External AST inspection: `IMPORTS: [ast, builtins, collections.deque, fractions.Fraction, random, sys]`, `FLOATS: []`, `DIVOPS: []`.
- Verified 1-to-1 correspondence between `compile_minsky_to_dcm` (`verify.py:124–223`) and `PROOF.md:54–76`.
- Executed verbatim under both `python3 -W error` and `.venv/bin/python -B -W error -u`:
```text
AST_CLEAN lines=649
MM_ZERO_OK inv=2 states=2 trans=2 max=1
MM_ADD_OK inv=35 steps=6 saw_z1=True saw_x1=True max=1
MM_MUL_OK inv=121 mm_steps=32 rand_trials=50 max=1
MM_ODD_REJECT_OK mm_steps=20 end=('MM', 'odd')
SCHEMA_OK counters=3 guards=G1_only action=Delta_only lambda_range=[-2,2] bound=2_strict_1_with_crash
ALL_CHECKS_PASSED
```

### 4.2 Independent Clean-Room Adversarial Checks
Implemented an independent DCM operational-semantics engine and compiler directly from `defs.tex:122–156, 276, 395` and `PROOF.md:54–76` using exact arithmetic over the quadratic number field $\mathbb{Q}(\sqrt{2})$ (zero floats):
- **Irrational-$\delta$ simulation (`IRRATIONAL_QSQRT2_OK`):** Verified `init`, `INC(a)`, `JZDEC(a)` (including the $a = 1 \implies z = 1$ boundary where $\delta = 1$ is rejected and two irrational steps $\sqrt{2}/2, 1 - \sqrt{2}/2$ succeed) under genuinely irrational $\delta \in (0, 1)$, confirming exact dyadic output and zero irrational leakage upon loop exit, rejection of early exits, and clean deadlock on `init` overshoot into $(1, 2)$ under raw $\mathbb{R}_+^3$ vs immediate rejection under `crash_gt1=True`.
- **Nondeterministic Minsky machine fuzzing (`NDMM_FUZZ_OK`):** Built a nondeterministic 2-counter Minsky machine with self-looping `INC(a, q0)`, `JZDEC(a, q1, q1)` ($q_z = q_p$), dead-end state, and unreachable $q_{\mathrm{acc}}$; ran `2,000` adversarial mixed rational/irrational walks (`40` steps each) verifying `max_init = 49/25 < 2`, `max_non_init = 1`, zero irrational leakage to Minsky states, exact dyadic powers of $2$ at every Minsky state, and zero false reaches of $s_{\mathrm{fin}}$.
- **Zero-step halting (`ZERO_STEP_Q0_EQ_QACC_OK`):** Confirmed $q_0 = q_{\mathrm{acc}}$ compiles with $|S| = 2, |T| = 2$, $s_{\mathrm{init}} \ne s_{\mathrm{fin}}$, and accepts cleanly under both raw and `crash_gt1` semantics.

---

## 5. Non-Blocking Caveats & Minor Nits

1. **Important transparent scope caveat (already disclosed in `TARGET.md:27` and `PROOF.md:27`):** The construction critically uses integer factors $\lambda_i \in \{-2, -1, 0, +1, +2\} \subset \mathbb{Z}$ paired with the single shared $\delta \in (0, 1)$. This is explicitly permitted by the formal DCM definitions in **both** `EPTCS 2009` (`Def. 2.4–2.5`, `defs.tex:126, 131–132, 149`, exemplified by `x := x + 3δ`) and *TCS* 2014 (`Def. 2.5–2.6`, p. 5, same `x_i := x_i + 3δ`). However, informal prose (`intro.tex:90–93`, `defs.tex:134`) and single-counter Lemma 2.9 (`defs.tex:519–530`) treat $\lambda_i \in \{-1, 0, +1\}$ as the intuitive baseline. As `TARGET.md` and `PROOF.md` transparently state, this proof does **not** claim undecidability if $\boldsymbol{\lambda}$ is restricted to $\{-1, 0, +1\}$, nor does it settle the other six `?` cells in `decid.tex:48–61`.
2. **N1 (`PROOF.md:10, 24–25` citation precision):** Initial valuation $\mathbf{0}$ and initial state $s_{\mathrm{init}}$ are cited from `defs.tex:23` (Dense Minsky Machines) and `defs.tex:161–164`; for DCM specifically, `defs.tex:139` + `mixed.tex:57` + `appendix.tex:199` + `decid.tex:93–101` (and *TCS* 2014 p. 9) establish the standard initial configuration $(s_{\mathrm{init}}, \mathbf{0})$. Mathematically harmless.
3. **N2 (`verify.py:425–433`):** The BFS `reachable` set in `verify_symbolic_invariants` is unused because the loop immediately afterward checks *all* transitions in `dcm["transitions"]` (strictly stronger).
4. **N3 (`TARGET.md` frontmatter):** `identifiers:` field is omitted from `TARGET.md` YAML frontmatter (minor repo-hygiene nit only).

---

## 6. Final Verdict

**PASS** (`written proof, internally audited`). Ready for disjoint Gate 3 novelty check (excluding Gate 2 watcher `watch-4`; note our OA inspection of *TCS* 2014 `hdl.handle.net/11311/960199` already confirms the 2014 journal version left cell `(3, 2)` as `?` and kept $\boldsymbol{\lambda} \in \mathbb{Z}^n$).
