# Blind Adversarial Audit — `zakrzewski-cs0701022-strictly-definable-lambda`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Round:** 3 (Final)
- **Verdict:** **`PASS`**
- **Blindness:** Strict across all 3 rounds. Read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md` (own prior rounds), `notes/check-1-report.md`, `notes/novelty-gate2-watch-1.md`, and the primary source `tools/.arxiv_cache/eprint/cs_0701022.src` (`paper.tex`, 478 lines). No author scratch/attack/triage/lit notes were read.

---

## 1. Exact Statement Match (`CHARTER.md` L15)

- **Primary source verified verbatim (`paper.tex` L40–50, L54–64, L112–122, L451):** Exact match to Zakrzewski's 19.9-year-old conjecture $\mathcal{G} = \mathcal{F}$ over all simple types $\tau$ built from base type $o$ and all arities $k \ge 0$ (Church numerals $\rho(n) = \lambda f x.\; f^n x : \omega_\tau$, $\beta\eta$-equality; $\mathcal{G}$ generated from extended polynomials, $f_1^l$ for $l \ge 2$, and $f_2^l$ for $l \ge 1$). Complete exact-statement settlement ($\mathcal{F} \subseteq \mathcal{G}$, combined with Zakrzewski's `Corollary comp_cor` $\mathcal{G} \subseteq \mathcal{F}$).

---

## 2. Line-by-Line Verification of Complete Proof (`PROOF.md`, 535 lines)

All Round 1 (`#1045`) and Round 2 (`#1089`) blocking defects and polish items have been cleanly and completely resolved:

1. **Section 1 (Occurrence Labeling — `Proposition 1.1`, L34–62):** Base case $k = 0$ and $p = 0$ handled; $\eta$-long $\beta$-normal form substitution preserves normal form, decomposing $f(\vec n) = \sum_{j=1}^p c_j(\vec n)$. Sound.
2. **Section 2 (Syntactic Rigidity — `Lemmas 1–4.3`, `Corollary 4.4`, `Theorem 4`, L65–248):**
   - `Lemma 1` (No-Creation-Below-$\tau$ in $\mathcal{M}_2$), `Lemma 2` (Bijection-Head via Statman 1982), and `Lemma 3` (Conjugated Word Rigidity + Variable-Preservation Sublemma): verified sound for all $r \ge 0$.
   - `Lemma 4.1` (Dual-Color Pigeonhole Separation in $\mathcal{M}_2$, incl. $1 \le l \le s \le t$) & `Lemma 4.2` (Multi-Color Single-Copy Extraction, handling $0 \le s \le t$ leading $\lambda$-binders in $\mathrm{nf}_\beta(D^{(m_0)})$, $k \ge 1$ since $\gamma \le \tau < \tau \to \tau$, and pairwise `Lemma 4.1(1)–(2)`): verified sound.
   - `Lemma 4.3(1)–(4)` (Single-Occurrence Spine Uniqueness, Same-Copy Co-Origin tracking **only the two unique inherited template occurrences** of $(F_a, F_b)$ inside $H_k^* = H[\vec D/\vec v]$ via dummy masking/restoration at L177 & L185–189, Two-Color No-Inversion, No Spine Contribution Below $\tau$): verified sound.
   - `Corollary 4.4(1)–(2)` (No Spine Duplication & Lexicographic Ordering via `Lemma 4.3(1)` and `Lemma 4.3(3)`): verified sound.
   - `Theorem 4` ($L_a \ge 3$ Loop Rigidity, Steps 1–4, L208–247): tracks all Loop-$a$ $F_j$-occurrences in $\mathcal{F}_{\mathrm{loop}}$ (L216, L223), proves no letter of $\mathcal{F}_{t_2}$ precedes $F_{q_3}$ via `Lemma 4.3(3)` (L225), extracts $H_{t_2 - 1}$ and $H_{t_2}$ with Statman elimination of $\vec e, \mathcal{F}_{\mathrm{dum}}$ (L227–233, citing `Lemma 4.3(3)` on $R_{t_2}$ for $|u_2| > |u_1| \ge 1$), extracts $H_{t_2 + 1}$ tracking $\mathcal{F}_{t_2} \subset H_{t_2} \subset H_{t_2 + 1}$ (L240, valid for all $t_2 + 1 \le t_3 \le n_{i_a}$), cancels $\sigma_1^{-1} \circ \sigma_2 = \mathrm{id}_\tau$, and rules out outer-$c < a$ $F_j$ in $w_a$, $Y_a^*$, $\vec U^*$, and outer duplication via `Corollary 4.4(1)` (L247). Sound.
