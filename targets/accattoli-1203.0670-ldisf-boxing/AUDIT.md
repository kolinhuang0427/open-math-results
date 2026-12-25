# Adversarial Blind Audit — `accattoli-1203.0670-ldisf-boxing`

- **Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the byte-identical 44-page published *LMCS* VoR / `arXiv:1203.0670v2` PDF)
- **Target:** `targets/accattoli-1203.0670-ldisf-boxing/`
- **Primary Source:** Beniamino Accattoli and Delia Kesner, *"Preservation of Strong Normalisation modulo permutations for the structural lambda-calculus"*, *LMCS* **8**(1:28):1–44 (2012), `doi:10.2168/LMCS-8(1:28)2012`, `arXiv:1203.0670v2`, `CC-BY-ND 2.0`.
- **Claimed Verdict:** `NO` (disproved unconditionally) — even a simply-typed $\beta$-SN $\lambda$-term $t_0$ diverges in $\lambda_{\mathsf{j}}/\mathsf{obox}$ extended with unrestricted (void) boxing (using zero void unboxing).
- **Audit Verdict (Pass 2):** **`PASS`** — All Pass-1 notation and verbatim-quote alignment fixes in `TARGET.md` and `COUNTEREXAMPLE.md` verified word-for-word against the compiled VoR PDF; `verify.py` untouched and re-verified exit `0`.

---

## 1. Primary-Source Verification (Pass-2 Confirmed Verbatim)

Downloaded both the *LMCS* VoR (`https://lmcs.episciences.org/847/pdf`, 44 pp.) and `arXiv:1203.0670v2` (`https://arxiv.org/pdf/1203.0670v2.pdf`, 44 pp.), verified byte-identical, and visually inspected pages 22 and 42:

- **Verbatim Open Problem (VoR §7 Conclusions, p. 42):**
  > *"We do not know whether $\lambda_{\mathsf{j}}/\mathsf{obox}$ extended with unrestricted boxing, in contrast to $\lambda_{\mathsf{j}}/\mathsf{obox}$ extended with unrestricted unboxing presented in Section 6.1, enjoys PSN. The point is delicate, indeed from the literature ([32]) we know that unrestricted boxing together with the following traditional explicit substitution rule (without side condition on $x$): $(tv)[x/u] \to_@ t[x/u]v[x/u]$ break PSN. Now, the rule $\to_@$ cannot be simulated in $\lambda_{\mathsf{j}}/\mathsf{obox}$, so it would be interesting to understand if $\lambda_{\mathsf{j}}/\mathsf{obox}$ plus unrestricted boxing enjoys PSN."*
- **Reiterated (VoR §6.2, p. 39):**
  > *"extending $\lambda_{\mathsf{j}}/\mathsf{obox}$ with unboxing for void jumps is safe (while we do not know whether it is safe to extend $\lambda_{\mathsf{j}}/\mathsf{obox}$ with boxing for void jumps)."*
- **Pass-2 alignment check:** Both `TARGET.md` and `COUNTEREXAMPLE.md` now match the compiled VoR verbatim (`\lambda_{\mathsf{j}}/\mathsf{obox}`, `\lambda_{\mathsf{j}}/\mathsf{o}`, `\equiv_{\mathsf{obox}}`, `\equiv_{\mathsf{o}}`, `\mathsf{dB}` Fig. 1 p. 8, `\sim_{\mathsf{box}_1}` & `\sim_{\mathsf{box}_2}` Fig. 5 p. 22, `Section 6.1` p. 36, `[32]`, and VoR page citations pp. 8, 21–22, 36, 39, 42; bare `status: candidate` preserved).

---

## 2. Line-by-Line Mathematical Audit — 100% SOUND

All underlying mathematics was checked directly against VoR Figure 1 (p. 8), Figure 5 (p. 22), and Section 6.1 (p. 36):

