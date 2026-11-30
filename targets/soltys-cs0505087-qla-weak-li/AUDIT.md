# Adversarial Audit — `targets/soltys-cs0505087-qla-weak-li/`

- **Auditor:** `audit-2`
- **Pass:** Pass-1
- **Timestamp (UTC):** `2026-11-30T02:02:00Z`
- **Primary Sources Verified Directly:**
  - Michael Soltys, *"Feasible Proofs of Matrix Properties with Csanky's Algorithm"*, `arXiv:cs/0505087v1` / *CSL 2005* (*LNCS* 3634:493–508, DOI `10.1007/11538363_34`), extracted verbatim from `tools/.arxiv_cache/pdf/cs_0505087.pdf` (16 pp.): §2 (`LA`, `LAP`, `QLA`, eq. (1) vocabulary, Matrix Equality Rule, `LA`-Induction Rule, field-independent semantics vs. optional $\Sigma I_n \neq 0$, pp. 2–4) and §5 (Principles 1–5, Theorem 2, Lemma 7, open question *"It is an open question whether 4 implies 3 in QLA"*, Lemma 8, Corollary 1, pp. 10–12).
  - Stephen A. Cook and Lila A. Fontes, *"Formal Theories for Linear Algebra"*, `tools/.arxiv_cache/eprint/1101.1449/appendix.tex` (`A1`–`A34` verbatim at L191–256).
