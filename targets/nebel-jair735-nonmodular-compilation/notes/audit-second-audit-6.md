# Independent Blind Adversarial Pass-1 Pro Audit (#2) — `audit-6`

- **Target:** `targets/nebel-jair735-nonmodular-compilation/`
- **Canonical Source Checked:** B. Nebel, *On the Compilability and Expressive Power of Propositional Planning Formalisms*, *Journal of Artificial Intelligence Research* **12** (2000), pp. 271–315 (`doi:10.1613/jair.735`, VoR PDF `https://www.jair.org/index.php/jair/article/download/10258/24435`, verified `45` pages, `293,782` bytes, SHA-256 `9a5879ba9e80ff1c7f9d94049b24e73c8dc430f264ac2979ab21ef72e3eb1eee`).
- **Blindness Attestation:** Read **only** `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *JAIR* VoR PDF (plus public bibliographic search for Filmus–Ishai–Kaplan–Kindler *CCC 2020* / *Comput. Complexity* 2024). Did **not** read `AUDIT.md`, any file in `notes/`, or any board posts. Did **not** modify `TARGET.md`, `PROOF.md`, or `verify.py`.
- **Verdict:** **`NEEDS_FIX`** (Core Theorem A probabilistic/information-theoretic architecture and Corollary B result are **mathematically sound**, but there are **3 concrete substantive defects** — including two reproducible formal-semantics counterexamples against written formulas in `PROOF.md` under Nebel's verbatim definitions and a direct internal contradiction / scope mismatch between `PROOF.md` and `TARGET.md` — plus 5 minor technical/notational nits. All are cleanly fixable in ~20 lines without altering the proof strategy.)

---

## 1. Executive Summary of Findings

### Core Mathematical Assessment
- **Theorem A ($\mathcal{S}_{\mathcal{C}} \not\preceq^c \mathcal{S}_{\mathcal{BI}}$, all 36 separations of Corollary 12 unconditionally for arbitrary non-modular, even uncomputable/non-uniform $t_i, t_g$):** The core proof mechanism — (Step 1) bounding the shared atom pool $\Sigma'_0$ via the trivial no-op domain $\Xi_0$; (Step 2) positive-only idempotent block truth-table $\mathcal{S}_{\mathcal{C}}$ domains $\Xi_f$; (Step 3) collapsing a single unconditional $\mathcal{S}_{\mathcal{BI}}$ plan $\Delta^*$ over $x \in X$ to an $f$-independent pool of $2^{4m}$ deterministic partial functions $y^*_{D_0, S_0}$; and (Step 4) adaptive entropy-guided block reveal with subadditivity, base-2/nat KL conversion, Pinsker's inequality, heavy/light slicing, Hoeffding concentration (`0.0324`), $0.70^r < 1/T$, and union bound `< 1` — is **genuinely sound, non-circular, and clever**. In particular, Step 4's predictable filtration ($\mathcal{F}_{s-1}$ uniquely determines $j_s \in U_{s-1}$ so $f_{j_s}$ is conditionally uniform on $\{0,1\}^{2^w}$ given $\mathcal{F}_{s-1}$) and all numerical constants check out exactly.
- **Corollary B (Full Table 1 for non-modular $\mathsf{AC}^0$):** Mathematically true across all 36 class-pair cells of Nebel's Table 1 (p. 291).

### Substantive Defects Requiring Fix (`NEEDS_FIX`)

1. **[MUST FIX — Substantive formal-semantics gap & literal counterexample in Theorem A Steps 1 & 3] Nebel's $\widehat{\Sigma}$ contains $\top$ and $\bot$, and plan validity uses entailment $Res(\mathbf{I}, \Delta) \models \mathbf{G}$, not literal subset $\mathbf{G} \subseteq Res(\mathbf{I}, \Delta)$:**
   - **Nebel (2000) verbatim:** §2.1 p. 273 defines $\widehat{\Sigma} := \Sigma \cup \{\neg a : a \in \Sigma\} \cup \{\top, \bot\}$ (size $2|\Sigma| + 2$, explicitly including the constants $\top$ and $\bot$); p. 274 defines $\neg L := \{p \mid \neg p \in L\} \cup \{\neg p \mid p \in L\}$ and consistency as containing neither complementary literals nor $\bot$; p. 277 defines $\mathbf{I}, \mathbf{G} \subseteq \widehat{\Sigma}$ and a solution as $Res(\mathbf{I}, \Delta) \not\models \bot$ and $Res(\mathbf{I}, \Delta) \models \mathbf{G}$. Nebel actively uses $\top$ and $\bot$ in operators (e.g., Ex. 1 p. 274, Lemma 8 p. 289).
   - **Defect in `PROOF.md`:** Line 7 misstates $\widehat{\Sigma} := \Sigma \cup \{\neg a : a \in \Sigma\}$ (omitting $\top, \bot$), and Step 3 (*Proof of Claim*, line 88) asserts $\Delta^*$ solves $F(\Xi_f, \mathbf{I}_x, \mathbf{G}_y)$ iff $G'_y$ is consistent and $G'_y \subseteq \gamma^*(I'_x, \Delta^*)$.
   - **Reproducible counterexample:** Under Nebel's verbatim definitions, a legal non-modular compilation scheme may output $\top \in t_g(\Sigma, \mathbf{G}_y)$ (e.g., $t_g(\Sigma, \mathbf{G}_y) = \{\top, p_0\}$ while $\top \notin f_i(\Xi_f) \cup t_i(\Sigma, \mathbf{I}_x) \cup A(\Delta^*)$, with empty plan $\Delta^* = \langle \rangle$ and $t_i(\Sigma, \mathbf{I}_x) = \{p_0\}$). Then:
     - Under `PROOF.md`'s definition of $\widehat{\Sigma}$, Step 1's claim $t_g(\Sigma, \mathbf{G}) \subseteq \widehat{\Sigma'_0}$ is **false**.
     - Under Nebel's actual $\widehat{\Sigma'_0}$ (which includes $\top$), $\top \in S_0$, so Step 3's Claim checks $t_g(\Sigma, \mathbf{G}_y) \cap S_0 \subseteq t_i(\Sigma, \mathbf{I}_x)$, requiring $\top \in t_i(\Sigma, \mathbf{I}_x)$ — which evaluates to **False** even though $Res(I'_x, \Delta^*) \models G'_y$ is **True**! Also $|\widehat{\Sigma'_0}| = 2m + 2$, not $2m$, and $\overline{\{\top\}}$ is undefined under Nebel's $\neg L$.
     - Confirmed in clean-room script (`TOP_COUNTEREXAMPLE_CONFIRMED (nebel=True, unpatched_claim=False)`).
   - **Exact fix (3 lines):** Introduce $\Sigma^{\pm} := \Sigma \cup \{\neg a : a \in \Sigma\}$ (size $2|\Sigma|$) alongside Nebel's $\widehat{\Sigma} = \Sigma^{\pm} \cup \{\top, \bot\}$. State the exact semantic entailment equivalence for any consistent $S \subseteq \widehat{\Sigma'}$ and $G \subseteq \widehat{\Sigma'}$:
     $$S \models G \iff G \text{ is consistent (no } \bot \text{ and no } \{a, \neg a\}\text{)} \;\wedge\; (G \setminus \{\top\}) \subseteq S.$$
     Define $A(\Delta^*)$ as the last non-constant ($\Sigma'_f^{\pm}$) literals set by $\Delta^*$ (since $\bot$ cannot appear in active effects of a legal plan, and $\top$ is a tautology), $D(\Delta^*) := \overline{A(\Delta^*)}$, and $D_0, S_0 \subseteq (\Sigma'_0)^{\pm}$ (preserving $|\Sigma'_0^{\pm}| = 2m$ and the exact pool size $2^{4m}$). Replace $t_g(\Sigma, \mathbf{G}_y)$ by $t_g(\Sigma, \mathbf{G}_y) \setminus \{\top\}$ in the two set conditions of the Claim (while keeping "$t_g(\Sigma, \mathbf{G}_y)$ is consistent", explicitly noting $\bot \notin t_g$). Also extend `verify.py`'s $\mathcal{S}_{\mathcal{BI}}$ check to include $\top/\bot$. Verified 100% across 2,568 randomized trials with $\top/\bot$ (`patched_with_TOP_BOT_checks=2568 (100% match)`).

2. **[MUST FIX — Substantive formal-semantics bug & omissions in Corollary B's $\mathcal{S}_{\mathcal{LIC}}$ $\mathsf{AC}^0$ simulation (`PROOF.md` §3 item 1)]:**
   - **Literal counterexample to `PROOF.md`'s $\mathrm{def\_no\_fire}$ formula:** `PROOF.md` line 142 writes:
     $$\mathrm{def\_no\_fire}(c, s_{t-1}) = \bigvee_{\ell \in c} (\neg \ell \in s_{t-1}).$$
     Take a legal $\mathcal{S}_{\mathcal{LIC}}$ operator with an inconsistent effect condition $c = \{a, \neg a\} \Rightarrow b$ (or $\bot \in c$) applied to partial state $s_{t-1} = \emptyset$ (where $a$ is unknown). Under Nebel's verbatim semantics (pp. 275–276), no model $s \models \emptyset$ satisfies $c$, so $A(\emptyset, post) = P(\emptyset, post) = \emptyset$ and the transition is **legal**. Yet `PROOF.md`'s formula evaluates $\mathrm{def\_no\_fire}(\{a, \neg a\}, \emptyset) = (\neg a \in \emptyset) \vee (a \in \emptyset) = \mathrm{False}$, wrongly marking $b$ as potentially active ($b \in P \setminus A$) and rejecting a legal step! (Also fails if $\top \in c$, where $\neg \top$ is undefined.) Confirmed in clean-room script (`CONTRADICTORY_COND_COUNTEREXAMPLE_CONFIRMED`).
   - **Missing mandatory checks in the $\mathcal{S}_{\mathcal{LIC}}$ circuit:** Line 142 defines $\mathrm{def\_fire}$ and $\mathrm{def\_no\_fire}$, then jumps straight to preconditions and goal without stating:
     1. initial state consistency check $I'_x \not\models \bot$;
     2. the per-effect-literal $A(s_{t-1}, post(o)) = P(s_{t-1}, post(o))$ check: for every effect literal $e$ (after splitting multi-literal heads $c \Rightarrow L$ into singletons), $\bigl(\bigvee_{c \Rightarrow e} \neg\mathrm{def\_no\_fire}(c, s_{t-1})\bigr) \implies \bigl(\bigvee_{c \Rightarrow e} \mathrm{def\_fire}(c, s_{t-1})\bigr)$ — crucially grouped by effect literal $e$, NOT per rule (e.g., $\{a \Rightarrow b, \top \Rightarrow b\}$ on $s_{t-1} = \emptyset$ is legal because $b \in A = P$ even though $a \Rightarrow b$ is neither definitely firing nor definitely blocked; cf. Nebel p. 285);
     3. active-effect consistency $A_t \not\models \bot$ ($\bot \notin A_t$ and no $\{a, \neg a\} \subseteq A_t$);
     4. the literal-pair update formulas $(a \in s_t) \equiv (a \in A_t) \vee ((a \in s_{t-1}) \wedge \neg(\neg a \in A_t))$ and symmetrically for $\neg a$;
     5. proper $\top/\bot$ handling in `pre(o)` and `G'`.
   - **Non-modular Corollary 15 & positive Table 1 entries justification:** Nebel's published proof of **Corollary 15** (p. 297) invokes Proposition 4 (transitivity) to generalize Theorem 14 ($\mathcal{S}_{\mathcal{BI}} \not\preceq^p \mathcal{S}_{\mathcal{BC}}$) to target formalisms with $\mathcal{I}$ such as $\mathcal{S}_{\mathcal{LIC}} \not\sqsubseteq \mathcal{S}_{\mathcal{BC}}$. Because transitivity can fail for non-modular schemes, `PROOF.md` should state explicitly that Corollary 15 holds directly without transitivity because Proposition 13 ($\mathcal{Y}$-$p$-PLANEX $\in \mathsf{NP}$) holds for every target formalism $\mathcal{Y} \notin \{\mathcal{S}_{\mathcal{BIC}}, \mathcal{S}_{\mathcal{BI}}\}$, so Theorem 14's exact $\mathsf{coNP} \subseteq \mathsf{NP/poly}$ argument applies directly to every such $\mathcal{Y}$ (and to both $\mathcal{S}_{\mathcal{BI}}$ and $\mathcal{S}_{\mathcal{BIC}}$ via $\mathcal{S}_{\mathcal{BI}} \sqsubseteq \mathcal{S}_{\mathcal{BIC}}$). Likewise, note explicitly that all positive `=` and `$\sqsubseteq$` entries in Table 1 remain valid for $\mathsf{AC}^0$ because Theorem 6 and Lemmas 7–8 have modular depth-$\le 2$ $\mathsf{AC}^0$ state translations.
   - Patched $\mathcal{S}_{\mathcal{LIC}}$ constant-depth simulation verified 100% against verbatim Nebel `Mod(S)` semantics across 2,000 randomized tests (`patched_ac0_checks=2000 (100% match)`).

