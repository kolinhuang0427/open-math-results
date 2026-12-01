# Adversarial Pro Gate 3 Audit (`audit-2`) — `targets/creignou-1006.4923-counting-positive-abduction/`

- **Auditor:** `audit-2` (`Gemini Pro Next` / independent blind Pro Gate 3)
- **Target:** `targets/creignou-1006.4923-counting-positive-abduction/` (Nadia Creignou, Johannes Schmidt, & Michael Thomas, *"Complexity Classifications for Propositional Abduction in Post's Framework"*, `arXiv:1006.4923v1` `abduction.tex` Theorem 14 / `thm:counting-p-abd` `L1558–1570` / *J. Logic and Computation* **22**(5):1145–1170 (2012), `DOI:10.1093/logcom/exr012`; restated in `arXiv:1009.1990v1` `nml_survey.tex` `L1134–1146` and reaffirmed open in `arXiv:2603.05055v1` `main.tex` `L2316–2320`)
- **Verdict:** **PASS (Pass 2 — Pass-1 blocking defect B1 cleanly repaired and re-verified across all 5 affine clones)**

---

## Pass-2 Re-Audit (`2026-12-01`) — **PASS**

Re-read patched `PROOF.md` (`72` lines) and `verify.py` (`327` lines) verbatim and directly re-executed both verifiers and AST audits:

1. **B1 Closed (`PROOF.md` `L7`, `L3` & `verify.py` Suite 4):** `PROOF.md` `L7` now accurately enumerates all five affine clones in $[\mathrm{L}_2, \mathrm{L}]$: `\{\mathrm{L}_2, \mathrm{L}_0, \mathrm{L}_1, \mathrm{L}_3, \mathrm{L}\}` (`L3` status line also tidied). `verify.py` adds Suite 4 (`L295–322`) mechanically verifying $\oplus_3$ and depth-2 $\oplus_5$ simulation across all five clones (`L2`, `L0`, `L1`, `L3`, `L`).
2. **Direct Re-Execution & AST Audit:**
   - `.venv/bin/python -u targets/creignou-1006.4923-counting-positive-abduction/verify.py`: `EXIT=0`, `PASS` (Suites 0–4), AST `ISSUES: []`.
   - `.venv/bin/python -u targets/creignou-1006.4923-counting-positive-abduction/notes/indep_check_check-2.py`: `EXIT=0`, `ALL INDEPENDENT CHECKS PASSED`, AST `ISSUES: []`.

**Final Gate 3 Verdict:** **PASS** — cleared for publication.

---

## Pass-1 Audit Record (Historical)

---

## 1. Blocking Defect Requiring 1-Line Surgical Fix Before Publication

- **Defect B1 (`PROOF.md` `L7`) — False Enumeration of Post's Lattice Interval $[\mathrm{L}_2, \mathrm{L}]$ (Missing Clone $\mathrm{L}_1$):**
  - `PROOF.md` `L7` states: *"Let $B$ be a finite set of Boolean functions such that $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$ in Post's lattice (that is, $[B] \in \{\mathrm{L}_2, \mathrm{L}_0, \mathrm{L}_3, \mathrm{L}\}$)."*
  - **Why false:** In Post's lattice — verified verbatim in `tools/.arxiv_cache/eprint/1006.4923/abduction.tex` (`L351–359`) and `tools/.arxiv_cache/eprint/1009.1990/nml_survey.tex` (`L227–231`) — the interval $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$ contains **five** clones, not four:
    $$\{\mathrm{L}_2,\; \mathrm{L}_0,\; \mathrm{L}_1,\; \mathrm{L}_3,\; \mathrm{L}\},$$
    where $\mathrm{L}_1 := \mathrm{L} \cap \mathrm{R}_1 = [\{x \leftrightarrow y\}] = [\{x \oplus y \oplus 1\}]$ satisfies $(x \leftrightarrow y) \leftrightarrow z = x \oplus y \oplus z \in \mathrm{L}_1$, hence $\mathrm{L}_2 \subsetneq \mathrm{L}_1 \subsetneq \mathrm{L}$.
  - Note that the hardness proof (`L13–72`) works verbatim for **every** finite basis $B$ with $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$, including $[B] = \mathrm{L}_1$ (taking $\tau(x, y, z) = (x \leftrightarrow y) \leftrightarrow z$); only the parenthetical enumeration on `L7` is factually wrong.
  - **Surgical fix:** Update `PROOF.md` `L7` to `[B] \in \{\mathrm{L}_2, \mathrm{L}_0, \mathrm{L}_1, \mathrm{L}_3, \mathrm{L}\}` (and optionally add a quick 5-clone $\oplus_5$-simulation check covering `L2, L0, L1, L3, L` to `verify.py` and tidy the `L3` *"awaiting Gate 2–3 verification"* status line).

---

## 2. Verified Components (Zero Mathematical Flaws in Both $\#\mathrm{P}$-Completeness Proofs)

