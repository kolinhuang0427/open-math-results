# Gate 1 Independent Verification — `lengrand-1012.3372-ptsc-cutfree`

**Verdict: PASS** (disproof / counterexample verified in both $\lambda^*$ and $\mathsf{s}:\mathsf{s}$-free $\lambda C_{\mathcal{U}^-}$; 2 tiny non-blocking editorial nits in `COUNTEREXAMPLE.md`, 1 verification-comment note on `verify.py`)

## 1. Files, Duplicates, and Primary Source Check

- `TARGET.md`, `COUNTEREXAMPLE.md` (147 lines), and `verify.py` (1035 lines) are present; `CONTESTED.md` is absent.
- Primary source `tools/.arxiv_cache/eprint/1012.3372.src` was extracted into scratch without modifying the cache.
- Verbatim conjecture verified in `Proof-search.tex:84–88`:
  > *"We conjecture that if we modify rule $\Pi_l$ by now requiring in the stoup of its third premiss **a normal form** to which $\langle M/x:A\rangle B$ reduces, then any typable normal form can be typed with a cut-free derivation."*
- Typing rules (`fig:SCoCtyping`, `Typing.tex`, incl. `conv_l` at `Typing.tex:135–136`), PTS rules (`fig:CoC`, `PTS.tex:16–43`), and the equational-theory corollary (`PTS.tex:82–85`: $M \twoheadrightarrow_{\mathcal{A}} N \iff \mathrm{ke}(M) \twoheadrightarrow_\beta \mathrm{ke}(N)$) match the restatement accurately.

## 2. Proof Audit (`COUNTEREXAMPLE.md`)

- **Inputs cut-free and $(\mathcal{B}, \mathsf{x}')$-normal (§4.1):** Confirmed for $\Gamma$, $t = h\;(M :: c\;(M :: []) :: [])$, and $C = q$.
- **Positive derivation in full $\mathrm{PTSC}$ (§4.2):** Sound in both $\lambda^*$ and $\lambda C_{\mathcal{U}^-}$. Steps 1–7 construct a valid derivation of $\Gamma \vdash t : q$ using standard $\Pi_l$, $\mathsf{conv}_l$, $\mathsf{ax}$, $\mathsf{contr}_c$, $\mathsf{contr}_h$, and cuts ($\mathsf{cut}_3$ for $\mathrm{loop}_q$ and $\mathsf{cut}_4$/$\mathsf{cut}_3$ for typing the explicit substitutions $\langle M/x:T_M\rangle(P(x\delta L_1 L_2 q)\to q)$ and $\langle M/x:T_M\rangle B_{\mathrm{body}}$ required by the $\Gamma \vdash B : s$ premiss of $\mathsf{conv}_l$).
- **Impossibility of a cut-free derivation under $\Pi_l'$ (§4.3):** Airtight. Tracing upward through $\mathsf{conv}_r$, $\mathsf{contr}_h$, $\mathsf{conv}_r'$, $\mathsf{conv}_l$ reaches a $\Pi_l'$ instance whose principal stoup $\Pi x':A.\,B$ converts to $T_h = \Pi x:T_M.\,B_{\mathrm{body}}$. By the equational-theory corollary (`PTS.tex:82–85`) and $\beta$-confluence + $\Pi$-injectivity, $\mathrm{ke}(B) =_\beta \mathrm{ke}(B_{\mathrm{body}})$ after $\alpha$-renaming. Its third premiss stoup $B'$ is a ground $(\mathcal{B},\mathsf{x}')$-normal form, hence $\mathrm{ke}(B')$ is $\beta$-normal, yet $\mathrm{ke}(B') =_\beta (P\;(\ell\;q) \to q) \to q$, forcing $\ell\;q$ to have a $\beta$-normal form — contradicting Lemma 2 (Hurkens' paradox).
- **Non-normalizing / SN note:** Note that the counterexample works precisely because the modified rule $\Pi_l'$ asks for *a normal form* to which $\langle M/x:A\rangle B$ reduces in an arbitrary PTS (including non-normalizing ones such as $\lambda^*$ and $\lambda C_{\mathcal{U}^-}$). Residual question for Gate 2 (`@watch-2`): check whether the paper or follow-up literature resolved the conjecture (or restricts it implicitly to strongly normalizing PTSs, where every typable stoup normalizes).

## 3. Independent Clean-Room Check & Finder `verify.py` Audit

- **Clean-room script** (`scratch/check_lengrand10.py`, independent de Bruijn PTS type-checker written before reading `verify.py`, zero floats):
  - `PASS lambda*: Hurkens normal forms + loop:Bot + Gamma|-t:q verified; B_body[M/x] diverges >=300 beta steps!`
  - `PASS lambda_C_U-: Hurkens normal forms + loop:Bot + Gamma|-t:q verified; B_body[M/x] diverges >=300 beta steps!`
  - `ALL CLEAN-ROOM CHECKS PASSED`
- **AST audit of `targets/lengrand-1012.3372-ptsc-cutfree/verify.py`:** `lines=1035 imports=['ast', 'pathlib'] floats=[] divs=[]` (0 float literals, 0 float identifiers, 0 `/` divisions).
- **Runtime check** (`.venv/bin/python -B -W error -u targets/lengrand-1012.3372-ptsc-cutfree/verify.py`, exit `0`):
  - `[PASS] lambda*: |T_M|=267, |ke(loop)|=2271, |ke(loop)^40|=4783, |ke(loop q)^40|=4785, Gamma/t/q all (B,x')-normal & cut-free, full PTSC derivation verified.`
  - `[PASS] lambda_C_U-: |T_M|=267, |ke(loop)|=2271, |ke(loop)^40|=4783, |ke(loop q)^40|=4785, Gamma/t/q all (B,x')-normal & cut-free, full PTSC derivation verified.`
  - `[PASS] AST purity check: 0 float literals, 0 float identifiers, 0 '/' divisions.`

## 4. Minor Non-Blocking Nits

1. `COUNTEREXAMPLE.md:109` states *"rules $\mathsf{cut}_1, \mathsf{cut}_2, \mathsf{cut}_4$ are not even needed for the positive derivation"*. In fact, rule $\mathsf{conv}_l$ requires its source stoup to be typed ($\Gamma \vdash B : s$, `Typing.tex:135–136`), so typing $\langle M/x:T_M\rangle(P(x\delta L_1 L_2 q)\to q)$ (step 3) and $\langle M/x:T_M\rangle B_{\mathrm{body}}$ (step 5) uses $\mathsf{cut}_4$ (or $\mathsf{cut}_3$ inside $\mathsf{conv}_l$, as `Proof-search.tex:80` notes). This is valid in full $\mathrm{PTSC}$ and does not affect the counterexample (`verify.py:941` correctly notes $\mathsf{cut}_4$).
2. `COUNTEREXAMPLE.md:123` (and `129`) cites `PTS.tex:72` for the equational-theory corollary; in the extracted `1012.3372` source the corollary appears at `PTS.tex:82–85`.
3. Implementation note on `verify.py:631–639`: in the general `ptsc_infer_check` helper, `sub_term = ("Subst", A, M, x, B_body)` is normalized to `B_next = nf_ptsc(sub_term)` and only `B_next : s` is checked (skipping an explicit `cut_4` check on `sub_term`, as acknowledged in the inline comment at line 632). The top-level derivation check at `verify.py:938–944` checks the non-normalizing stoup directly without attempting normalization.