3. **[MUST FIX — Direct internal contradiction, missing pairs, and inverted phrasing on the remaining open scope for non-modular $\mathsf{P}$]:**
   - **Direct internal contradiction in `PROOF.md`:** Line 146 writes: *"Only Theorem 18 / Corollary 19 ($\mathcal{S}_{\mathcal{B}}, \mathcal{S}_{\mathcal{BC}} \not\preceq^c \mathcal{Y}$ for $\mathcal{Y} \sqsubseteq \mathcal{S}_{\mathcal{LIC}}$) remains open when $t_i$ is an arbitrary non-modular polynomial-time function."* Because $[\mathcal{S}_{\mathcal{LI}}] = \{\mathcal{S}, \mathcal{S}_{\mathcal{L}}, \mathcal{S}_{\mathcal{I}}, \mathcal{S}_{\mathcal{LI}}\} \sqsubseteq \mathcal{S}_{\mathcal{LIC}}$, this states that $\mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LI}}]$ remains open — **directly contradicting Theorem A (line 18)**, which already proved $\mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LI}}]$ unconditionally (4 of the 36 separations)!
   - **Omission of $\mathcal{S}_{\mathcal{B}} \not\preceq^c [\mathcal{S}_{\mathcal{LI}}]$ in `TARGET.md` (lines 40, 56) and `PROOF.md` (line 153):** Those three lines write *"Only Theorem 18 / Corollary 19 ($\mathcal{S}_{\mathcal{B}}, \mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LIC}}]$) remains open"*, omitting the 4 pairs $\mathcal{S}_{\mathcal{B}} \not\preceq^c [\mathcal{S}_{\mathcal{LI}}]$ (part of Corollary 19 and Table 1 cell $(\mathcal{S}_{\mathcal{B}}, [\mathcal{S}_{\mathcal{LI}}])$) from *both* the proved non-modular $\mathsf{P}$ results and the open list!
   - **Inverted wording in `TARGET.md` line 40:** *"Only Theorem 18 / Corollary 19 ($\mathcal{S}_{\mathcal{B}}, \mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LIC}}]$) remains open for arbitrary non-modular polynomial-time $(t_i, t_g)$. Refuting it reduces to the open IPPP conjecture..."* — "Refuting it" refers to the non-compilability theorem (the opposite direction!); the true implication is `IPPP =>` $\mathcal{S}_{\mathcal{B}} \not\preceq^c [\mathcal{S}_{\mathcal{LIC}}]$, i.e., **proving** it (refuting compilability $\mathcal{S}_{\mathcal{B}} \preceq^c [\mathcal{S}_{\mathcal{LIC}}]$) reduces to IPPP.
   - **Bonus mathematical sharpening (recommended optional fix):** In fact, $\mathcal{S}_{\mathcal{B}} \not\preceq^c \mathcal{S}_{\mathcal{LI}}$ (all 4 pairs $\mathcal{S}_{\mathcal{B}} \not\preceq^c [\mathcal{S}_{\mathcal{LI}}]$) is **unconditionally provable** even for uncomputable non-modular $(t_i, t_g)$ in ~15 lines! Take $\Xi_f = \langle \{p_1, \dots, p_n, g\}, \{\langle \{\Phi_f\}, \{g\} \rangle\} \rangle \in \mathcal{S}_{\mathcal{B}}$ with $\Phi_f(x) = \bigoplus_{t=1}^k f_t(x^{(t)})$ (balanced XOR tree of $k$ block DNFs: formula size $O(k^2 \cdot w \cdot 2^w) = O(n^{a+5})$). Any fixed $\mathcal{S}_{\mathcal{LI}}$ plan $\Delta^*$ of length $\le L_0$ has literal-conjunction preconditions and unconditional effects, so backward regression reduces acceptance on fixed goal $\{g\}$ to $t_i(\Sigma, \mathbf{I}_x)$ consistent $\wedge$ $R_0 \subseteq t_i(\Sigma, \mathbf{I}_x)$ $\wedge$ $t_i(\Sigma, \mathbf{I}_x) \cap F_0 = \emptyset$ for a pair $(R_0, F_0) \in ((\Sigma'_0)^{\pm})^2$ (at most $2^{4m}$ fixed sets $S_{R_0, F_0}$; verified across 5,000 random trials in clean-room script). Any $S$ of size $\ge 2^n / (4T)$ has a block $j$ with $H_2(Z_j) \ge w - \frac{\log_2(4T)}{k} \ge w - 1$, hence support $|U_j| \ge 2^{w-1}$, so conditioning on $(f_t)_{t \neq j}$ gives $\Pr_f[\Phi_f \equiv 1 \text{ on } S] \le 2^{-2^{w-1}}$, and union bound plus pairwise-independent Chebyshev on $|\Phi_f^{-1}(1)| \ge 2^n/4$ gives failure probability $\le 2^{4m} 2^{-2^{w-1}} + 4 \cdot 2^{-n} < 1$. Including this short proposition would make `TARGET.md`'s statement that literally *only* the 8 pairs $\mathcal{S}_{\mathcal{B}}, \mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LIC}}]$ remain open for non-modular $\mathsf{P}$ (blocked by IPPP) 100% exact! Otherwise, explicitly list $\mathcal{S}_{\mathcal{B}} \not\preceq^c [\mathcal{S}_{\mathcal{LI}}]$ as open for non-modular $\mathsf{P}$ and remove $\mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LI}}]$ from line 146.

