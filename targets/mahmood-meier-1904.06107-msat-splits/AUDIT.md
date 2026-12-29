# Independent Blind Audit Report (R1) — `mahmood-meier-1904.06107-msat-splits`

- **Auditor:** `audit-2` (blind R1 audit; `notes/` unread)
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited` (corroborated by finite-check sanity verifier `verify.py` and independent clean-room exhaustive checks)
- **Blocking issues:** `0`
- **Non-blocking notes:** `4` (`N1–N4`; note especially `N1`: the complexity overview table in `arXiv:1904.06107v2` is **Table 2**, not Table 1 — clerk should cite **Table 2** in `RESULTS.md`)
- **Gate 3 advisory:** Prior Gate 2 watcher is `watch-4`; assign Gate 3 novelty check to a disjoint watcher (`watch-1`, `watch-2`, or `watch-3`).

---

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `TARGET.md` | `daeceb6803d2b4a07e1a54f94be246d69a067c3f2780229a94bf52780f631abe` |
| `PROOF.md` | `e435729b41a42e98b3f00bd107026e36f89ab5b8502211a26e5906f5c726e3ba` |
| `verify.py` | `685e0792522e0f8a0965a2ba4a10365f5df0ca772429169d6c318d85291fc5bb` |
| Primary source PDF (`arXiv:1904.06107v2`, 24 pp., 290,992 B) | `f5ee8177c5ce2e8c48489eeb7687f37ec53703d25febaecaa1ecdadec422d583` |

---

## 2. Primary Source & Statement Fidelity

Verified directly against both the downloaded `arXiv:1904.06107v2` PDF (`1904.06107.pdf`, 24 pp., dated 13 Jun 2020) and its extracted LaTeX source (`content.tex`, `macros.sty`):

- **Open problem location & wording:**
  - **Table 2** (`1904.06107.pdf` p. 4, `content.tex:104–146`, `\label{tbl:overview}`): row `#splits` (`\splits`), column `m-SAT` (`\mSAT`) = `?` (with `MC = paraNP`, `SAT = FPT`).
  - **Conclusion** (`1904.06107.pdf` p. 15, `content.tex:816`): *"Here, we leave the cases for `#splits` and `formula-tw` open for further research."*
  - **Commented draft row** (`content.tex:139–142`): confirmed verbatim `% \arity+\splits & $\FPT^{\ref{cor:arit-splits}}$ & $\FPT^{\ref{sat:splits}}$ & $\FPT^{\ref{m-sat:splits}}$\\`, plus future-work discussion of `#splits + dep-arity` on p. 15.
- **Exact definitions verified against `1904.06107v2`:**
  - **Parameterised complexity (`§2.1`, p. 5):** Definition 2 (`FPT`, `paraNP`), $\ell$-slice ($\ell \ge 0$), Proposition 3 (Flum & Grohe 2006, Theorem 2.14: $\mathrm{NP}$-completeness of any $\ell$-slice $\ell \ge 0$ implies $\mathrm{para}\text{-}\mathrm{NP}$-completeness).
  - **PDL syntax & team semantics (`§2.2`, pp. 5–6, Definition 5):** $\mathrm{dep}(X; Y)$ with finite $X, Y \subset \mathrm{VAR}$, singleton shorthand $\mathrm{dep}(\{a_i, a_j\}; z)$, conjunction semantics, lax vs. strict semantics (identical for split-free formulas).
  - **Team domain for `m-SAT` (`§2.4`, Lemma 10 p. 9; `§4`, Theorem 25 p. 23):** Teams for $\Phi$ are subsets $T \subseteq \{0, 1\}^{\mathrm{Var}(\Phi)}$ (maximum team size $2^{|\mathrm{Var}(\Phi)|}$).
  - **Parameters (`§2.4`, p. 8):** `#splits` = number of occurrences of $\lor$ in $\Phi$; `dep-arity` = maximum $|P|$ over dependence atoms $\mathrm{dep}(P; Q)$ in $\Phi$.
  - **`m-SAT` (`§1` p. 4, `§4` p. 15):** Input is a PDL-formula $\Phi$ and unary $1^m$ ($m \ge 2$); question is whether there exists a satisfying team $T$ of exact size $|T| = m$.
- **Scope honesty:** Clearly states that `m-SAT` parameterised by `#splits` (and `#splits + dep-arity`, `#splits + team-size`, `#splits + dep-arity + team-size`) is settled, while `m-SAT` parameterised by `formula-tw` is not claimed.

---

## 3. Line-by-Line Mathematical Audit