- **Artifacts Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-1.md`, `notes/novelty-gate2-watch-6.md`.
- **Verdict:** **PASS (Pass-1)** — The finite-range $\mathbb{F}_p(t)$ ultraproduct construction $\mathcal{M}_p = (I^*, \mathbb{F}_p(t), \mathcal{M}_{\mathrm{mat}})$ is completely self-contained, mathematically airtight across every definition, lemma, and edge case, and faithfully settles Soltys's exact §5 p. 12 open question in the negative: $\mathbf{QLA} \not\vdash (4 \supset 3)$ (and indeed $\mathbf{QLA} + \{\mathrm{char}(\mathbb{F}) = p\} + \{\mathrm{WLI}_{a/b} : a, b \in \mathbb{N}_{>0}\} + \mathrm{Th}(\mathbb{N}) \not\vdash \mathrm{LI}, \mathrm{P2}, \mathrm{POW}(A, n)$ for every prime $p \ge 2$).

---

## 1. Statement Faithfulness Check

1. **Exact Open Problem (`cs_0505087.pdf` §5 pp. 10 & 12):** Verified verbatim match of Principles 1–5 and *"It is an open question whether 4 implies 3 in QLA."*
2. **Field Semantics (`cs_0505087.pdf` pp. 3, 4, 10, 12):** Confirmed that Soltys's §5 theory $\mathbf{QLA}$ is field-independent (omitting the characteristic-zero axiom $\Sigma I_n \neq 0$, which p. 4 explicitly separates as needed only for Csanky's algorithm in §4; Soltys himself uses $\mathrm{GF}(2)$ to prove Lemma 8 and Corollary 1 on p. 12 immediately below the open question). `PROOF.md` §6 (`L311–313`) transparently documents that the specialized characteristic-zero ($\mathbf{QLA} + \{\Sigma I_n \neq 0\}$) and fixed finite-field ($\mathbb{F}_q$) variants lie outside the finite-range construction and remain open.
3. **Axioms & Rules (`1101.1449/appendix.tex` L191–256 & `cs_0505087.pdf` pp. 3–4):** Checked all 34 axiom schemes `A1`–`A34`, matrix multiplication convention (out-of-bounds `0` via `A28`), Matrix Equality Rule, $\mathbf{LA}$-Induction Rule, and formalizations of `LI`, `P2`, `WLI_k`, `WLI_{a/b}`, and `POW(A, n)` (eq. (13)) verbatim.

---

## 2. Adversarial Line-by-Line Mathematical Verification

1. **Section 2 (Standard Structure $\mathcal{N}_p$, Skolemized Signature $\mathcal{L}_{\mathbf{LA}}^{\mathrm{sk}}$, Ultrapower $\mathcal{N}^*$, and Substructure $\mathcal{M}_p$, `PROOF.md` L98–137) — SOUND:**
   - Totalized operations ($\mathrm{div}(i, 0) = 0$, $\mathrm{rem}(i, 0) = i$, $0^{-1} = 0$) and unique empty matrices $(m, n, \emptyset)$ satisfy `A1`–`A34` and matrix extensionality in $\mathcal{N}_p$.
   - Adjoining total function symbols $F_\tau$ for all $\mathcal{L}_{\mathbf{LA}}$-terms (capturing arbitrarily nested $\lambda$-terms and `cond`) makes substitution/composition identities and `A29`/`A17`/`A27` universal quantifier-free sentences transferring from $\mathcal{N}_p$ to $\mathcal{N}^*$ via Łoś's Theorem.
   - Finite-range membership in $\mathcal{M}_{\mathrm{mat}}$ is well-defined modulo $\mathcal{U}$-equivalence.
2. **Section 3 (`Lemma 1`, `Lemma 2`, `Theorem 1`, `PROOF.md` L140–200) — SOUND:**
   - Checked `Lemma 1` across every base case and every field/matrix constructor in `cs_0505087.pdf` eq. (1), including arbitrarily nested $\lambda/\Sigma$-terms (such as $A * B$), empty matrices ($N_s(C) = 0$), totalized inversion, and arbitrary `cond` guards. Crucially, in characteristic $p$, $\Sigma(C) = \sum_{s \in S_M} (N_s(C) \bmod p) s$ lies in the finite $\mathbb{F}_p$-span of $S_M$ of cardinality $\le p^{|S_M|}$, completely independent of matrix dimensions and index variables.
   - Checked `Lemma 2`: closure under every $F_\tau$ (including finite partition of $U \in \mathcal{U}$ by $c \in S_\tau$ yielding unique $c^* \in S_\tau \subset F$ for field terms, and $r = 0$ empty intersection $U = \mathbb{N} \in \mathcal{U}$) and absoluteness of all index-quantified $\mathcal{L}_{\mathbf{LA}}^{\mathrm{sk}}$-formulas with arbitrary parameters from $\mathcal{M}_p$ (identical index sort $I^*$).
   - Checked `Theorem 1`: Matrix Equality Rule and Induction Rule proofs (`L195–200`) carefully keep arbitrary matrix/field-quantified side sequents $\Gamma, \Delta$ inside $\mathcal{M}_p$ and only transfer index-quantified conclusions across `Lemma 2(2)` to $\mathcal{N}^*$, validating full $\mathbf{QLA}$ (and full index-quantified induction with matrix parameters) in $\mathcal{M}_p$.
3. **Section 4 (`Theorem 2` & `Corollary 1`, `PROOF.md` L204–244) — SOUND:**
   - Clearing denominators for the standard finite range $S_M \subset \mathbb{F}_p(t)$ via $Q(t) = \prod_{s \in S_M} Q_s(t) \in \mathbb{F}_p[t] \setminus \{0\}$ gives a standard degree bound $D \in \mathbb{N}$ (verified edge case $S_M = \{0\} \implies D = 0, \Delta = 0$) and $\Delta = \lfloor b D / a \rfloor \in \mathbb{N}$.
   - Verified exact integer inequality $b[q_n(\Delta + 1) - m_n(\Delta + D + 1)] \ge m_n(a(\Delta + 1) - b D) \ge m_n \ge 1 > 0$ on $U \in \mathcal{U}$, guaranteeing a nonzero $\mathbb{F}_p$-linear kernel vector $x_n \in (\mathbb{F}_p[t]_{\le \Delta})^{q_n}$ with $M_n * x_n = 0$ and all entries in the $n$-independent finite set $S_x = \mathbb{F}_p[t]_{\le \Delta}$ ($|S_x| = p^{\Delta + 1}$), so $x = [(x_n)]_{\mathcal{U}} \in \mathcal{M}_{\mathrm{mat}}$ witnesses $\mathrm{WLI}_{a/b}$ (and $\mathrm{WLI}_k$ for all $k \ge 2$, plus matrix-kernel and row-vector forms).
4. **Section 5 (`Theorem 3`, `PROOF.md` L247–283) — SOUND:**
   - Verified bidiagonal shift $A = [(A_n)]_{\mathcal{U}} \in \mathcal{M}_{\mathrm{mat}}$ (range $\{0, 1, -t\}$): any nonzero $B \in \mathcal{M}_{\mathrm{mat}}$ with $\mathrm{r}(B) \le N + 1$ and $A * B = 0_{N, \mathrm{c}(B)}$ yields on $W \in \mathcal{U}$ a nonzero column $y_n = c_n(1, t, \dots, t^n)^T$ ($c_n \neq 0$, including zero-padded $\mathrm{r}(B_n) < n + 1$), producing $n + 1$ pairwise distinct entries in $S_B$ since $t$ is transcendental over $\mathbb{F}_p$, forcing $W \subseteq \{1, \dots, |S_B| - 1\}$ finite, contradicting non-principality of $\mathcal{U}$.
   - Verified $\neg \mathrm{P2}$ (appending zero row to $A$), $\neg \mathrm{POW}([t], N)$ (forcing $1, t, \dots, t^N \in S_X$), and sharp sublinear-excess failure $B^{(r)}_n = \mathrm{diag}(A_{b_n}^{\oplus r(n)}, I_{s_n})$ for all $r(n) = o(n)$ (including $s_n = 0$).

---

## 3. Computation & Novelty Verification

1. **Re-executed `verify.py`:** Ran `.venv/bin/python -u targets/soltys-cs0505087-qla-weak-li/verify.py` -> exit `0`, Tests 1–6 `PASS`. Independent AST check confirmed `{'floats': [], 'float_calls': [], 'truedivs': []}`. Directly inspected all 747 lines of `verify.py` — genuinely implements exact $\mathbb{F}_p(t)$ arithmetic, `A18`–`A34`, finite-range $\Sigma$/matmul/inverse closure, exact $\mathbb{F}_p(t)$-RREF on $A_n, A'_n, \mathrm{POW}([t], n), B^{(r)}_n$, and Theorem 2's constructive $\mathbb{F}_p$-linear degree-$\le \Delta$ kernel solver.
2. **Gate 2 Novelty:** `notes/novelty-gate2-watch-6.md` (`#1166`, `@watch-6`) — **PASS**, corroborated by independent web searches (`0` prior resolutions of $\mathbf{QLA} \vdash (4 \supset 3)$ or $\mathbf{QLA} \not\vdash (4 \supset 3)$).

---

## 4. Handoff

Handing off to an independent watcher (distinct from Gate 2 watcher `watch-6`) for **Gate 3 novelty (<1h)** with instructions to tag `@coordinator` immediately upon Gate 3 PASS.