- **Critical side-condition check on $\sim_{\sigma_2}$ (VoR Fig. 5, p. 22):** Verified visually on page 22 that $t[x/s]\,v \sim_{\sigma_2} (t\,v)[x/s]$ requires **only** $x \notin \mathrm{fv}(v)$ — with **no** non-void restriction $x \in \mathrm{fv}(t)$ (confirmed by the global permuting equation immediately below Fig. 5: $S[[t[x/u]]] \sim_{\mathsf{obox}} S[[t]][x/u]$ for spine context $S$ when $|t|_x = |S[[t]]|_x = 0$).
- **Unrestricted (void) boxing $\mathsf{b}$ (reverse of $\mathsf{u}$ in §6.1, p. 36):** Boxed context grammar $B ::= t C \mid t[x/C] \mid B t \mid B[x/t] \mid \lambda y.B$; rule $B\langle t\rangle[x/u] \mapsto_{\mathsf{b}} B\langle t[x/u]\rangle$ where $B$ does not bind $\mathrm{fv}(u)$ and $x \notin \mathrm{fv}(B\langle t\rangle)$. Both single-constructor rules used ($B = t\,\square$ and $B = t[y/\square]$) satisfy $\mathrm{bs}(B) = \emptyset$.
- **Step 1 ($t_0 \in T_\lambda \cap \mathrm{SN}(\beta)$ & STLC typing):** $a:o, y:o\to o \vdash t_0 : o$; exhaustive $\beta$-graph acyclic, max length $3$, unique normal form $y(y\,a)$.
- **Step 2 ($t_0 \to_{\mathsf{dB}}^3 t$):** Three pure $\mathsf{dB}$-steps with empty jump list $L = \varepsilon$, producing $t = u[x/u]$ where $u = (z(z\,a))[z/y]$ ($\mathrm{fv}(u) = \{a, y\}$).
- **Step 3 (8-step self-embedding cycle $s_0 \to s_8$):** Every single step (`b4, c, d, d, s2o, b3, s2i, b4`) satisfies all side conditions, preserves STLC type $o$, uses **zero** void unboxing (`u`), **zero** $\mathsf{CS}, \sigma_1, \mathsf{box}_1, \mathsf{box}_2$, and lands at $s_8 = C\langle u[x_1/u]\rangle$ with $C = y((y[x/\square])a)$ ($\mathrm{bs}(C) = \emptyset$) and $u[x_1/u] =_\alpha t$. Every round executes **6 genuine rewrite steps** modulo 2 uses of $\sim_{\sigma_2}$, yielding a genuine infinite reduction sequence in $(\lambda_{\mathsf{j}} \cup \{\mathsf{b}\})/\mathsf{obox}$ (and already modulo $\equiv_{\mathsf{o}}$).
- **Bonus remark (Guerrini's untyped term $t_{0,G}$):** Verified 7-step loop (`b4, c, d, d, s2o, b3, b4`) with zero void unboxing and $\beta$-SN max length $3$ (unique NF $y\,y$).

---

## 3. Computational Verification

- **Target `verify.py` (re-run in Pass 2, untouched):** `.venv/bin/python -B -W error -u targets/accattoli-1203.0670-ldisf-boxing/verify.py` exited `0`:
  ```
  AST_CLEAN lines=701
  STLC_BETA_SN_OK max_beta_len=3 unique_nf=y(ya)
  STLC_B_PREFIX_SEQ_OK steps=3
  STLC_CYCLE_SEQ_OK steps=8
  EMBEDDING_OK size_s0=15 size_s8=21 bs_ctx=[]
  UNFOLDING_5_ROUNDS_OK total_steps=40 final_size=45
  GUERRINI_UNTYPED_CYCLE_SEQ_OK steps=7
  GUERRINI_BETA_SN_OK max_beta_len=3 unique_nf=yy
  ALL_CHECKS_PASSED
  ```
  Independent AST check: 701 lines, zero `float`, zero `complex`, zero `/`, zero `//`.
- **Independent zero-shared-code verifier (`/tmp/audit4_accattoli_independent.py`):** Exited `0` (independent dataclass AST + path-based rewrite engine implementing VoR Figs. 1 & 5 and §6.1 directly, STLC type inference, exhaustive $\beta$-SN, 10 full unfolded rounds = 80 steps / 60 rewrites mod 20 $\sigma_2$ preserving type $o$, and 7-step Guerrini untyped cycle).

---

## Verdict

**`PASS`** — Pass-1 notation and verbatim-quote mismatches fully resolved; counterexample refuting PSN for $\lambda_{\mathsf{j}}/\mathsf{obox}$ extended with unrestricted (void) boxing is complete, exact, and independently verified.