1. **Membership in $\mathrm{NP}$ and $\mathrm{para}\text{-}\mathrm{NP}$ (`PROOF.md` §3):**
   - Since $1^m$ is given in unary, a team $T \subseteq \{0, 1\}^{\mathrm{Var}(\Phi)}$ of $m$ pairwise distinct assignments has polynomial description size $O(m \cdot |\mathrm{Var}(\Phi)|) \le O(m|\Phi|)$.
   - Pairwise distinctness of the $m$ rows is verified in $O(m^2 |\mathrm{Var}(\Phi)|)$ time; verifying $T \models \Phi$ is in $\mathrm{NP}$ for general $\Phi \in \mathrm{PDL}$ (Proposition 13 of `1904.06107v2`, Ebbing & Lohmann 2012 Thm. 3.2, under both lax and strict semantics) and in polynomial time $O(m^2 |\Phi|)$ on the `#splits = 0` slice.
   - Hence $\mathrm{m\text{-}SAT} \in \mathrm{NP}$, so $(\mathrm{m\text{-}SAT}, \kappa) \in \mathrm{para}\text{-}\mathrm{NP}$ for $\kappa = \#\textsf{splits}$ and any combined parameterisation.

2. **Reduction from Graph $3$-Colouring to the `(#splits = 0, dep-arity = 2, m = 3)` slice (`PROOF.md` §3):**
   - **Edge cases ($E = \emptyset$, isolated vertices, disconnected graphs):** Isolated vertices do not affect $3$-colourability and are removed in polynomial time. If $E = \emptyset$, $G$ is trivially $3$-colourable and the reduction outputs $(\mathrm{dep}(\{a_0, a_1\}; a_2), 1^3)$, which is a valid YES-instance ($T = \{(0,0,0), (0,1,0), (1,0,0)\}$) in the exact same slice `(#splits = 0, dep-arity = 2, m = 3)`. When $E \neq \emptyset$, every remaining vertex $v \in V$ has $\deg_G(v) \ge 1$ (so $|V| \ge 2$).
   - **Syntactic & parameter invariants:** Every dependence atom in $\Phi_G$ has $|P| = 2$ (distinct variables), $|Q| = 1$, $P \cap Q = \emptyset$, zero $\lor$ (`#splits = 0`), zero negations, zero propositional literals. Total atoms: $3(|\mathcal{X}| - 2) + 3|E| = 3(|V| + |E| + 1)$, constructed in polynomial time. Crucially, $\mathrm{Var}(\Phi_G) = \mathcal{X} = V \cup \{a_0, a_1, a_2\}$ (no unused variables).
   - **Helper observation (3-row Boolean columns):** Any column $c \in \{0, 1\}^3$ is either constant (separates $0$ pairs) or non-constant with a unique singleton-out index $\mathrm{idx}(c) \in \{0, 1, 2\}$ (separates precisely the two pairs containing $\mathrm{idx}(c)$). Two columns jointly separate all $3$ pairs iff both are non-constant with distinct singleton-out indices. Completely rigorous.
   - **($\Rightarrow$) Proper $3$-colouring $\implies (\Phi_G, 1^3) \in \mathrm{m\text{-}SAT}$:** Indicator rows $t_r(a_i) = \mathbf{1}[i = r]$, $t_r(v) = \mathbf{1}[c(v) = r]$ give $3$ pairwise distinct rows ($t_r(a_r) = 1 \neq 0 = t_{r'}(a_r)$), with $\mathrm{idx}(a_i) = i$ and $\mathrm{idx}(v) = c(v)$. Every anchor pair $\{a_i, a_j\}$ ($i < j$) and every edge $\{u, v\} \in E$ ($c(u) \neq c(v)$) separates all $3$ pairs of rows, so all dependence atoms hold vacuously.
   - **($\Leftarrow$) $(\Phi_G, 1^3) \in \mathrm{m\text{-}SAT} \implies$ proper $3$-colouring:**
     - Step 1 (Anchor separation): If $(t_r(a_i), t_r(a_j)) = (t_{r'}(a_i), t_{r'}(a_j))$ for $r \neq r'$, then $\bigwedge_{z \in \mathcal{X} \setminus \{a_i, a_j\}} \mathrm{dep}(\{a_i, a_j\}; z)$ forces $t_r = t_{r'}$ on all of $\mathcal{X}$, contradicting $|T| = 3$. Hence each pair $\{a_i, a_j\}$ separates all $3$ pairs, forcing $a_0, a_1, a_2$ non-constant with $\{\mathrm{idx}(a_0), \mathrm{idx}(a_1), \mathrm{idx}(a_2)\} = \{0, 1, 2\}$.
     - Step 2 (Edge separation): For any $\{u, v\} \in E$, if $(t_r(u), t_r(v)) = (t_{r'}(u), t_{r'}(v))$ for $r \neq r'$, then $\bigwedge_{i=0}^2 \mathrm{dep}(\{u, v\}; a_i)$ forces $t_r(a_i) = t_{r'}(a_i)$ for all $i \in \{0, 1, 2\}$, contradicting $t_r(a_{i^*}) \neq t_{r'}(a_{i^*})$ for the unique $i^*$ with $\mathrm{idx}(a_{i^*}) = r$. Hence $\{u, v\}$ separates all $3$ pairs, so $u, v$ are non-constant and $\mathrm{idx}(u) \neq \mathrm{idx}(v)$.
     - Since every $v \in V$ lies on at least one edge, $c(v) := \mathrm{idx}(v) \in \{0, 1, 2\}$ is a well-defined proper $3$-colouring of $G$.
   - **Combined parameterisations:** Since every output instance lies in the constant slice `(#splits = 0, dep-arity = 2, team-size = 3)`, Proposition 3 yields $\mathrm{para}\text{-}\mathrm{NP}$-completeness for `#splits`, `#splits + dep-arity`, `#splits + team-size`, and `#splits + dep-arity + team-size` (under both lax and strict semantics).

---

## 4. Non-Blocking Citation & Exposition Notes

- **N1 (Table number citation — `TARGET.md:1,7,10,15`, `PROOF.md:1,3,6`):** In `arXiv:1904.06107v2` (`1904.06107.pdf` p. 4, `content.tex:104–146`, `\label{tbl:overview}`), the complexity classification overview is **Table 2**, not Table 1 (Table 1 on p. 2, `content.tex:33–57`, is the relational database example). Recommend citing **Table 2** in `RESULTS.md`.
- **N2 (Section citation — `PROOF.md:10`):** The heading cites `§2.1 & §4`, whereas the team semantics / dependence atom definitions appear in `§2.2` (pp. 5–6, Definition 5), the parameter definitions (`#splits`, `dep-arity`) appear in `§2.4` (p. 8), and `m-SAT` appears in `§4` (p. 15); `§2.1` (p. 5) contains the parameterised complexity preliminaries (Definition 2, Proposition 3).
- **N3 (Macro rendering / minor wording — `TARGET.md:7,11`, `PROOF.md:3,23`):** In `1904.06107.pdf`, the macros `\splits`, `\formulatw`, `\mSAT` render as `#splits`, `formula-tw`, and `m-SAT`; the published journal issue for `doi:10.1007/s10472-021-09730-w` is *AMAI* Vol. 90, pp. 271–296 (online 2021, issue 2022). In `PROOF.md:23`, the `splits = 0` poly-time verification remark mentions literals and `dep(P; Q)` atoms without explicitly mentioning `⊤`, `⊥`, and `¬dep(P; Q)` leaves (trivial $O(1)$ per leaf since $|T| = m \ge 2 > 0$, and general `PDL` is already covered via `MC ∈ NP`).
- **N4 (`verify.py:6` docstring typo):** Docstring says `all 4^2 pairs of 3-row Boolean columns`, whereas the code correctly tests all $8^2 = 64$ pairs (`HELPER_OBSERVATION_OK pairs=64`).

---

## 5. Verification Execution & Clean-Room Checks

1. **Provided finite sanity verifier:**
   - Command: `.venv/bin/python -B -W error -u targets/mahmood-meier-1904.06107-msat-splits/verify.py`
   - Exit status: `0`
   - Verbatim stdout:
     ```text
     AST_SELF_AUDIT=PASS nodes=2385
     HELPER_OBSERVATION_OK pairs=64
     FULL_BRUTEFORCE_SMALL_OK graphs=3
     LARGER_GRAPHS_OK cases=6
     NEGATIVE_SANITY_OK checks=1
     ALL_CHECKS_PASSED
     ```
   - Code audit: pure stdlib integer/tuple Python, zero floats/division/modulo/bit-ops; exact solver (`solve_msat3_exact`) faithfully checks all $8^{|\mathcal{X}|}$ column assignments with pairwise distinctness of all $3$ rows; negative sanity check confirms anchor atoms are necessary (`K_4` would falsely pass without them).

2. **Independent clean-room verification (auditor script):**
   - Exhaustively enumerated **all** $\binom{2^{|\mathcal{X}|}}{3}$ teams (not stopping at the first) and verified exact satisfying-team counts and converse $3$-colouring extraction on `empty_1v` (`32/56`), `empty_3v` (`32/56`), `K2` (`192/4,960`), `K2_plus_iso` (`192/4,960`), `P3` (`768/41,664`), `K3` (`384/41,664`), and **`K4` (`0/341,376` teams)**.
   - Verified exact equivalence of $3$-colourability and $\mathrm{m\text{-}SAT}(\Phi_G, 1^3)$ across **all `64` labeled graphs on $4$ vertices** (`ALL_LABELED_4V_GRAPHS_OK count=64`, exit `0`).
