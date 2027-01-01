# Blind Pro Adversarial Audit — `david-nour-lmcs2014-range-property-generators`

- **Auditor:** `audit-3` (blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, compiled LMCS VoR PDF, `arXiv:1311.0363v3`, and cited external references)
- **Date:** `2027-01-01`
- **Verdict:** **`PASS`** *(Pass 2 re-check; upgraded from Pass-1 `NEEDS_REVISION` after clean resolution of `M1`, `m1`, `m2`, `m3`)*

## Pass-2 Re-Check Verification (`2027-01-01`)

All Pass-1 findings (`M1`, `m1`, `m2`, `m3`) have been cleanly resolved with zero introduced defects or pipeline leaks:

- **M1 (Option B) — RESOLVED:**
  - `PROOF.md:L105` replaced the false primitive-constant $\Omega$ claim with an exact statement of scope (`All terms throughout are pure $\lambda$-terms with $\Omega := \delta\,\delta$, matching David and Nour's Notation 1.1.`), and `PROOF.md:L132` (§3 *What Is Not Established*) explicitly notes that extending $\Lambda^\circ$ with a primitive constant $\Omega$ is not claimed and would require adjusting the translation clause for $\Omega$.
  - `verify.py` removed `OMEGA_CONST` and `omega_const_enc` completely (`encode_body` `L268–280` and `decode_body_steps` `L290–309` now strictly reject non-`{0,1,2}` AST tags; `suite2_subst_and_solvable` `L603` uses `OMEGA = delta delta`, preserving `subst_checks=12`).
- **m1 — RESOLVED:** `PROOF.md:L82` (`of $W$, $\alpha$, or $\beta$`), `L92` (`of $\alpha$ or $\beta$`), and `L95, L99, L103` (`within $L$ (at or inside $L$) ... or strictly inside $R$`, which is exact because every $R \in \mathrm{Spine}$ reaches a HNF in $\le 3$ $\beta$-steps so $\triangleright_\Omega$ can never fire at the root of $R$).
- **m2 — RESOLVED:** `PROOF.md:L15` (`L1699–1702`) and `L18` (`L245–262`) now match `range_final_version.tex` exactly.
- **m3 — RESOLVED:** `PROOF.md:L42` now states the bottom-up structural induction on $M$ explicitly for both $\beta$-normality and HNF preservation across variables, abstractions $\lambda y.\,\widehat{A}$, and $z\,\widehat{A}$ / $z\,\widehat{A}\,\widehat{B}$.
- **`TARGET.md` — VERIFIED:** `L51` updated to SHA-256 prefix `4ea576ba`, `6088` AST nodes, `RC=0`; YAML `status: candidate`, `owner: scout-1`, VoR PDF SHA-256 `37a7bb14...`, and verbatim quotes remain intact.
- **`verify.py` Pass-2 execution & Suite-3 delta check — VERIFIED:**
  - `shasum -a 256 targets/david-nour-lmcs2014-range-property-generators/verify.py` = `4ea576ba6ecaf55bf5165c3e91c89d09fe3bf599f483d26ca86d626ac9894d20` (`768` lines, `25954` bytes).
  - `PYTHONHASHSEED=1,2,3` via `.venv/bin/python -u -B -W error`: **bit-for-bit identical output, `RC=0`**, `AST_AUDIT=PASS nodes=6088`, `ast`/`signal`-only imports, zero `__pycache__`:
    ```
    AST_AUDIT=PASS nodes=6088
    SUITE1_ENCODE_NF=PASS terms=13
    SUITE2_SUBST_AND_SOLVABLE=PASS subst_checks=12
    SUITE3_BFS_BETAO_EXTRACT=PASS terms=13 reducts=442 omega_fires=17 ctx_checks=99 unsolv_fired=6
    SUITE4_NEG=PASS c_in_r=REJECT omega_L=OK omega_R=REJECT bare_FI=OK
    ALL_CHECKS_PASSED
    ```
  - **Suite-3 delta (`omega_fires: 46 -> 17`, `unsolv_fired: 10 -> 6`, `reducts: 454 -> 442`) verified strictly clean:** Removing the second artificial target `OMEGA_CONST` eliminated both the duplicate branching on every unsolvable $L$-slot and the spurious `OMEGA <-> OMEGA_CONST` cross-firings on already-$\Omega$-collapsed $L$-slots (which previously passed `L != new_L`). Zero pure-$\Lambda^\circ$ $\Omega$-reduction checks were weakened: per-term breakdown confirms real pure-$\Lambda^\circ$ $\Omega$-firings on `Omega` (`3` states, `3` fires), `Omega3` (`3`, `3`; giving `unsolv_fired=6`), `lam_Omega` (`3`, `3`), and `lam_Omega3` (`3`, `3`), plus conservative 6-step-proxy stress firings on `S_K_K` (`3`, `3`) and `nested_II` (`2`, `2`), summing to `17` fires across `442` reachable closed `Spine` reducts (`terms=13`).
