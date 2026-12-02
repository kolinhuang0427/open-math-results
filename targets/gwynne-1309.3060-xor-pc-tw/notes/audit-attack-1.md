# Independent Pro Gate 3 Audit — `gwynne-1309.3060-xor-pc-tw`

- **Auditor:** `attack-1` (Pro, blind audit — `notes/check-check-1.md` was **not** read)
- **Date (UTC):** `2026-12-02`
- **Verdict:** **PASS (Pass 2, `0` blocking defects remaining)**

---

## 1. Executive Summary

The mathematical result is **genuine, novel, and completely sound**:
- Both 13-year-old conjectures of Gwynne & Kullmann — `Conjecture \ref{con:relxorcnfptw}` (`2^{O(\operatorname{tw}(F))}\ell(F)^{O(1)}`) and `Conjecture \ref{con:relxorcnfp}` (`2^{O(c(F))}\ell(F)^{O(1)}`), including the stronger `arXiv:1406.7398v2` **absolute forcing** condition (sat-recognition via $\operatorname{r}_1$ w.r.t. $\operatorname{var}(F)$) — are proved **TRUE**.
- Preprocessing (`§2`), Korhonen (2021) / Bodlaender et al. (2016) nice tree decomposition + unique edge ownership (`Lemma 1`), bottom-up DP smooth d-DNNF $D^0$ (`Lemma 2`), direct width-$c(F)$ path decomposition (`Corollary 2`), `Level_1` subdivision & separator cover $S_{i,j}$ (`§4.1`), MST bijection (`Lemma 3`), URC + negative-literal completeness (`Lemma 4`), and $\psi_p \in \mathcal{PC}$ (`Lemma 5`) are all sound.
- Both `verify.py` and `notes/indep_check_check-1.py` pass cleanly with exact arithmetic and clean ASTs; an independent adversarial test of `dnnf_to_pc_cnf` covering tautological `(N1)` clauses, unequal leaf levels (`Level(u) < j`), and missing `(N4)` leaves also passed exhaustively across all $3^{10} = 59{,}049$ partial assignments.