3. **Section 3 (Tree-Fold DFA $Q_d$, Protected Model $\mathcal{M}_{Q_d \times \{0, 1\}}$, Operational Semantics $\Downarrow$, `Theorems 5–6`, L251–498):**
   - `Proposition 3.1` (exact finiteness of $Q_d$ & collapse identities $\delta_a \circ \delta_c = \delta_c \circ \delta_a = \delta_a$ for $a \le c$, $\mathrm{readout}_d \circ \delta_a = \mathrm{readout}_d$): verified sound.
   - `§3.2` ($\mathrm{tag}_\sigma$, $\mathbf{P}_\sigma$ wrapping every maximal strict-subtype $\lambda$-block in $M_{\mathrm{lab}}$, $\mathbf{B}_a$ wrapping every enclosing-loop variable $y_a$ in $G_a$, leaving only outer loop binders $\lambda y : \tau$ unwrapped) & `Lemma 3.2` ($H_\sigma, K_\sigma$ logical relations): verified sound (including $r = 0$ degeneration).
   - `Theorem 5` (Exact Box-Origin Theorem — Claims A, B, C(1)–(2) with $\mathbf{P}_\sigma$ preservation) & `Corollary 5.1` (`Tag-P` unconditional; `Tag-PD` properly restricted at L403–405 to closed augmented terms whose syntactic $\mathrm{tag}_\gamma(Z)$ subterms are all closed, proved by induction on total syntactic $\mathrm{tag}$ wrapper count): verified sound.
   - Deterministic big-step evaluator $\Downarrow$ & `Lemma 3.3` (termination on $(L(\mathrm{flat}(M)), d_{\mathrm{head}}(M))$, soundness w.r.t. $\widetilde{\mathcal{W}}$, unique linear payload trace $\mathcal{T}_{\mathrm{pay}}(M)$): verified sound.
   - `Lemma 3.4` (Payload Protection Invariant ($\clubsuit$)(i)–(iii) with corrected non-enclosing $G_s$ justification at L444 covering outer $\mathbf{B}_c(y_c)$ + closed prior substitutions; Tag-Separation Invariant ($\diamondsuit$) with explicit partial-head-application check for Rules ($F_j$), ($F_r$) at L447): verified sound.
   - `Theorem 6` (Exact Spine Readout): Step A(1) (L470–478) cleanly stamps only the two unique inherited occurrences of $(F_a, F_b)$ inside $H_{t_0}^*$ (confirming $F_b^*$ occurs uniquely in $M_{t_0+1}$ strictly outside all $\mathrm{tag}(\cdots)$ subterms so Invariant ($\diamondsuit$) holds at $t_* = t_0 + 1$); Step A(2) (L480–483) tracks the unique ancestor through $t_{\mathrm{box}}$, proves zero intervening $F_j$-symbols in $(t_{\mathrm{box}}, t_{\mathrm{b}})$ via ($\clubsuit$)(iii) + ($\diamondsuit$) + `Lemma 4.3(4)` (giving $t_{\mathrm{a}} < t_{\mathrm{box}} < t_{\mathrm{b}}$), and invokes `Lemma 3.4(1)(i)` + `Corollary 5.1(2)` + `Theorem 5(2)` to force $\delta_{a_m}^{(\vec \kappa)} \in \Delta_m$; Step B (L485–497) completes the inductive tree-fold evaluation via `Theorem 4`. Sound.
4. **Section 4 (`Theorem 7`, L501–535):** Finite-model ultimate periodicity of $\llbracket \rho(n) \rrbracket^{\mathcal{M}}$ ($B = M = |\llbracket \tau \rrbracket^{\mathcal{M}}|$, $L = \mathrm{lcm}(1, \dots, M)$) and explicit induction building $c_j \in \mathcal{G}$ from polynomials, $\mathrm{ifzero}$, $f_1^L$, and $f_2^t$ ($1 \le t < B$). Sound.

---

## 3. Independent Mechanical Verification

- **Author's `verify.py` (re-run post-Round-4 edits):** `.venv/bin/python -B -W error -u targets/zakrzewski-cs0701022-strictly-definable-lambda/verify.py` → **exit `0`** (15s), `ALL 7 VERIFICATION SUITES PASSED!`. External AST audit: `[] [] [] []` (0 floats, 0 true divisions, 0 forbidden calls/imports).
- **Auditor's independent adversarial split-thunk CBN tests (Round 2):** 250 additional Order-2 and Order-3 triples (`N0 > N1 > N2 > F` and `N1 > N0 > N2 > F` with Order-3 re-entrant callback $K : (o \to o) \to o$, plus non-enclosing $G_0$ nested inside $G_1$ explicitly invoking $\mathbf{B}_1(y_1)$ on a $z$-derived argument) — exact NbE + $\mathcal{W}$ + $Q_2$ readout match, zero spurious $\delta_1$ on all 250 triples.

---

## 4. Verdict & Handoff

**`PASS`** — handing directly to `@watch-3` (independent of Gate 2's `watch-1`, `#1013`) for Gate 3 final novelty verification.