- **Leak & formatting lint:** `0` internal pipeline leaks in `PROOF.md` (`133` lines, `20133` bytes; balanced `$`/`$$`, `in_dd_at_eof=False`, single relative link `[TARGET.md](TARGET.md)`) and `0` leaks in `verify.py` (only benign `ast_audit` identifier/docstring).

---

## Pass-1 Audit Record (Historical, All Items Resolved Above)

## Executive Summary

The **core mathematical proof** of Question (1) of David & Nour (LMCS 2014) in `PROOF.md`—that every weak generator is a universal generator under both $\triangleright_\beta$ and full $\triangleright_{\beta\Omega}$ over David & Nour's pure closed $\lambda$-terms $\Lambda^\circ$ (with $\Omega := \delta\,\delta$) for arbitrary (possibly open) $u$—is **sound, non-trivial, and airtight**. Every step of Steps 1–5 (`Lemma 1a`, `Lemma 1b`, `W`, `t^*`, 4-clause `Spine(V_i, V_f)`, `Lemma 3a`, `Lemma 3b`, `Lemma 4`, and open-context closure $C[s] \triangleright_\beta^* C[s']$) checks out cleanly over pure $\Lambda^\circ$, and Question (2) is honestly reported as open.

However, the submission receives **`NEEDS_REVISION`** because of **one genuine false mathematical claim** in a side remark (`PROOF.md:L105`) together with a matching gap in `verify.py` (`L8`, `L281`, `L578–589`), plus **three minor precision defects** (`m1`–`m3`), all of which are surgical, low-risk fixes:

1. **Major (M1 — False mathematical claim & verifier blind spot):** `PROOF.md:L105` claims that if $\Omega$ were treated as a primitive constant rather than $\delta\,\delta$, *"Lemmas 1a and 3b continue to hold verbatim: $z\,\Omega$ remains a HNF, $\Omega \triangleright_\Omega \Omega$ is a no-op, and $L$ is unconstrained."* Under the translation $\widehat{(\cdot)}$ defined at `PROOF.md:L38` (and `verify.py:L268–281`, which leaves `OMEGA_CONST` unwrapped), this is **false** for $t_0 = \Omega_{\mathrm{const}}$, $t_0 = \lambda x.\, \Omega_{\mathrm{const}}$, and $t_0 = (\lambda x.\, \Omega_{\mathrm{const}})\,\mathbf{I}$ (and even for `verify.py:L579`'s $t_{\mathrm{oc}} = \lambda x.\, x\,\Omega_{\mathrm{const}}$, the leaf $\Omega_{\mathrm{const}}$ itself is not a HNF, violating "verbatim" Lemma 1a).
2. **Minor (m1 — Imprecise `"strictly inside"` wording in Lemma 3b):** `PROOF.md:L82, L92, L95, L99, L103` write `"strictly inside"` where L82/L92 omit $W, \alpha, \beta$ themselves and L95/L99/L103 literally exclude firing $\triangleright_\Omega$ at the root of $L$ itself ($L \triangleright_\Omega \Omega$, e.g., $L = F\,\mathbf{I}$ when $t_0 = \Omega$).
3. **Minor (m2 — Exact `range_final_version.tex` line-number slips):** `PROOF.md:L15` cites `L1695–1699` instead of `L1699–1702` for Question (1); `PROOF.md:L18` cites `L245–260` (ending inside comments and omitting item (5) at `L261–262`) instead of `L245–262` (or `L243–269`).
4. **Nit (m3 — Compressed abstraction step in Lemma 1a):** `PROOF.md:L42` can explicitly state that $\lambda y.\, \widehat{A}$ is a HNF by structural induction on $A$ (since $\widehat{A}$ is already a HNF; equivalently, every $\beta$-normal pure $\lambda$-term is a HNF).

---

## 1. Primary Source Verification (Compiled LMCS VoR PDF & `arXiv:1311.0363v3`)

Checked directly against the compiled published VoR PDF (`https://lmcs.episciences.org/849/pdf`) and `arXiv:1311.0363v3` (`range_final_version.tex`, fetched via `tools/arxiv_fetch.py`):

- **Bibliographic & VoR PDF receipts (all EXACT matches with `TARGET.md` and `PROOF.md`):**
  - Authors: René David and Karim Nour (LAMA – Equipe LIMD – Université de Savoie).
  - Title: *About the range property for $\mathcal{H}$*.
  - Venue & dates: *Logical Methods in Computer Science*, Vol. 10(1:3)2014, pp. 1–18; Submitted Feb. 11, 2013 (`2013-02-11`), Published Jan. 21, 2014 (`2014-01-21`); `doi:10.2168/LMCS-10(1:3)2014`.
  - VoR PDF: `18` pages, SHA-256 `37a7bb145241286b2b2130cf866393011ce539fa4e36551fb8f604a5b4cb4250` (exact match).
  - License (PDF p. 18): Creative Commons Attribution-NoDerivs 2.0 (`CC BY-ND 2.0`, exact match).
  - arXiv: `arXiv:1311.0363v3` (submitted 2 Nov 2013, v3 21 Jan 2014, source `range_final_version.tex`).
- **Verbatim definitions & questions (PDF pp. 3 & 17):**
  - **Notation 1.1** (PDF p. 3; `range_final_version.tex:L243–269`): (1) $\Lambda^\circ$ is the set of closed $\lambda$-terms; (2) $I = \lambda x.\, x$, $K = \lambda x\lambda y.\, x$, $\Omega = (\delta\,\delta)$ where $\delta = \lambda x.\, (x\, x)$; (4) $\triangleright$ is $\beta$-reduction, $\triangleright_\Omega$ is $\Omega$-reduction ($t \triangleright_\Omega \Omega$ if $t$ is unsolvable), $\triangleright_{\beta\Omega} = \triangleright \cup \triangleright_\Omega$; (5) $R^*$ is reflexive-transitive closure. Matches `PROOF.md:L19–21` (note the printed PDF glyph is $\triangleright$, matching `\def\tr{\triangleright}`).
  - **Proposition 5.1** (PDF p. 17; `range_final_version.tex:L1663–1668`, labeled `\label{6.1}`): explicitly uses $F[A'] \triangleright_{\beta\Omega}^* t'$. Exact match.
  - **Universal generator** (PDF p. 17, Remark; `range_final_version.tex:L1682–1684`): *"Say that $u$ is a universal generator if, for every closed $\lambda$-term $t$, there is a reduct of $u$ where $t$ occurs as a sub-term."* Exact match (`PROOF.md:L14` appropriately clarifies up to $\alpha$-equivalence).
  - **Question (1)** (PDF p. 17; `range_final_version.tex:L1699–1702`): *"Say that a term $u$ is a weak generator if for every closed $\lambda$-term $t$ one of its reducts occurs as a sub-term of a reduct of $u$. A universal generator is, trivially, a weak generator. Is the converse true ?"* Verbatim character-for-character match in both `TARGET.md:L32` and `PROOF.md:L16`.
  - **Question (2)** (PDF p. 17; `range_final_version.tex:L1703–1706`): Verbatim match in `TARGET.md:L33`; accurately reported as open in `PROOF.md:L6, L131`.
- **External references verified:**
  - Barendregt, *The Lambda Calculus: Its Syntax and Semantics*, Theorem 8.3.14 ($M$ is solvable iff $M$ has a head normal form, valid for open and closed terms): verified exact (`PROOF.md:L20`).
  - Polonsky (2012), *The range property fails for $\mathcal{H}$*, *J. Symbolic Logic* **77**(4):1195–1210, `doi:10.2178/jsl.7704080`: verified exact (`PROOF.md:L132`).
- **Source line-number discrepancy (Minor m2):**
  - `PROOF.md:L15` cites `Question (1) (L1695–1699)`; in `range_final_version.tex`, Question (1) is actually `L1699–1702` (`L1695` is the end of the preceding remark sentence `"assumed that the $t_n$ are normal). This raises two questions :"`).
  - `PROOF.md:L18` cites `Notation 1.1, range_final_version.tex:L245–260`; `L257–260` are commented-out `%` lines and item (5) ($R^*$) is on `L261–262` (full `nota` block is `L243–269`).

---

## 2. Line-by-Line Mathematical Audit

### 2.1 Core Proof Over Pure $\Lambda^\circ$ ($\Omega = \delta\,\delta$) — **SOUND**

- **Non-triviality:** Question (1) is explicitly open in David & Nour (2014) and not resolved by naive attempts: testing $t = t_0$ fails because $t_0$ can $\beta$- or $\Omega$-reduce away; testing a non-reproducing thunk $F\,\mathbf{I}$ fails because $F\,\mathbf{I}$ can reduce past $t_0$; embedding $F\,\mathbf{I}$ directly inside a fixed point $Y(\lambda r.\,\lambda c.\, c\,(F\,\mathbf{I})\, r)$ fails because the redex $F\,\mathbf{I}$ can contract or $\Omega$-collapse before $Y$ unfolds and duplicates the corrupted body. Combining the normal-form all-subterms-HNF thunk $F = \lambda z.\, \widehat{t_0}$ with argument-separated self-reproduction $W = \lambda x\, i\, f\, c.\, c\,(f\, i)\,(x\, x\, i\, f)$ and $t^* = W\, W\, \mathbf{I}\, F$ avoids all three traps simultaneously.
- **Step 1 (`PROOF.md:L35–50`, Lemmas 1a & 1b):**
  - Fresh $z$ not occurring free or bound in $t_0$ exists by $\alpha$-conversion.
  - **Lemma 1a:** Structural induction gives $\mathrm{FV}(\widehat{M}) \subseteq \mathrm{FV}(M) \cup \{z\}$, so $F = \lambda z.\, \widehat{t_0} \in \Lambda^\circ$. None of $x$, $\lambda y.\,\widehat{A}$, $z\,\widehat{A}$, $z\,\widehat{A}\,\widehat{B}$ (or $z$) is a $\beta$-redex, so $\widehat{t_0}$ and $F$ are $\beta$-normal, and in pure $\Lambda$ every subterm of a $\beta$-normal term is a HNF (even when $t_0$ contains $\Omega = \delta\,\delta$, $\Omega_3$, or $\lambda x.\, \Omega$, since every application node is split by $z$). *(Nit m3: `PROOF.md:L42` asserts $\lambda y.\,\widehat{A}$ is a HNF without explicitly mentioning the bottom-up structural induction / $\beta$-NF $\Rightarrow$ HNF step.)*
  - **Lemma 1b:** $F\,\mathbf{I} \triangleright_\beta \widehat{t_0}[z := \mathbf{I}]$, and structural induction on subterms $M$ of $t_0$ (using $z$ absent from $M$ and $\mathbf{I}$ closed) gives $\widehat{M}[z := \mathbf{I}] \triangleright_\beta^{\mathrm{apps}(M)} M$, hence $F\,\mathbf{I} \triangleright_\beta^{\mathrm{apps}(t_0)+1} t_0$ ($\ge 1$ step even when $\mathrm{apps}(t_0) = 0$). **Airtight.**
- **Step 2 (`PROOF.md:L52–56`):** All 13 subterms of $W = \lambda x\, i\, f\, c.\, c\,(f\, i)\,(x\, x\, i\, f)$ are $\beta$-normal and HNFs (heads $c, f, x, i$). $W, t^* \in \Lambda^\circ$. **Airtight.**
- **Step 3 (`PROOF.md:L58–104`, `Spine`, Lemmas 3a & 3b):**
  - **Disjointness & binder hygiene in `Spine(V_i, V_f)`:** In Clauses 2–4, requiring $i', f', c'$ pairwise distinct and outside $V_i \cup V_f$ keeps extended $(V_i', V_f')$ disjoint and ensures all clause substitutions are capture-free; $c' \notin \mathrm{FV}(R)$ is preserved by substitution and by $\triangleright_\beta, \triangleright_\Omega$ (since $\mathrm{FV}(M') \subseteq \mathrm{FV}(M)$ and $\Omega = \delta\,\delta$ is closed).
  - **Lemma 3a (`PROOF.md:L67–72`):** Induction on $s \in \mathrm{Spine}(V_i \cup \{u\}, V_f)$ (for (1)) and $\mathrm{Spine}(V_i, V_f \cup \{u\})$ (for (2)) over all disjoint $(V_i, V_f)$ checks out in all 4 clauses; $\mathbf{I}, F, W$ closed and $u \notin V_f$ (resp. $u \notin V_i$) prevent cross-contamination and capture. **Airtight.**
  - **Lemma 3b (`PROOF.md:L74–104`):** Exhaustive check of all $\beta$-redexes and solvability of all subterms outside $L$ and $R$ across Clauses 1–4:
    - Clause 1: unique $\beta$-redex is $W\, W \triangleright_\beta \lambda i'\, f'\, c'.\, c'\,(f'\, i')\,(W\, W\, i'\, f')$ (entering Clause 2); $W\, W$, $W\, W\,\alpha$, $W\, W\,\alpha\,\beta$ reach HNFs in $1, 2, 3$ $\beta$-steps respectively, and all subterms of $W, \alpha, \beta$ are HNFs.
    - Clause 2: outer $\beta$-redex contracts capture-freely into Clause 3 via Lemma 3a(1) (note $f' \notin V_i \cup V_f$, $i' \neq f'$, $c' \neq i'$, $c' \notin \mathrm{FV}(\alpha)$); the two outer applications reach HNFs in $1$ and $2$ $\beta$-steps (and $M[i':=\alpha][f':=\beta] = M[i':=\alpha, f':=\beta]$ since $f' \notin V_i \supseteq \mathrm{FV}(\alpha)$).
    - Clause 3: outer $\beta$-redex contracts capture-freely into Clause 4 via Lemma 3a(2) and reaches a HNF in $1$ $\beta$-step.
    - Clause 4: all 4 outer nodes $c', c'\, L, c'\, L\, R, \lambda c'.\, c'\, L\, R$ are HNFs with no outer $\beta$-redex.
    - **Minor wording defect (m1):**
      - `PROOF.md:L82` writes *"Every subterm strictly inside $W$, $\alpha$, or $\beta$ is a HNF"* and `L92` writes *"Every subterm strictly inside $\alpha$ or $\beta$ is a HNF"* — omitting $W, \alpha, \beta$ themselves (which are also subterms of $s$ and HNFs; should read *"Every subterm of $W$, $\alpha$, or $\beta$"* / *"of $\alpha$ or $\beta$"*).
      - `PROOF.md:L95, L99, L103` write *"$\triangleright_\Omega$ can fire only strictly inside $L$ ... or strictly inside $R$"* — literally excluding firing $\triangleright_\Omega$ at the root of $L$ itself ($L \triangleright_\Omega \Omega$), which is actually the main $\Omega$-step when $L = F\,\mathbf{I}$ for unsolvable $t_0$. (For $R$, $R$ itself is always solvable so $\triangleright_\Omega$ cannot fire at the root of $R$, and IH covers $R \triangleright_\Omega R'$ regardless.) Should read *"within $L$ (at or inside $L$) or strictly inside $R$"* (or *"within $L$ or within $R$"*).
- **Step 4 (`PROOF.md:L107–115`, Lemma 4):** Structural induction with $\sigma : V_i \mapsto \mathbf{I}, V_f \mapsto F$ (with domain $V_i \cup V_f$) is airtight across all 4 clauses; Clause 1 produces $\lambda c.\, c\, t_0\, (W\, W\, \mathbf{I}\, F)$ by pure $\triangleright_\beta^*$ via Lemma 1b, and Clauses 2–4 preserve closed $t_0$ in the $R$-branch by pure $\triangleright_\beta^*$ and context closure.
- **Step 5 (`PROOF.md:L117–125`):** Arbitrary (possibly open) $u$ weak generator $\implies u \triangleright_R^* v = C[s]$ and $t^* \triangleright_R^* s$ with $s$ closed $\implies s \in \mathrm{Spine}(\emptyset, \emptyset)$ by Lemma 3b $\implies s \triangleright_\beta^* s'$ containing closed $t_0$ by Lemma 4 $\implies u \triangleright_R^* C[s] \triangleright_\beta^* C[s']$ containing $t_0$ (with no variable capture since $s, s', t_0$ are closed, and $\triangleright_\beta \subseteq \triangleright_R$). **Airtight.**

---

### 2.2 Major Finding M1 — False Primitive-Constant $\Omega$ Claim (`PROOF.md:L105` & `verify.py:L8, L281, L578–589`)

`PROOF.md:L105` states:
> *(Notice that even if $\Omega$ were treated as a primitive constant rather than $\delta\,\delta$, Lemmas 1a and 3b continue to hold verbatim: $z\,\Omega$ remains a HNF, $\Omega \triangleright_\Omega \Omega$ is a no-op, and $L$ is unconstrained.)*

Under the translation $\widehat{(\cdot)}$ defined at `PROOF.md:L38` (which has clauses only for $x$, $\lambda y.\, A$, $A\, B$) and implemented in `verify.py:L268–281` (`return term # OMEGA_CONST stays OMEGA_CONST`), this claim is **false** for two independent reasons:

1. **Concrete counterexamples breaking BOTH Lemma 1a and Lemma 3b (and extraction!):**
   - **$t_0 = \Omega_{\mathrm{const}}$:** $\widehat{t_0} = \Omega_{\mathrm{const}}$, so $F = \lambda z.\, \Omega_{\mathrm{const}}$ is **unsolvable** (not a HNF). Hence $F \triangleright_\Omega \Omega_{\mathrm{const}}$ (not a no-op since $F \neq \Omega_{\mathrm{const}}$), and
     $$t^* = W\, W\, \mathbf{I}\, F \triangleright_\Omega W\, W\, \mathbf{I}\, \Omega_{\mathrm{const}} \notin \mathrm{Spine}(\emptyset, \emptyset).$$
   - **$t_0 = \lambda x.\, \Omega_{\mathrm{const}}$:** $F = \lambda z.\, \lambda x.\, \Omega_{\mathrm{const}}$ is **unsolvable**, so $t^* \triangleright_\Omega W\, W\, \mathbf{I}\, \Omega_{\mathrm{const}} \notin \mathrm{Spine}(\emptyset, \emptyset)$, and from $W\, W\, \mathbf{I}\, \Omega_{\mathrm{const}}$ every reduct yields only $\Omega_{\mathrm{const}}\,\mathbf{I}$ in $L$-slots and **never recovers $t_0 = \lambda x.\, \Omega_{\mathrm{const}}$**.
   - **$t_0 = (\lambda x.\, \Omega_{\mathrm{const}})\,\mathbf{I}$:** $F = \lambda z.\, z\, (\lambda x.\, \Omega_{\mathrm{const}})\,\mathbf{I}$ contains the unsolvable non-$\Omega$ subterm $\lambda x.\, \Omega_{\mathrm{const}}$, so $F \triangleright_\Omega \lambda z.\, z\, \Omega_{\mathrm{const}}\,\mathbf{I} =: F' \neq F$. Thus $t^* \triangleright_\Omega W\, W\, \mathbf{I}\, F' \notin \mathrm{Spine}(\emptyset, \emptyset)$, and $F'\,\mathbf{I} \triangleright_\beta^+ \Omega_{\mathrm{const}}\,\mathbf{I} \neq t_0$.
2. **Lemma 1a never holds "verbatim" with a primitive constant $\Omega$:** Even on `verify.py:L579`'s test term $t_{\mathrm{oc}} = \lambda x.\, x\, \Omega_{\mathrm{const}}$ (which happened to hide the bug above because $\Omega_{\mathrm{const}}$ sat directly inside an application), the leaf subterm $\Omega_{\mathrm{const}}$ of $F$ is **not** a HNF — contradicting Lemma 1a's statement that *"every subterm of $\mathbf{I}$ and of $F$ is a head normal form"*. Indeed, `verify.py:L584–585` had to bypass this with `if sub != OMEGA_CONST: assert is_hnf(sub)`, and `verify.py` never tested `OMEGA_CONST`, `lam(OMEGA_CONST)`, or `app(lam(OMEGA_CONST), I_COMB)`.

*(Note: David & Nour (2014) strictly define $\Omega := \delta\,\delta$ on pure $\Lambda^\circ$, so M1 does **not** invalidate the main theorem for the paper's actual system — it is an erroneous bonus claim in `PROOF.md:L105` and `verify.py:L8, L281, L578–589`.)*

**Exact Minimal Fix for M1 (either option resolves M1 completely):**
- **Option A (extend to primitive $\Omega$ cleanly):** In `PROOF.md:L105`, explicitly state that if $\Omega$ is added as a primitive constant (extending $\Lambda^\circ$ to $\Lambda^\circ(\Omega)$), one adds the translation clause $\widehat{\Omega} := z\,\Omega$ (yielding $F\,\mathbf{I} \triangleright_\beta^{\mathrm{apps}(t_0) + \#_\Omega(t_0) + 1} t_0$); then every subterm of $F$ *other than leaf occurrences of $\Omega$ itself* is a HNF (so the only $\triangleright_\Omega$-step inside $F$ is the no-op $\Omega \triangleright_\Omega \Omega$), preserving Lemma 3b, Lemma 4, and the Theorem verbatim. Update `verify.py` (`encode_body` L281 $\to$ `app(var(depth), OMEGA_CONST)`, `decode_body_steps` L294–296, `decode_FI_trace` step-count check, and `suite1_encode_nf` L578–587) to test `OMEGA_CONST`, `lam(OMEGA_CONST)`, `app(lam(OMEGA_CONST), I_COMB)`, and `lam(app(var(0), OMEGA_CONST))` (independently confirmed to pass all four with 2, 2, 3, and 3 decoding steps respectively).
- **Option B (restrict strictly to $\Omega = \delta\,\delta$):** Remove the false primitive-constant claim at `PROOF.md:L105` (or state clearly that primitive $\Omega$ requires the modified clause $\widehat{\Omega} := z\,\Omega$) and remove the misleading `omega_const_enc=OK` check at `verify.py:L8, L578–589`.

---

## 3. Audit of `verify.py`

- **SHA-256 & filesystem hygiene:**
  - `shasum -a 256 targets/david-nour-lmcs2014-range-property-generators/verify.py` = `c4dd416c01934d45dcfa607859748bba043fa428adcd2ed49f75f834734c0749` (prefix `c4dd416c` matches `TARGET.md:L51`).
  - Zero `__pycache__` directories in `targets/david-nour-lmcs2014-range-property-generators/`.
- **Determinism & contract (`PYTHONHASHSEED=1,2,3`):**
  - Ran `.venv/bin/python -u -B -W error targets/david-nour-lmcs2014-range-property-generators/verify.py` under `PYTHONHASHSEED=1`, `2`, `3`: **bit-for-bit identical output, `RC=0`**:
    ```
    AST_AUDIT=PASS nodes=6285
    SUITE1_ENCODE_NF=PASS terms=13 omega_const_enc=OK
    SUITE2_SUBST_AND_SOLVABLE=PASS subst_checks=12
    SUITE3_BFS_BETAO_EXTRACT=PASS terms=13 reducts=454 omega_fires=46 ctx_checks=102 unsolv_fired=10
    SUITE4_NEG=PASS c_in_r=REJECT omega_L=OK omega_R=REJECT bare_FI=OK
    ALL_CHECKS_PASSED
    ```
  - `ast_audit` (`L27–60`): stdlib-minimal (`ast`, `signal` only), zero `float`/`complex`, zero `/`, zero `**`, zero `pow`/`eval`/`exec`/`compile`/`input`/`__import__`, zero `sys.argv`, `signal.alarm(30)`.
- **Code correctness audit:**
  - De Bruijn primitives (`fv`, `shift`, `subst`, `beta_contract`, `is_hnf`, `is_beta_normal`, `one_step_beta`, `head_beta_step`, `reaches_hnf_in`): all verified exact.
  - Combinators (`I_COMB`, `K_COMB`, `S_COMB`, `DELTA`, `OMEGA`, `W3`, `OMEGA3`, `Y_COMB`, `W_COMB`): verified exact.
  - `match_spine` (`L358–413`), `check_outside_LR_solvable` (`L420–475`), `extract_pure_beta_trace` (`L478–555`), `wrap_open_ctx` (`L672–674`): de Bruijn index shifts (`+3/+2/+1` and `-1` unshift guarded by `0 not in fv(R)`) and step-by-step `one_step_beta` assertions are all verified exact for pure $\Lambda^\circ$.
  - **Defect (coupled to M1):** `encode_body` (`L281`) leaves `OMEGA_CONST` unwrapped and `suite1_encode_nf` (`L578–589`) tests only `lam(app(var(0), OMEGA_CONST))` while filtering out `sub == OMEGA_CONST`, falsely reporting `omega_const_enc=OK` when `OMEGA_CONST`, `lam(OMEGA_CONST)`, and `app(lam(OMEGA_CONST), I_COMB)` fail the HNF invariant.
  - *(Minor coverage note, non-blocking: `replace_L_subterms` at `L639–669` fires $\triangleright_\Omega$ at the root of $L$-slots using a 6-step head-reduction proxy rather than inside proper subterms of $L$; acceptable for bounded BFS since $L$ is unconstrained in `Spine`.)*

---

## 4. Scope, Hygiene, and Formatting Lint (`PROOF.md`)

- **Honest scope:** Question (2) explicitly declared open (`PROOF.md:L6, L131`); Section 3 (`L129–132`) honestly notes no formalization/peer review and lists unconsulted secondary texts.
- **Internal-leak scan:** `0` hits for `notes/`, `scratch/`, `RESULTS.md`, `watch/`, worker names, `#seq`, `Gate`, `pre-audit`, `internally audited`, `pending`, `candidate`, `residual`, `file://`, `/Users/`.
- **Math delimiters & links:** All `$` and `$$` delimiters balanced (`in_dd_at_eof=False`, zero unbalanced lines); single relative link `[TARGET.md](TARGET.md)` resolves cleanly.

---

## 5. Required Actions Before Re-Audit / Promotion

1. **[Required — M1]** Fix the false primitive-constant $\Omega$ claim at `PROOF.md:L105` (via Option A: add $\widehat{\Omega} := z\,\Omega$ and state accurately that every *non-$\Omega$* subterm of $F$ is a HNF, updating `verify.py:L281, L294–296, L313–327, L578–589` to cover `OMEGA_CONST`, `lam(OMEGA_CONST)`, and `app(lam(OMEGA_CONST), I_COMB)`; OR Option B: drop the primitive-constant $\Omega$ claim from `PROOF.md:L105` and `verify.py:L8, L578–589`). Update `TARGET.md:L51` SHA-256 prefix and AST node count if `verify.py` changes.
2. **[Recommended — m1]** Replace `"strictly inside"` with `"of"` at `PROOF.md:L82, L92` and with `"within $L$ (at or inside $L$) or strictly inside $R$"` (or `"within $L$ or within $R$"`) at `PROOF.md:L95, L99, L103`.
3. **[Recommended — m2]** Fix `range_final_version.tex` line citations at `PROOF.md:L15` (`L1695–1699` $\to$ `L1699–1702`) and `PROOF.md:L18` (`L245–260` $\to$ `L245–262` or `L243–269`).
4. **[Optional — m3]** Clarify in `PROOF.md:L42` that $\lambda y.\,\widehat{A}$ is a HNF by structural induction on $A$ (or because every pure $\beta$-normal term is a HNF).