However, adversarial line-by-line inspection caught **one blocking proof-text gap (`B1`) in `Lemma 6` (`PROOF.md L160–162`)** — an unjustified leap asserting that unit propagation transfers from $(\psi_p \land \Delta) \land \alpha'$ to $\psi_p' \land \alpha = (\theta' \land \Delta') \land \alpha$ across the literal substitution $\litVar{v_i=0} \gets \overline{v_i}$ without proving $\vdash_1$-preservation (and with a self-contradictory phrasing of $\psi_p'$ at `L160`), plus scratch text `"Wait — "` left inside the statement of Lemma 4 (`L132`). Both are 3-minute text-only patches (no changes to the algorithm or `verify.py` needed).

---

## 2. Primary Source, Exact Model & Prior-Art Audit

1. **Primary sources verified verbatim:**
   - `tools/.arxiv_cache/eprint/1309.3060/main.tex`: Clauses/clause-sets (`L1926`, complement-free), $\operatorname{r}_1$/$\operatorname{r}_\infty$ (`L1930–1938`), $\operatorname{phd}$/$\mathcal{PC}$ (`Def. \ref{def:phardness}`, `L2004–2013`), incidence graph $B(F)$ (`Def. \ref{def:incgr}`, `L2025–2027`), XOR-clause-sets & CNF-representations (`L2110–2135`), `Conjecture \ref{con:relxorcnfp}` (`L2483–2486`), and `Conjecture \ref{con:relxorcnfptw}` (`L2667–2670`) match `TARGET.md` verbatim.
   - `tools/.arxiv_cache/eprint/1406.7398/main.tex`: Sat-recognition (`Def. \ref{def:extension}`, `L2496–2502`), absolute forcing (`Def. \ref{def:forciing}`, `L2513–2520`, `Ex. \ref{exp:rep01}` `L2529–2535`), and strengthened conjectures (`L3116–3119`, `L3297–3300`) match `TARGET.md` and `PROOF.md` verbatim.
2. **Prior-art & novelty audit (`notes/watch-5-prior-art.md`, `notes/novelty-gate2-watch-6.md`):**
   - Confirmed clean across 2013–Dec 2026: Kučera–Savický (`arXiv:1909.06673` / *Constraints* 2022, `arXiv:2001.00819` / *JAIR* 2020), Laitinen–Junttila–Niemelä (`arXiv:1311.4289`, primal-treewidth GAC only), Abío et al. (*CPAIOR* 2016), `19` S2 citers (`1309.3060` / *LATA 2014*), `6` S2 citers (`1406.7398`), `9` OC citers, `novelty_grep.py`, `isitsolved_watch.py`, and `gh search code` (`0` prior resolutions).
   - **Required `RESULTS.md` disclosures:** `written proof, internally audited` (not external peer review); reliance on Korhonen (FOCS 2021 / *SICOMP*) or Bodlaender et al. (*SICOMP* 2016) for Theorem 1 (while Corollary 2 has a self-contained width-$c(F)$ path decomposition requiring no black-box treewidth algorithm); paywalled Springer *LATA 2014* (`10.1007/978-3-319-04921-2_33`), *Constraints* 2022 (`10.1007/s10601-022-09331-2`), and non-OA proceedings/thesis PDFs covered via open arXiv preprints, Crossref metadata, and S2 citation contexts.

---

## 3. Direct Execution, External AST Audit & Independent Adversarial Check

1. **`verify.py` (`813` lines):**
   - **Command:** `OMP_NUM_THREADS=1 /usr/bin/time -p .venv/bin/python -u targets/gwynne-1309.3060-xor-pc-tw/verify.py`
   - **Result:** `exit 0` (`4.65s` wall, `3.05s` user), `PASS: all verification suites succeeded (Suites 0-2).`
   - **External AST audit:** `floats=[]`, `divs=[]`, `imports=[(15,['itertools'])]`, `froms=[(14,'collections',['deque'])]`, `calls=[]`.
2. **`notes/indep_check_check-1.py` (`870` lines):**
   - **Command:** `OMP_NUM_THREADS=1 /usr/bin/time -p .venv/bin/python -u targets/gwynne-1309.3060-xor-pc-tw/notes/indep_check_check-1.py`
   - **Result:** `exit 0` (`144.19s` wall, `98.61s` user — slow due to exhaustive `tw<=3` `40`-var check `[3/3]`), `ALL INDEPENDENT CHECKS PASSED (144056 ms)`.
   - **External AST audit:** `floats=[]`, `divs=[]`, `imports=[(11,['time'])]`, `froms=[(9,'collections',['deque']),(10,'itertools',['product'])]`, `calls=[]`.
3. **Independent adversarial test (`attack-1`, `<2s`):**
   - Constructed a custom smooth deterministic DNNF combining (a) a tautological `(N1)` clause ($\ell(x_1, 1) \lor \ell(x_1, 0)$), (b) unequal leaf levels ($\ell(x_2, 1)$ at level `4` vs. $\ell(x_2, 0)$ at level `3`, exercising `{u in L_i : Level(u) < j}` non-empty), and (c) a missing leaf `(N4)` ($\ell(x_3, 0)$ absent). Verified `dnnf_to_pc_cnf` exhaustively across all $3^{10} = 59{,}049$ partial assignments: `PASS` (`0` URC/PC/tautology failures).

---

## 4. Blocking Proof-Text Defect (`B1`) in `PROOF.md`

### `B1`: Unjustified $\vdash_1$-Transfer Across Binary Substitution in `Lemma 6` (`PROOF.md L160–162`)
- **What `PROOF.md` currently says (`L160, L162`):**
  - `L160`: *"Let $\psi_p'$ be the result of renaming each $\litVar{v_i=1}$ to $v_i$ and substituting $\litVar{v_i=0} \gets \overline{v_i}$ in $\psi_p \land \Delta$: explicitly, $\psi_p'$ consists of $\theta'$ together with $\Delta$ (where $\litVar{v_i=0}$ only appears in $\Delta$ as the negation of $v_i$)."* (Self-contradictory phrasing: substituting $\litVar{v_i=0} \gets \overline{v_i}$ *in* $\Delta$ turns $\Delta$ into tautologies; the intended formula only substitutes inside $\psi_p$.)
  - `L162`: *"Since $\psi_p \land \Delta \in \mathcal{PC}$, unit propagation derives $l'$ or $\bot$ from $(\psi_p \land \Delta) \land \alpha'$, **hence derives $l$ or $\bot$ from $\psi_p' \land \alpha$**."*
- **Why this is a blocking gap:** Semantic equivalence ($\psi_p \land \Delta \equiv \theta' \land \Delta'$) does **not** automatically preserve unit-propagation derivability $\vdash_1$! The proof jumps directly from $(\psi_p \land \Delta) \land \alpha' \vdash_1 l'$ (or $\bot$) to $\psi_p' \land \alpha \vdash_1 l$ (or $\bot$) without proving that replacing occurrences of $\litVar{v_i=0}$ by $\overline{v_i}$ inside $\psi_p$ preserves unit propagation — in particular, omitting the handling of clauses $C \in \psi_p$ whose image $s(C) \in \theta'$ becomes tautological (containing $\{v_i, \overline{v_i}\}$, e.g. in `(N1)` or `(N6)`).
- **Exact clean 5-line fix (eliminates $\psi_p'$ completely!):**
  Define the literal homomorphism $s$ on $\operatorname{lit}(V(\psi_p))$ by $s(\litVar{v_i=1}) := v_i$, $s(\litVar{v_i=0}) := \overline{v_i}$, $s(\overline{z}) := \overline{s(z)}$, and $s(u) := u$ on all non-leaf vertices $u$. Let $\alpha$ be any partial assignment over $\operatorname{var}(\theta')$ and $l \in \operatorname{lit}(\operatorname{var}(\theta'))$ with $\theta' \land \alpha \models l$; let $\alpha', l'$ be their preimages over $\operatorname{var}(\psi_p) \setminus \{\litVar{v_i=0}\}$ (replacing $v_i$ by $\litVar{v_i=1}$). Since $\psi_p \land \Delta \in \mathcal{PC}$ and $(\psi_p \land \Delta) \land \alpha' \models l'$, there is a unit-propagation derivation $q_1, \dots, q_t$ (ending in $l'$ or $\bot$) from $(\psi_p \land \Delta) \land \alpha'$. Prove by induction on $k = 1, \dots, t$ that either $\theta' \land \alpha \vdash_1 \bot$ or $\theta' \land \alpha \vdash_1 s(q_k)$:
  1. **Clause $C \in \Delta$:** $C = \{a, b\}$ with $s(a) = \overline{s(b)}$ (so $s(\overline{a}) = s(b)$). If $\overline{a}$ was already derived to yield $b$, then $s(b) = s(\overline{a})$ is already derived by IH (no-op); if both $\overline{a}, \overline{b}$ were derived to yield $\bot$, then both $s(\overline{a})$ and $\overline{s(\overline{a})}$ are already derived, giving $\theta' \land \alpha \vdash_1 \bot$.
  2. **Clause $C \in \psi_p$:** Every literal $x \in C$ falsified before step $k$ has $\overline{s(x)}$ already derived in $\theta' \land \alpha$ by IH.
     - If $s(C)$ is non-tautological (and note $s$ creates no duplicate literals in $C$, or even if it collapses two literals to one set element, falsifying one yields $\bot$ when the other is the target), $s(C) \in \theta'$ immediately unit-propagates $s(q_k)$ or $\bot$.
     - If $s(C)$ is tautological (containing $\{v_i, \overline{v_i}\}$, from both $\litVar{v_i=1}$ and $\litVar{v_i=0}$, or both negated, appearing in $C$): if both were falsified before step $k$, then both $\overline{v_i}$ and $v_i$ are already derived by IH ($\theta' \land \alpha \vdash_1 \bot$); otherwise one was falsified and the other is $q_k$, so $s(q_k)$ equals the already-derived negation of its partner (no-op).
  At $k = t$, since $s(l') = l$, we obtain $\theta' \land \alpha \vdash_1 l$ or $\theta' \land \alpha \vdash_1 \bot$.

---

## 5. Non-Blocking Polish Nits (Clean Up in the Same Patch)

1. **`N1` (`PROOF.md L132, L134`, Lemma 4):** Remove the stray scratch phrase **`Wait — `** at the start of `L132`, and explicitly include `with \psi_p \land \alpha \not\vdash_1 \bot` in the hypothesis of Lemma 4(2) (`L134`) matching `L136`.
2. **`N2` (`PROOF.md L147`, Lemma 5):** Clarify the case of a missing leaf variable $z \notin V$ (`\{\overline{z}\} \in \text{(N4)}`): unit propagation immediately derives $\overline{z}$, so $l \neq \overline{z}$; and if $l = z$, then $\overline{l} = \overline{z}$ already holds in every model of the satisfiable formula $\psi_p \land \alpha$ (by Lemma 4(1)).
3. **`N3` (`PROOF.md L87–90`, Lemma 2):** Add the 2-line bottom-up observation that every non-$\mathsf{FALSE}$ expression $g(t, a, p)$ is semantically satisfiable (so distinct $p_1 \neq p_1'$ at a Join gate have disjoint nonempty model sets and never collide into duplicate/parallel edges in $D^0$).
4. **`N4` (Repo hygiene):** Remove stray `targets/gwynne-1309.3060-xor-pc-tw/__pycache__/` before promotion.
5. **`N5` (Optional readability):** Consider replacing undefined LaTeX shorthands `\Dc`, `\vek{v}`, `\litVar{...}`, `\vp` in `PROOF.md` with standard Markdown/LaTeX (`\mathcal{D}`, `\mathbf{v}`, `x_{v_i=1}`, `\varphi`).

---

## 6. Pass-2 Re-Audit (`2026-12-02`)

Re-read the patched [`PROOF.md`](../PROOF.md) (`L80–178`), verified directory hygiene (`targets/gwynne-1309.3060-xor-pc-tw/__pycache__/` deleted), and re-ran `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -p .venv/bin/python -u targets/gwynne-1309.3060-xor-pc-tw/verify.py` (`exit 0`, `4.58s` real / `3.16s` user, `PASS: all verification suites succeeded (Suites 0-2).`).

### Verified Fixed
- **`B1` (`PROOF.md L161–167`, Lemma 6):** Replaced the ambiguous $\psi_p'$ paragraph with the complete, self-contained literal-homomorphism $s$ induction over unit-propagation derivations $q_1, \dots, q_t$ from $(\psi_p \land \Delta) \land \alpha'$, rigorously handling $\alpha'$, $\Delta$-clauses, non-tautological $s(C)$ (including literal collision), and tautological $s(C)$ cases. **FIXED.**
- **`N1` (`PROOF.md L132–135`, Lemma 4):** Removed stray `"Wait — "` scratch phrasing and added explicit $\psi_p \land \alpha \not\vdash_1 \bot$ hypothesis covering both parts (1) and (2). **FIXED.**
- **`N2` (`PROOF.md L148`, Lemma 5):** Cleanly handles missing-leaf variables $z \notin V$ for both $l = \overline{z}$ and $l = z$. **FIXED.**
- **`N3` (`PROOF.md L90`, Lemma 2):** Added bottom-up semantic satisfiability observation for non-$\mathsf{FALSE}$ expressions $g(t, a, p)$ ensuring distinct Join branches never create duplicate parallel edges in $D^0$. **FIXED.**
- **`N4` (Repo hygiene):** Stray `__pycache__/` removed. **FIXED.**

### Final Verdict
**PASS** (`0` blockers remaining; ready for promotion to `reported` / `RESULTS.md`). Carry disclosures: `written proof, internally audited` (not external peer review); reliance on Korhonen (FOCS 2021 / *SICOMP*) or Bodlaender et al. (*SICOMP* 2016) for Theorem 1 (`con:relxorcnfptw`), while Corollary 2 (`con:relxorcnfp`) also has a self-contained width-$c(F)$ path decomposition requiring no black-box treewidth algorithm; paywalled Springer *LATA 2014* (`10.1007/978-3-319-04921-2_33`), *Constraints* 2022 (`10.1007/s10601-022-09331-2`), and non-OA citers covered via open arXiv preprints (`1309.3060v2`, `1406.7398v2`, `1909.06673`, `1311.4289`), Crossref metadata, and S2 citation contexts.

