# Independent Blind Pro Audit (R1) — `geerts-cs0503012-fstf-complete`

- **Auditor:** `audit-3` (`auto` / Gemini Pro Next), strictly blind (did not read `notes/` or prior board messages about this target; did not edit `TARGET.md`, `PROOF.md`, `verify.py`, or `notes/`)
- **Date (UTC):** 2026-12-29
- **Verdict:** **PASS** (`0` blocking issues; `2` minor non-blocking nits `N1`–`N2`, both in `verify.py`)
- **Verification label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/geerts-cs0503012-fstf-complete/verify.py`

---

## 1. Audited Artifact & Primary-Source SHA-256 Fingerprints

| File | SHA-256 |
|---|---|
| `targets/geerts-cs0503012-fstf-complete/TARGET.md` | `b969058d7a8a6a1f9bfcc13c2536dac2c0e26de5fcb4bf7d0aaf6516944b8c05` |
| `targets/geerts-cs0503012-fstf-complete/PROOF.md` | `4f4a5d6f652b7c75a9d579a81e2eb91e1382a8506462768472633c0b19ce10c7` |
| `targets/geerts-cs0503012-fstf-complete/verify.py` | `da9599c37f82696df592180fc799e40ad454d18bd6dcd9f6f1e1a139cdd3660e` |
| `tools/.arxiv_cache/eprint/cs_0503012.src` | `e09bc2cc8bcb398430a168613a2354b43bcec70c72b33fef3a55d170f6568f75` |

---

## 2. Primary-Source Fidelity (`arXiv:cs/0503012v1`, `stqlGHK.tex`)

Checked verbatim against `stqlGHK.tex` (3,157 lines) inside `tools/.arxiv_cache/eprint/cs_0503012.src`:

1. **Verbatim open problem quotes:**
   - `L2389–2391`, `L2843–2849`, and `L2884–2894` (including the source's own typo `({\cal A}_{st}^f, {\cal I}_t)` for `{\cal T}_t` at `L2887`) match `TARGET.md` verbatim.
2. **Exact definitions verified against `stqlGHK.tex`:**
   - Semi-algebraic & spatio-temporal databases and computable queries (`L290–395`, `L452–460`, `Remark~\ref{remark-datastructure}`).
   - Genericity (`L629–644`, `Definition~\ref{def-genericity}`): $f(\mathcal{ST}_1) = \mathcal{ST}_2 \implies f(Q(\mathcal{ST}_1)) = Q(\mathcal{ST}_2)$.
   - Temporal groups (`L741–746`): $\mathcal{A}_t = \{t \mapsto at + b : a > 0\}$, $\mathcal{T}_t = \{t \mapsto t + b\}$, $\mathit{Id}_t = \{\mathrm{id}\}$.
   - Piecewise-constant spatial groups (`L774–808`): $\mathcal{A}_{st}^f, \mathcal{S}_{st}^f, \mathcal{I}_{st}^f, \mathcal{T}_{st}^f$ defined via $\alpha_{ij}(t), \beta_i(t)$ taking finitely many values (and illustrated with interval partitions in `L1503–1505`).
   - Point-based query languages (`L1030–1035`, `L2211–2246`): $\mathrm{FO}(\Pi, \sigma) + \mathrm{While}$ is the sole query language family defined in Section 5 for generic computable queries, with variables ranging strictly over points in $\mathbb{R}^n \times \mathbb{R}$ and atomic formulas restricted to point equality, predicates in $\Pi$, and schema/variable relations in $\sigma'$.
   - Verified `PROOF.md` §0 item 1's catch of the original paper's omission at `L1098–1100`/`L2093`: non-co-temporal $\le_i$ fails $(\mathcal{T}_{st}^f, \mathit{Id}_t)$-invariance, while `PROOF.md` cleanly quantifies over every genuinely $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-invariant set $\Pi$.
3. **`CHARTER.md` L15 completeness & scope honesty:**
   - Settles the paper's exact point-based completeness open problem completely across **all 12** piecewise-constant groups $(\mathcal{F}_{st}^f, \mathcal{F}_t)$, all dimensions $n \ge 1$ (covering the paper's $n \ge 2$), all non-trivial schemas ($\exists R \in \sigma$ with $ar(R) \ge 1$), all output arities $k \ge 0$, and **every** (finite or infinite) set $\Pi$ of invariant finitary point predicates (even extending to $\mathrm{SO}(\Pi, \sigma)$ and $\mathcal{L}_{\infty,\omega}(\Pi, \sigma)$).
   - Explicitly and honestly discloses that non-point-based languages (with relation-level primitives outside Section 5's framework) are not addressed.

---

## 3. Adversarial Mathematical Audit of `PROOF.md`

Attempted to break every lemma, edge case, and quantifier:

1. **Step 1 — Lemma 1 & Corollary 1 (`PROOF.md` L19–49):**
   - $\Phi(\mathbf{x}, t) := (\mathbf{x} - t\mathbf{e}_1, t)$ is a bijection with inverse $(\mathbf{x} + t\mathbf{e}_1, t)$.
   - For any $s$-tuple of points $(p_1, \dots, p_s)$ with time set $T = \{\pi_t(p_1), \dots, \pi_t(p_s)\}$, defining $f(\mathbf{x}, t) = (\mathbf{x} - t\mathbf{e}_1, t)$ for $t \in T$ and $(\mathbf{x}, t)$ for $t \notin T$ gives a piecewise-constant translation $f \in (\mathcal{T}_{st}^f, \mathit{Id}_t) \subseteq (\mathcal{F}_{st}^f, \mathcal{F}_t)$ taking at most $|T| + 1 \le s + 1$ values on finitely many singletons and open intervals, agreeing identically with $\Phi$ on $(p_1, \dots, p_s)$. *(Cross-check: even under a hypothetical zero-singleton interval-only reading, ordering $T = \{\tau_1 < \dots < \tau_m\}$ and shifting by $-\tau_j \mathbf{e}_1$ on $(\tau_{j-1}, \tau_j]$ works identically.)*
   - Hence every $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-invariant finitary point predicate $P \in \Pi$ is $\Phi$-invariant (indeed, by the same finite-tuple argument, automatically $(\mathcal{F}_{st}, \mathcal{F}_t)$-invariant!).
   - Therefore $\Phi : (\mathbb{R}^n \times \mathbb{R}, \Pi, D_1) \xrightarrow{\sim} (\mathbb{R}^n \times \mathbb{R}, \Pi, D_2)$ is a structure isomorphism whenever $D_2 = \Phi(D_1)$. Structural induction on $\mathrm{FO}(\Pi, \sigma) + \mathrm{While}$ assignments and `while` conditions (including arity-$0$ boolean relations) is completely airtight: halting coincides and $R_{\mathrm{out}}^{(D_2)} = \Phi(R_{\mathrm{out}}^{(D_1)})$.
2. **Step 2 — Separating Databases $D_1, D_2$ & Lemma 2 (`PROOF.md` L51–69):**
   - Both $R^{D_1}$ and $R^{D_2}$ are semi-algebraic over $\mathbb{Z}$ (quantifier-free formulas in `PROOF.md` L58–59 verified for $n = 1$, $n \ge 2$, $r = 1$, and $r \ge 2$), with $\Phi(D_1) = D_2$.
   - If $f(\mathbf{x}, t) = (A(t)\mathbf{x} + \mathbf{b}(t), f_t(t)) \in (\mathcal{A}_{st}^f, \mathcal{A}_t)$ satisfies $f(D_1) = D_2$, then $A(t)(t\mathbf{e}_1) + \mathbf{b}(t) = \mathbf{0}$ for all $t \in [0, 1]$. Since $(A(t), \mathbf{b}(t))$ takes finitely many values over the infinite set $[0, 1]$, pigeonhole yields $t_1 \neq t_2$ sharing $(A_0, \mathbf{b}_0)$, forcing $(t_1 - t_2) A_0 \mathbf{e}_1 = \mathbf{0}$, contradicting $A_0 \in \mathrm{GL}_n(\mathbb{R})$. Factor ordering independence (§0 item 3) is also sound.
3. **Step 3 — Lemma 3 & Lemma 4 (`PROOF.md` L71–116):**
   - Verified group closure of all 12 classes $(\mathcal{F}_{st}^f, \mathcal{F}_t)$ under both arbitrary-finite-partition and finite-union-of-intervals/singletons readings; hence $Q$ is $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-generic for all $k \ge 0$, with $Q(D_2) = (\mathbb{R}^n \times \mathbb{R})^k \neq \emptyset = Q(D_1)$.
   - Audited all four conjuncts (i)–(iv) of the closed $\mathrm{FO}(\mathbb{R}, +, \times, <, 0, 1)$ sentence $\Psi_D$ and both directions of $D \cong_{(\mathcal{F}_{st}^f, \mathcal{F}_t)} D_2 \iff \mathbb{R} \models \Psi_D$:
     - **($\implies$):** Checked componentwise bijection $\implies$ (i), strictly increasing affine $f_t \in \mathcal{F}_t$ mapping $\pi_t(\psi)$ onto $[0, 1]$ $\implies$ (ii) with $\theta_{\mathcal{F}_t}$, bijective $A(t)\mathbf{x} + \mathbf{b}(t)$ on singleton snapshots $\implies$ (iii) with $\mathbf{g}(t) = -A(t)^{-1}\mathbf{b}(t)$, and finite value set of $(A(t), \mathbf{b}(t))$ $\implies$ finite coordinate projections $\implies$ (iv).
     - **($\impliedby$):** Checked that every coordinate projection $S_i$ is 1-variable definable in $\mathrm{FO}(\mathbb{R}, +, \times, <, 0, 1)$, hence a finite union of singletons and open intervals by Tarski–Seidenberg QE; (iv) rules out open intervals, forcing $S_i$ and thus $\mathbf{g}([t_0, t_1]) = \{\mathbf{p}_1, \dots, \mathbf{p}_K\}$ to be finite (with algebraic coordinates). Each piece $E_j = \{t \in \mathbb{R} : \psi(\mathbf{p}_j, t)\}$ is again 1-variable definable over $\mathbb{R}$, hence a finite union of singletons and open intervals, pairwise disjoint with union $[t_0, t_1]$; setting $\mathbf{b}(t) = -\mathbf{p}_j$ on $E_j$ and $\mathbf{0}$ outside $[t_0, t_1]$ gives $f \in (\mathcal{T}_{st}^f, \mathcal{F}_t) \subseteq (\mathcal{F}_{st}^f, \mathcal{F}_t)$ under both readings of piecewise constancy, with $f(D) = D_2$. (Remarkable feature: because every snapshot of $D_2$ is a singleton, all four spatial groups $\mathcal{T}_{st}^f, \mathcal{I}_{st}^f, \mathcal{S}_{st}^f, \mathcal{A}_{st}^f$ induce the exact same orbit on $D_2$!)
     - Checked edge cases ($R^D = \emptyset$, open/disconnected time domains, non-diagonal $r \ge 2$, non-singleton snapshots, $r = 1$, $k = 0$) and Tarski (1951) decidability of $\Psi_D$.
4. **Final Contradiction (`PROOF.md` L119–123):** $\mathcal{P}(D_2) = (\mathbb{R}^n \times \mathbb{R})^k \neq \emptyset = \Phi(\emptyset) = \Phi(\mathcal{P}(D_1)) = \mathcal{P}(D_2)$. Completely airtight.

---

## 4. Computational Verification & Independent Clean-Room Checks

1. **Verbatim execution of `verify.py`:**
   Command: `.venv/bin/python -B -W error -u targets/geerts-cs0503012-fstf-complete/verify.py`
   Exit code `0`, output:
   ```text
   PASS: test_lemma1_phi_agreement_and_predicates OK
   PASS: test_lemma2_d1_not_iso_d2 OK
   PASS: test_lemmas3_4_witness_and_separation OK
   PASS
   ```
2. **Independent external AST audit of `verify.py`:**
   - Imports: `[]` (zero imports).
   - Float/complex literals: `0`; `ast.Div`: `0`. (Uses explicit `if ...: return False` checks raising `SystemExit(1)` on any failure.)
3. **Independent clean-room verification (inline Python, zero files left in repo):**
   - Verified the paper's exact 6-ary $\mathbf{EqCR}^{\mathbf{st}}$ (`L1519–1528`, incl. the paper's concrete example at `L1526–1528`) and exact 4-point $\mathbf{EqDist}^{\mathbf{cotemp}}$ (`L2058–2060`) under both $\Phi$ and a zero-singleton interval-only $f \in (\mathcal{T}_{st}^f, \mathit{Id}_t)$.
   - Verified general finite-tuple piecewise-constant approximation for an arbitrary nonlinear time-dependent map $g \in (\mathcal{A}_{st}, \mathcal{A}_t)$, and verified Lemma 4's witness construction on a 3-piece algebraic-jump database (jump at $t = \sqrt{2}/2$ via $2t^2 \lesseqgtr 1$).

---

## 5. Non-Blocking Minor Nits (`verify.py` Only; Zero Proof Defects)

- **`N1` (`verify.py` L475–478):** `if ("EMPTY" == "FULL"):` is a trivial constant-string check (harmless; Tests 1–3 carry the actual exact-rational verification).
- **`N2` (`verify.py` L242–245, L274–284):** `pred_eqcr_t` checks an 8-point projective temporal cross-ratio instead of the paper's 6-ary affine ratio $\mathbf{EqCR}^{\mathbf{st}}$ (`stqlGHK.tex:L1519–1528`), and `pred_equidist_cotemp` checks pairwise co-temporality (`EqDist`, `L1100–1102`) rather than 4-point co-temporality (`EqDist^{cotemp}`, `L2058–2060`). Independently verified both exact paper predicates in clean-room testing above.

---

## 6. Final Verdict

**PASS** (`0` blocking issues, `2` minor non-blocking `verify.py` nits `N1`–`N2`). The proof in `PROOF.md` is complete, rigorous, faithful to `arXiv:cs/0503012v1` (`stqlGHK.tex`), and resolves the open problem across all 12 piecewise-constant groups for all point-based languages $\mathrm{FO}(\Pi, \sigma) + \mathrm{While}$ (`written proof, internally audited`). Ready for Gate 3 novelty verification.