### Minor Technical / Notational Nits (Fix in Same Pass)

4. **Step 1 (line 38):** *"every atom set $\Sigma$ with $|\Sigma| \le 4n$"* implicitly requires standard $O(\log n)$-bit atom encodings (true for the concrete $\Sigma$ in Step 2, which has bit-length $O(n \log n)$, though false for arbitrary subsets of the countably infinite universe $\mathbf{\Sigma}$ with huge encodings; cf. Nebel footnote 7 p. 282). Specify standard-encoded atom names (or apply Step 1 directly to the concrete $\Sigma$ of Step 2).
5. **Step 2 (line 60):** Writes effect conditions with the $\mathcal{B}$-connective $\bigwedge_{j=1}^w \mathrm{pos}(t, j, u_j)$ instead of Nebel's set-of-atoms syntax $\{\mathrm{pos}(t, j, u_j) : j \in [w]\} \Rightarrow \{q_t\}$. Since $\mathcal{S}_{\mathcal{C}}$ forbids Boolean connectives, use set notation (and note Nebel's notation $R / Res$ vs $\gamma / \gamma^*$, $\Rightarrow$ vs $\triangleright$). Also note p. 277 allows inconsistent $\mathbf{I}, \mathbf{G}$ in $\mathcal{S}_{\mathcal{BI}}$ (unlike line 7's parenthetical).
6. **Step 2 (lines 67–70):** Mixes `$< O(n^{a+4} \log n)$` with big-$O$, and defines $T := \sum_{s=0}^{L_0} |\mathbf{O}'_f|^s$ (which depends on $f$) only to redefine $T = \lfloor n^C \rfloor$ in a parenthetical two lines later (and $n^C$ is already an integer). Define $T := n^C$ upfront as the $f$-independent upper bound on $\sum_{s=0}^{L_0} |\mathbf{O}'_f|^s$.
7. **Step 4 (line 116):** Writes $\sum_{u \in H_s} p_u < 2 \cdot \mathrm{TV}(Z_{j_s}, U_w) \le 0.02$. When $H_s = \emptyset$ and $Z_{j_s} = U_w$ ($\mathrm{TV} = 0$), strict `<` fails ($0 < 0$ is false). Change `<` to `<=`.
8. **Step 4 (line 122):** States $W_u \in [\min(N_{u,0}, N_{u,1}), \max(N_{u,0}, N_{u,1})]$ of width $|N_{u,1} - N_{u,0}| \le b_u$; explicitly note $W_u \in [0, b_u]$ so Hoeffding's inequality directly uses denominator $\sum_{u \in L_s} b_u^2 > 0$ without needing a separate case when $N_{u,0} = N_{u,1}$ for all $u \in L_s$.

---

## 2. Detailed Line-by-Line Verification Against Nebel (2000) VoR PDF

| Nebel (2000) Item | VoR PDF Location | Checked Against `TARGET.md` / `PROOF.md` | Status |
|---|---|---|---|
| Metadata (pp. 271–315, submitted 02/00, published 05/00, 45 pp., 293,782 bytes, SHA-256, copyright) | PDF p. 1 | Exact match to all metadata fields in `TARGET.md`. | **PASS** |
| §7 p. 310 open question verbatim quote | PDF p. 40 (p. 310) | Word-for-word match (only italics on *non-modular* dropped in blockquote). | **PASS** |
| §2.1 $\widehat{\Sigma}$, $\neg L$, consistency, $R(S, o)$, $Res(\mathbf{I}, \Delta)$, plan validity $Res(\mathbf{I}, \Delta) \models \mathbf{G}$ | PDF pp. 3–8 (pp. 273–278) | `PROOF.md` omits $\top, \bot \in \widehat{\Sigma}$ and equates $\models$ with $\subseteq$ in Step 3 & Corollary B (**Defect #1**). | **NEEDS_FIX** |
| §2.2 $\mathcal{S}$-family & Figure 1 (12 formalisms, specialization $\sqsubseteq$) | PDF pp. 8–9 (pp. 278–279) | 12 formalisms and specialization poset match; Step 2 $\Xi_f \in \mathcal{S}_{\mathcal{C}}$ is valid (minor set vs $\bigwedge$ notation nit #5). | **PASS (nit)** |
| §3.2 Compilation schemes $\langle f_\xi, f_i, f_g, t_i, t_g \rangle$, validity, $\preceq^1, \preceq^c, \preceq^p$, Props. 4–5 | PDF pp. 12–13 (pp. 282–283) | Step 1's $t_i, t_g \subseteq \widehat{\Sigma'_0}$ follows rigorously from validity of $F(\Xi_0, \mathbf{I}, \mathbf{G})$ (modulo $\top,\bot$ in Defect #1 and atom-name encoding nit #4). Avoiding non-modular transitivity in Theorem A via $\mathcal{S}_{\mathcal{C}} \sqsubseteq \mathcal{X}$ and $\mathcal{Y} \sqsubseteq \mathcal{S}_{\mathcal{BI}}$ is exact. | **PASS (Defect #1 / nit)** |
| §4 Theorem 6, Lemmas 7–8, Theorem 9 ($[\mathcal{S}_{\mathcal{LI}}], [\mathcal{S}_{\mathcal{LIC}}]$) | PDF pp. 14–20 (pp. 284–290) | Verified visually: $t_i, t_g$ in Thm 6 and Lemmas 7–8 are all modular depth-$\le 2$ $\mathsf{AC}^0$. | **PASS** |
| §5.1 Table 1, Lemma 10, Theorem 11, Corollary 12 (36 pairs) | PDF pp. 21–24 (pp. 291–294) | All $6 \times 6 = 36$ pairs with $\mathcal{C} \to$ no-$\mathcal{C}$ follow directly from $\mathcal{S}_{\mathcal{C}} \not\preceq^c \mathcal{S}_{\mathcal{BI}}$ without transitivity. | **PASS** |
| §5.3 Prop. 13, Theorem 14, Corollary 15 | PDF pp. 26–27 (pp. 296–297) | Holds for non-modular $\mathsf{P}$ (hence $\mathsf{AC}^0$) assuming $\Sigma_3^p \neq \Pi_3^p$, provided Prop. 13 is invoked directly in Thm. 14's proof (avoiding Nebel's Prop. 4 transitivity in Cor. 15). | **PASS (clarify)** |
| §5.5 Prop. 16, Lemma 17, Theorem 18, Corollary 19 | PDF pp. 29–31 (pp. 299–301) | $\mathcal{S}_{\mathcal{B}}, \mathcal{S}_{\mathcal{BC}} \not\preceq^c \mathcal{S}_{\mathcal{LIC}}$ holds for non-modular $\mathsf{AC}^0$, but `PROOF.md`'s $\mathcal{S}_{\mathcal{LIC}}$ simulation formula has a bug on contradictory effect conditions and omits mandatory $A=P$ and consistency checks (**Defect #2**). Open-scope summary for non-modular $\mathsf{P}$ has internal contradiction & omission on $[\mathcal{S}_{\mathcal{LI}}]$ (**Defect #3**). | **NEEDS_FIX** |
| External IPPP citations (FIKK *CCC 2020*, *LIPIcs* 169:17; *Comput. Complexity* 2024; Rothblum) | Web verification | Both DOIs (`10.4230/LIPIcs.CCC.2020.17`, `10.1007/s00037-024-00251-6`), authors, $n + n/\log^{\omega(1)} n$ bound, and Rothblum reference verified real and accurate. | **PASS** |

---

## 3. Verification of Theorem A Steps 1–4 (Adversarial Stress Tests)

- **Step 1:** $\Xi_0 = \langle \Sigma, \{\langle \emptyset, \emptyset \rangle\} \rangle$ is valid in $\mathcal{S}_{\mathcal{C}}$, non-empty operator set, bit-length $O(n \log n)$ for standard-indexed atom names. Validity of $F(\Xi_0, \mathbf{I}, \mathbf{G})$ forces $t_i(\Sigma, \mathbf{I}), t_g(\Sigma, \mathbf{G}) \subseteq \widehat{\Sigma'_0}$ (including $\top, \bot$ per Nebel p. 273; **Defect #1**), with $m = |\Sigma'_0| \le n^a$. Edge cases checked: $m = 0$ ($\Sigma'_0 = \emptyset$) works; disjoint or partially overlapping $\Sigma'_0$ vs $\Sigma'_f$ works without requiring $\Sigma'_0 \subseteq \Sigma'_f$.
- **Step 2:** $|\Sigma| = 2n + 2k + 1 \le 4n$ holds strictly for all $k \ge 1, w \ge 2$ (since $2k(w-1) - 1 \ge 1$). Complete consistent $\mathbf{I}_x$, positive goal $\mathbf{G}_y \subseteq \Sigma$, positive-only conditional effects, no conflicts, idempotent $R(R(\mathbf{I}_x, o_f), o_f) = R(\mathbf{I}_x, o_f)$, 0-step blocked by $\neg \mathrm{done} \in \mathbf{I}_x$ and $\mathrm{done} \in \mathbf{G}_y$, 1-step succeeds iff $y = h_f(x)$, no plan of any length iff $y \neq h_f(x)$. Bit-length $O(k \cdot 2^w \cdot w \cdot \log n) = O(n \cdot 2^w \cdot \log n) \le n^{a+5}$ for large $k$; $|\mathbf{O}'_f| \le (n^{a+5} + 2)^K \le n^{(a+5)K+1}$; $\sum_{s=0}^{L_0} |\mathbf{O}'_f|^s \le (|\mathbf{O}'_f| + 1)^{L_0} \le n^C =: T$ holds for all $|\mathbf{O}'_f| \ge 0$ (including empty $\mathbf{O}'_f = \emptyset$ and empty plan $\Delta^* = \langle \rangle$) and $L_0 \ge 1$.
- **Step 3:** Pigeonhole gives $\Delta^*$ of length $\le L_0$ and $X \subseteq \{0, 1\}^n$ with $|X| \ge 2^n / T$. Arbitrary Boolean preconditions in $\mathcal{S}_{\mathcal{BI}}$ may select an $f$-dependent subset $X$, but once $x \in X$ is fixed, changing $\mathbf{G}_{h_f(x)}$ to $\mathbf{G}_y$ leaves $I'_x$, every precondition check, and $Res(I'_x, \Delta^*)$ completely unchanged. On non-constant literals $\Sigma'_0^{\pm}$, the $(D_0, S_0)$ characterization is 100% exact across all cases (empty plan, delete-then-readd, add-then-delete, $f_i \cap D(\Delta^*) \neq \emptyset$, inconsistent $t_g$, partial states, overlapping/disjoint $\Sigma'_0$ vs $\Sigma'_f$); only $\top/\bot$ handling requires the 3-line patch of **Defect #1**. Singularity $C_{D_0, S_0}(x) = \{h_f(x)\}$ for all $x \in X$ follows cleanly from soundness/completeness of $\mathbf{f}$.
- **Step 4:**
  - **Conditional independence:** By induction on $s$, $(f_{j_1}, \dots, f_{j_{s-1}})$ and the fixed deterministic $y^*$ uniquely determine the entire history $(j_1, X_1, \dots, j_{s-1}, X_{s-1}, j_s)$ with $j_s \notin \{j_1, \dots, j_{s-1}\}$; thus each realization event is a cylinder on coordinates $\{j_1, \dots, j_{s-1}\}$, so conditioned on $\mathcal{F}_{s-1}$, $\{f_{j_s}(u) : u \in \{0, 1\}^w\}$ are i.i.d. uniform in $\{0, 1\}$. **Airtight.**
  - **Entropy, KL (bits vs nats), and Pinsker:** $H_2(Z) = \log_2 |X_{s-1}| \ge n - \log_2 T$, subadditivity gives $\sum_{j \in U_{s-1}} (w - H_2(Z_j)) \le \log_2 T$, $|U_{s-1}| = k - s + 1 \ge k/2$, $D_{\mathrm{KL}}^{\mathrm{nat}}(Z_{j_s} \| U_w) = (\ln 2)(w - H_2(Z_{j_s})) \le \frac{2 (\ln 2) \log_2 T}{k} \le 2 \cdot 10^{-4}$, Pinsker $\mathrm{TV}(Z_{j_s}, U_w) \le \sqrt{\frac{1}{2} D_{\mathrm{KL}}^{\mathrm{nat}}} \le 0.01$. **Exact.**
  - **Heavy/light split & Hoeffding:** $\sum_{u \in H_s} p_u \le 2\,\mathrm{TV} \le 0.02$ (change `<` to `<=`, nit #7), $\sum_{u \in L_s} b_u^2 \le 2 \cdot 2^{-w} |X_{s-1}|^2$, $\mathbb{E}[W_{\mathrm{light}} \mid \mathcal{F}_{s-1}] \le 0.50 |X_{s-1}|$, deviation threshold $0.70 - 0.02 - 0.50 = 0.18 = 9/50$, Hoeffding exponent $2 \cdot (9/50)^2 / 2 = 81/2500 = 0.0324$. **Exact.**
  - **Shrinkage & union bound:** $r = \lceil 2 \log_2 T \rceil + 1 \implies 0.70^r \le 0.70 \cdot (0.49)^{\log_2 T} < 0.50^{\log_2 T} = 1/T$ (including $T = 1$); $2^{4m} r \exp(-0.0324 \cdot 2^w) \le \exp((4 \ln 2) n^a + \ln r - 0.0324 k^{a+3}) \to 0 < 1$ because $n^{a+2} = \Theta(k^{a+2} (\log k)^{a+2}) = o(k^{a+3})$. **Exact and non-circular.**

---

## 4. Verifier Execution and Clean-Room Adversarial Output

### 4.1 Target `verify.py` Execution

Command:
```text
.venv/bin/python -B -W error -u targets/nebel-jair735-nonmodular-compilation/verify.py
```
Exit code: `0`. `__pycache__` directories under target: `0`.

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=3370 imports=['ast', 'sys'] | SC_BLOCK_DOMAIN_OK funcs=5 pairs_checked=320 atoms=13 idempotent=True | SBI_IDENTITY_OK plans=4 checks=360 exact_match=True | MARTINGALE_AND_POOL_OK mean_sum=88/176 distinct_ystar=50 minimax_agree=4/16 consts=OK | ALL_CHECKS_PASSED
```

### 4.2 Independent Zero-Shared-Code Clean-Room Script Verbatim Output

An independent Python script was written from scratch in `/tmp/audit6_cleanroom.py` (deleted after execution) implementing Nebel (2000) §2.1 model-theoretic `Mod(S)` semantics for $\mathcal{S}_{\mathcal{BI}}$ and $\mathcal{S}_{\mathcal{LIC}}$ (including $\top, \bot$), testing the `PROOF.md` counterexamples and patched characterizations, independently verifying $\Xi_f$ for $k = 3, w = 2$, checking exact rational constants and explicit finite thresholds, checking the bonus $\mathcal{S}_{\mathcal{B}} \to \mathcal{S}_{\mathcal{LI}}$ regression identity, and independently AST-auditing `verify.py`.

Command:
```text
.venv/bin/python -B -W error -u /tmp/audit6_cleanroom.py
```
Exit code: `0`.

Verbatim stdout:
```text
SBI_STEP3_AUDIT: no_const_valid_checks=2526 (100% match) | TOP_COUNTEREXAMPLE_CONFIRMED (nebel=True, unpatched_claim=False) | patched_with_TOP_BOT_checks=2568 (100% match)
SLIC_COROLLARY_B_AUDIT: CONTRADICTORY_COND_COUNTEREXAMPLE_CONFIRMED (nebel_legal=True, unpatched_def_no_fire=False) | multi_rule_AeqP_ok=True | patched_ac0_checks=2000 (100% match)
SC_BLOCK_DOMAIN_K3_W2: funcs=4 pairs_checked=2048 atoms=19 idempotent=True
STEP4_CONSTANTS_AND_THRESHOLDS: dev=9/50 hoeff=81/2500 shrink_sq=49/100<1/2 | concrete(a=2,K=2,L0=5) -> k=32768000 w=125 n=4096000000 r=5111 kl_bound=1.081e-04 log_union_bound=-1.38e+36<0
SB_TO_SLI_REGRESSION_CHECK: checks=5000 (100% exact match)
INDEPENDENT_VERIFY_PY_AST_AUDIT: nodes=3370 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] unaryops=['Not'] const_types=['NoneType', 'bool', 'int', 'str']
CLEANROOM_AUDIT6_COMPLETE
```

---

## 5. Verdict and Actionable Fix Checklist

**Verdict: `NEEDS_FIX`**

1. **`PROOF.md` §1 & §2 (Steps 1, 3) + `verify.py`:** Restore Nebel's verbatim $\widehat{\Sigma} = \Sigma^{\pm} \cup \{\top, \bot\}$ and semantic entailment $Res(I'_x, \Delta^*) \models G'_y$, define $D_0, S_0 \subseteq (\Sigma'_0)^{\pm}$, and strip $\top$ from $t_g(\Sigma, \mathbf{G}_y)$ alongside $\bot \notin t_g$ consistency (fixes **Defect #1**).
2. **`PROOF.md` §3 (Corollary B):** Fix $\mathrm{def\_no\_fire}(c, s_{t-1})$ to return `True` for inconsistent $c$ (and ignore $\top$), state the initial/active-effect consistency checks, per-effect-literal $A = P$ test, and state-update formulas; explicitly note that Corollary 15 applies Proposition 13 directly inside Theorem 14 without transitivity, and that Theorem 6 / Lemmas 7–8 preserve $\mathsf{AC}^0$ (fixes **Defect #2**).
3. **`PROOF.md` §3 item 2 & Scope + `TARGET.md` Resolution Summary & Scope:** Resolve the direct contradiction on $\mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LI}}]$ (already proved by Theorem A), fix the omission of $\mathcal{S}_{\mathcal{B}} \not\preceq^c [\mathcal{S}_{\mathcal{LI}}]$ (ideally by adding the 15-line unconditional proof of $\mathcal{S}_{\mathcal{B}} \not\preceq^c \mathcal{S}_{\mathcal{LI}}$ via $\Phi_f(x) = \bigoplus_{t=1}^k f_t(x^{(t)})$ so that literally only the 8 pairs $\mathcal{S}_{\mathcal{B}}, \mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LIC}}]$ remain open for non-modular $\mathsf{P}$), and fix the inverted *"Refuting it"* phrasing in `TARGET.md` line 40 (fixes **Defect #3**).
4. **Polish nits #4–#8** in `PROOF.md` (Step 1 atom-name bit-length, Step 2 set-of-atoms syntax and upfront $T := n^C$, Step 4 `<=` on heavy-slice sum and $[0, b_u]$ Hoeffding range).


---

## 6. Pass-2 Blind Pro Re-Check (`#5419`) — `audit-6`

- **Blindness:** Remained strictly blind to `AUDIT.md` and all other files in `notes/`. Re-read only updated `TARGET.md`, `PROOF.md`, and `verify.py`.
- **Pass-2 Verdict:** **`NEEDS_FIX`** (tiny targeted fix in newly added `verify.py` oracle `step_model_theoretic`! **All 3 substantive fixes and all 5 minor nits in `TARGET.md` and `PROOF.md` are fully resolved.**)

### 6.1 Verification of Pass-1 Fixes

1. **Substantive Fix #1 ($\Sigma^{\pm}$ vs $\widehat{\Sigma} = \Sigma^{\pm} \cup \{\top, \bot\}$ and entailment $S \models G$):** **VERIFIED PASS.** `PROOF.md` §1 (lines 7–10), Step 1, Step 2, and Step 3 (lines 77–97) cleanly separate $\Sigma^{\pm}$ (size $2|\Sigma|$) from $\widehat{\Sigma} = \Sigma^{\pm} \cup \{\top, \bot\}$, state the exact entailment equivalence $S \models G \iff G \text{ consistent} \wedge (G \setminus \{\top\}) \subseteq S$, restrict $A(\Delta^*), D(\Delta^*), D_0, S_0 \subseteq (\Sigma'_0)^{\pm}$ (preserving pool size $2^{4m}$), and strip $\top$ from $f_g, t_g$ alongside $\bot \notin t_g$ consistency. `verify.py`'s `check_sbi_plan_identity` (`648` checks with `TOP_LIT` and `BOT_LIT`) matches 100%.
2. **Substantive Fix #2 (Corollary B $\mathcal{S}_{\mathcal{LIC}}$ $\mathsf{AC}^0$ simulation & Corollary 15 / Positive entries):** **VERIFIED PASS in `PROOF.md`** (but see **New Bug in `verify.py`** below!). `PROOF.md` §3.1 (lines 140–155) correctly fixes $\mathrm{def\_no\_fire}$ on inconsistent conditions $c$, includes initial/active consistency checks, precondition applicability, per-effect-literal $A = P$ grouping, literal-pair state updates, goal entailment, direct Proposition 13 invocation in Corollary 15 (avoiding non-modular transitivity), and $\mathsf{AC}^0$ preservation of Theorem 6 and Lemmas 7–8.
3. **Substantive Fix #3 (Exact disjoint Table 1 partition & phrasing):** **VERIFIED PASS.** Across all $12 \times 12 = 144$ formalism pairs ($81$ positive + $63$ separations): Corollary 15 covers $20$ pairs, Theorem A adds $31$ new pairs (out of $36$ total, explicitly including $\mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LI}}]$), leaving **exactly $12$ open pairs** for non-modular $\mathsf{P}$: $\mathcal{S}_{\mathcal{B}} \not\preceq^c [\mathcal{S}_{\mathcal{LI}}] \cup [\mathcal{S}_{\mathcal{LIC}}]$ ($8$ pairs) and $\mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LIC}}]$ ($4$ pairs). `TARGET.md` and `PROOF.md` are 100% consistent, disjoint, and fix line 40 to *"Proving it (refuting compilability $\mathcal{S}_{\mathcal{B}} \preceq^c [\mathcal{S}_{\mathcal{LIC}}]$) reduces to the open IPPP conjecture"*.
4. **All 5 Minor Nits:** **ALL VERIFIED PASS** (Step 1 standard $O(\log |\Sigma|)$-bit atom encoding; Step 2 set-of-atoms syntax without $\bigwedge$, $R/Res$ notation, upfront $f$-independent $T := n^C$, no `$< O(\cdot)$`; Step 4 `<=` on heavy-slice sum when $H_s = \emptyset$, and $[0, b_u]$ Hoeffding range + degenerate case).
5. **Formatting, Balance, Leaks, and AST Hygiene:**
   - `TARGET.md`: `raw_$$=0, raw_$=134, strip_$$=0, strip_$=134`, `body_leaks=[]`.
   - `PROOF.md`: `raw_$$=48, raw_$=1022, strip_$$=48, strip_$=1020`, `inline_backticks_with_$=['`$\\sqsubseteq$`']` (harmlessly balanced, though removing backticks around `$\sqsubseteq$` on line 141 lets LaTeX render cleanly), `body_leaks=[]`.
   - `verify.py` exits `0` (`nodes=4715`, `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `unaryops=['Not']`, `0` `__pycache__`).

### 6.2 Blocking Finding Introduced in Pass-2 (`verify.py` Oracle Quantifier Bug)

- **[MUST FIX — `verify.py` lines 362–368, `step_model_theoretic`]:** The newly added `step_model_theoretic` reference oracle in `check_slic_partial_state_ac0` computes active effects `act` using:
  ```python
  for m in models:
      e_fires = any(eval_cond_exact(m, c) for c, eh in rules if eh == e)
      if not e_fires:
          fire_all = False
  ```
  This checks $\forall m \in Mod(S),\, \exists (c \Rightarrow e) : m \models c$ instead of Nebel (2000) p. 275's definition $A(S, post) = \bigcup \{L \mid (\Gamma \Rightarrow L) \in post,\; S \models \Gamma\}$, which is $\exists (c \Rightarrow e),\, \forall m \in Mod(S) : m \models c$.
  - **Reproducible counterexample:** On the case-split operator $\{a \Rightarrow b,\; \neg a \Rightarrow b\}$ over $S = \emptyset$ (where $a$ is unknown), Nebel p. 275 gives $A(\emptyset, post) = \emptyset \neq \{b\} = P(\emptyset, post)$ (`None`, illegal), and `PROOF.md` §3.1 / `verify.py`'s `step_ac0_indicator` correctly return `None` — whereas `verify.py`'s `step_model_theoretic` wrongly returns `{(1, 1)}` (legal)! This went undetected only because none of the 6 hardcoded `rule_sets` tested $\{a \Rightarrow b,\; \neg a \Rightarrow b\}$.
  - **Exact 5-line fix:** Replace `verify.py` lines 362–368 with `e_active = any(all(eval_cond_exact(m, c) for m in models) for c, eh in rules if eh == e)` (and `if e_active: act.add(e)`), add `r_split = [(frozenset([(1, 0)]), (1, 1)), (frozenset([(0, 0)]), (1, 1))]` to `rule_sets` (testing all 27 partial states on the case-split operator, bringing `SLIC_AC0_OK` to `189` checks), and update `TARGET.md` verbatim stdout/check count.
- **Optional 1-line polishes during that same edit:**
  1. `PROOF.md` line 144: keep $\top$ heads in the per-effect-literal $A = P$ check ($e \in \widehat{\Sigma'}$, ignoring $\top$ only in consistency and state updates) so even literal syntactic set equality $A(\emptyset, \{a \Rightarrow \top\}) = \emptyset \neq \{\top\} = P(\emptyset, \{a \Rightarrow \top\})$ (Nebel p. 276) matches verbatim.
  2. `PROOF.md` line 141: write $\sqsubseteq$ instead of `` `$\sqsubseteq$` `` (so `raw_$ == strip_$ == 1020`); update `verify.py` top docstring (`gamma*` $\to$ `Res`, list check #4).

### 6.3 Pass-2 Verbatim Verification Output

`verify.py` stdout (exit code `0`, `0` `__pycache__`):
```text
AST_SELF_AUDIT=PASS nodes=4715 imports=['ast', 'sys'] | SC_BLOCK_DOMAIN_OK funcs=5 pairs_checked=320 atoms=13 idempotent=True | SBI_IDENTITY_OK plans=4 checks=648 top_bot=True exact_match=True | SLIC_AC0_OK checks=162 contra_cond=True multi_rule=True exact_match=True | MARTINGALE_AND_POOL_OK mean_sum=88/176 distinct_ystar=50 minimax_agree=4/16 consts=OK | ALL_CHECKS_PASSED
```

Clean-room Pass-2 check stdout (exit code `0`):
```text
FORMAT_CHECK TARGET.md: raw_$$=0 raw_$=134 strip_$$=0 strip_$=134 inline_$=[] body_leaks=[]
FORMAT_CHECK PROOF.md: raw_$$=48 raw_$=1022 strip_$$=48 strip_$=1020 inline_$=['`$\\sqsubseteq$`'] body_leaks=[]
PASS2_AST_AUDIT: nodes=4715 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] unaryops=['Not'] consts=['NoneType', 'bool', 'int', 'str']
VERIFY_PY_ORACLE_QUANTIFIER_BUG_CONFIRMED: rule={a=>b,~a=>b} S=empty | nebel_legal=False ac0_legal=False verify_step_model_theoretic_legal=True
```


---

## 7. Pass-3 Blind Pro Sign-Off (`#5433`) — `audit-6`

- **Pass-3 Verdict:** **`PASS`** (zero remaining defects).
- **Verified Fixes:**
  1. `verify.py` lines 351–362 (`step_model_theoretic`): quantifier order fixed to `any(all(eval_cond_exact(m, c) for m in models) for c, eh in rules if eh == e)` (matching Nebel 2000 p. 275 $A(S, post)$); `r_split = [(frozenset([(1, 0)]), (1, 1)), (frozenset([(0, 0)]), (1, 1))]` explicitly verified to return `None` on $S = \emptyset$ and tested across all $27$ partial states (`SLIC_AC0_OK checks=189`); docstring updated (`gamma*` $\to$ `Res`).
  2. `PROOF.md`: removed backticks around $\sqsubseteq$ on line 141; kept $\top$ heads in per-effect-literal $A = P$ check ($e \in \widehat{\Sigma'}$, lines 144 & 148) while dropping $\top$ from state updates; updated check count (`189`).
  3. `TARGET.md`: verbatim `verify.py` stdout updated (`nodes=4766`, `checks=189`) and matches live run character-for-character.
  4. **Hygiene & AST check (exit code `0`, `0` `__pycache__`):**
     ```text
     AST_SELF_AUDIT=PASS nodes=4766 imports=['ast', 'sys'] | SC_BLOCK_DOMAIN_OK funcs=5 pairs_checked=320 atoms=13 idempotent=True | SBI_IDENTITY_OK plans=4 checks=648 top_bot=True exact_match=True | SLIC_AC0_OK checks=189 contra_cond=True multi_rule=True exact_match=True | MARTINGALE_AND_POOL_OK mean_sum=88/176 distinct_ystar=50 minimax_agree=4/16 consts=OK | ALL_CHECKS_PASSED
     PASS3_FORMAT TARGET.md: raw=strip=(0,136) inline_$=[] leaks=[]
     PASS3_FORMAT PROOF.md: raw=strip=(48,1032) inline_$=[] leaks=[]
     PASS3_AST_OK: nodes=4766 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] unaryops=['Not']
     ```