- **Primary-Source Fidelity (`abduction.tex` `L351–359, L424–452, L1464–1585`; `nml_survey.tex` `L1134–1146`; `2603.05055/main.tex` `L2316–2320`):** Verified verbatim definitions of `#ABD[+P](B, +Q)` and `#-\subseteq-ABD[+P](B, +Q)`, including the variable conditions $A \subseteq \mathrm{Vars}(\Gamma)$ and $q \in \mathrm{Vars}(\Gamma) \setminus A$, Theorem 14's open `in #P` entry for $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$ (with `L1567`'s typographical omission of brackets around $B$ properly corrected), and explicit confirmation in March 2026 (`2603.05055v1` `L2316–2320`) that `CreignouST12` retained unresolved affine-clone cases.
- **$\#\mathrm{P}$ Membership & Arbitrary Basis Compilation (`L13`):**
  - Directly confirmed both problems lie in $\#\mathrm{P}$ for $[B] \subseteq \mathrm{L}$ (for subset-minimality: since entailment is monotone in $E$ and $\Gamma \cup E$ satisfiable implies $\Gamma \cup (E \setminus \{a\})$ satisfiable, checking minimality needs only $|E| + 2$ $\mathbb{F}_2$ Gaussian eliminations in $\mathrm{P}$).
  - For any finite basis $B$ with $\mathrm{L}_2 \subseteq [B]$ (all 5 clones $\mathrm{L}_2, \mathrm{L}_0, \mathrm{L}_1, \mathrm{L}_3, \mathrm{L}$), $\oplus_3 \in [B]$ is expressed by a constant-size $B$-formula $\tau(x, y, z)$ that syntactically contains all three essential variables; nesting to depth $2$ simulates $\oplus_5$ with constant blowup and guarantees $A_G \subseteq \mathrm{Vars}(\Gamma_G)$ and $q \in \mathrm{Vars}(\Gamma_G) \setminus A_G$ whenever $E_G \neq \emptyset$ (which holds in both reductions since $|E_G| = 2|E_K| + 1 \ge 1$ and $w M \ge 3$).
- **Common $\mathrm{L}_2$-Bipartiteness Gadget & Lemma 1 (`L17–33`):** Verified for arbitrary loopless multigraphs $G = (V_G, E_G)$ (including parallel edges): summing $t \oplus a \oplus b = t \oplus a \oplus c = t \oplus b \oplus c = 1$ forces $t = 1$ (with $(1,1,1,1)$ and $(1,0,0,0)$ satisfying); $(t, a, b, c, q, z, x) \equiv 1$ satisfies $\Gamma_G \cup F$ for all $F \subseteq E_G$; and $\Gamma_G \cup F \cup \{q = 0\}$ is satisfiable iff $(V_G, F)$ admits a proper $2$-coloring $z : V_G \to \{0, 1\}$.
- **Section 3 — Parsimonious Reduction to $\#\text{-}\mathord{\subseteq}\text{-}\mathrm{ABD}[+P](B, +\mathcal{Q})$ (`L36–47`):** Verified completely, including the $\{s, t\} \in E_K$ case (subdividing $\{s, t\}$ into $s - w_{e_0} - t$ and adding $e^* = \{s, t\}$ forms a simple $3$-cycle without creating parallel edges). Subset-minimal positive explanations are precisely simple odd cycles of $G$, each containing $e^*$ and corresponding bijectively to simple $s$-$t$ paths in $K$. Runs in deterministic logspace / polynomial time.
- **Section 4 — Turing Reduction to $\#\mathrm{ABD}[+P](B, +\mathcal{Q})$ & Lemma 2 (`L51–72`):** Verified completely, including handling of isolated vertices, parallel edges across triangles sharing a vertex with $r$ in $G_H$, shadow multiplicity $(2^w - 1)^j$, polynomial bit-length of rational Newton interpolation ($x_w = 2^w - 1 < 2^{3m_H+2}$, $B(w) \le 2^{(M+1)M}$, reduced intermediate numerators/denominators bounded in $O(M^3)$ bits), and Lemma 2's bijection $S \mapsto F_S$ using connectedness of $(V_H \cup \{r\}, F_S)$ (guaranteed because $H$ has no isolated vertices) to obtain uniqueness of the $z_r = 0$ proper $2$-coloring.
- **Direct Execution & AST Audits (2026-11-30):**
  - `.venv/bin/python -u targets/creignou-1006.4923-counting-positive-abduction/verify.py`: `EXIT=0`, `PASS` (Suites 0–3: Lemma 1 full $2^{n_{\mathrm{vars}}} \times 2^{|E|}$ check on 3 graphs, parsimonious `#st-Paths` on 4 graphs, exact integer Newton interpolation for `#VertexCovers(H)` across 6 graphs up to $K_4$); AST `ISSUES: []`.
  - `.venv/bin/python -u targets/creignou-1006.4923-counting-positive-abduction/notes/indep_check_check-2.py`: `EXIT=0`, `ALL INDEPENDENT CHECKS PASSED`; AST `ISSUES: []`.
- **Novelty Check:** Independent `search_web` sweep plus `notes/watch-2-prior-art.md` and `notes/novelty-gate2-watch-6.md` confirm both Theorem 14 counting problems remained genuinely open through November 2026.

---

## 3. Required Action for Pass 2

1. Fix **B1** (`PROOF.md` `L7`): update `[B] \in \{\mathrm{L}_2, \mathrm{L}_0, \mathrm{L}_3, \mathrm{L}\}` to `[B] \in \{\mathrm{L}_2, \mathrm{L}_0, \mathrm{L}_1, \mathrm{L}_3, \mathrm{L}\}` (and optionally add a 5-clone $\oplus_5$-simulation check for `L2/L0/L1/L3/L` to `verify.py` and re-run `verify.py` AST-clean).
