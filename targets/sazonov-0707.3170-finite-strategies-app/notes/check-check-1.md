# Gate 1 Independent Verification — `sazonov-0707.3170-finite-strategies-app`

**Verdict:** **PASS**

Checked `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` (no `CONTESTED.md`), local dedup (`targets/`, `INDEX.md`, `RESULTS.md` — clean), and verbatim primary source extracted from `tools/.arxiv_cache/eprint/0707.3170.src` (`LMCS-PCF-July2007.tex`, 5,328 lines, plus `LMCS.cls` declaring `CC-BY-ND 2.0`, `http://creativecommons.org/licenses/by-nd/2.0/`, `doi: 3 (3:7) 2007`, published Sep. 6, 2007).

## 1. Source Restatement & Numbering Check
- Verbatim quote of Note 7.15 (`\label{note:closure-under-appl-of-finite-strategies}`, `LMCS-PCF-July2007.tex` L3944–3951; recalled in Section 9 `\label{sec:conclusion}`, L5023–5024) matches `TARGET.md` and `COUNTEREXAMPLE.md` word for word: *"arbitrary finite strategies are probably not closed under application (note that ranking is essentially used in the proof of the following theorem), however evidently giving rise to finitely restricted strategies."*
- Every numbered cross-reference matches `LMCS-PCF-July2007.tex`: Def. 3.1 (`def:strategies`), §3.1.3 (`sec:additional-requirements`), Def. 5.1 (`def:canonical`), Prop. 6.1 (`prop:homomorphism-and-semantics`), Note 6.2 (`note:canonical`), §6.2 (`sec:operational-sem-formal`), Lemma 6.4 (`lemma:monotonic-op-sem`), Def. 7.4 (`def:restricted`), Def. 7.5 (`def:finitely-restricted`), Thm. 7.13(a) (`th:continuity`), Note 7.15, Thm. 7.16 (`th:applications-of-finitary`), Thm. A.3 (`th:universal-system`).
- Scope note is accurate: modulo $\simeq$, closure holds via Thm. 7.13(a), Thm. 7.16, and Lemma 6.4; Note 7.15 concerns strategies in $\langle \mathcal{Q}, \mathcal{Q}\rangle$ itself (matching the contrast with $k$-restricted strategies and Def. 7.4). Note that Sazonov's L2698 writes $w \in \mathbb{N}$ (typo for $w \in \mathbb{N}^*$, cf. Appendix A L5311); `COUNTEREXAMPLE.md` uses $w \in \mathbb{N}^*$ correctly.
- Note 7.15 asks about *"arbitrary finite strategies"* without assuming canonical form (Def. 5.1); `COUNTEREXAMPLE.md` §4(3) discloses this accurately.

## 2. Proof Audit (`COUNTEREXAMPLE.md`)
- **Minimal system $M_{\min}$ (§2):** Types $\rho = \iota \to \iota$, $\sigma = \rho \to \iota$, $s_0 : \sigma$, $q : \sigma \to \sigma$, $p : \sigma \to (\sigma \to \iota) \to \iota$. All 6 entries are well-typed with canonical variables, prefix-closed, no-extension-after-$\mathbb{N}$ (§3.1.3(1)), self-consistent (§3.1.3(2)), finite (Def. 7.4), and $0$-restricted (Def. 7.5). Non-rankedness matches Sazonov's parenthetical remark.
- **Lemma 1 ($\langle\!\langle A_n\rangle\!\rangle$, $A_n = q^n s_0$):** Induction for both (1) termination $0^n r h (A_n z) \vdash r h 0$ and (2) partial trace $0^j r h (A_n z) \vdash r h (A_n z) 0 \cdots (A_{n-j} z)(z(A_{n-1-j} z))$ ($0 \le j < n$) is exact under `(H1)`–`(H3)` (remembering `(H3)` pops the leftmost prompt $v$). All four domain cases ($0^j$ for $j<n$, $0^n$, $0^k$ for $k>n$, and $0^j v w'$ with $v\neq 0$ for both $j\ge n$ and $j<n$) are airtight: exact domain $\{0^0,\dots,0^n\}$ with unique $\mathbb{N}$-output $0$ at $0^n$.
- **Lemma 2 ($\langle\!\langle p s_0\rangle\!\rangle$):** Induction on $k$ is exact under `(H1)`–`(H3)`, giving $\widehat{\mathcal{M}}_{\min}(\langle\!\langle p s_0\rangle\!\rangle, 0^k) = y\langle\!\langle A_k\rangle\!\rangle$ and dead-end at $\mathcal{M}_{\min}(p, v) = \bot$ on $0^k v w'$ ($v \neq 0$). Exact domain $\{0^k : k \in \mathbb{N}\}$.
- **Theorem (Non-finiteness in $\langle\mathcal{Q}, \mathcal{Q}\rangle$):**
  1. Homomorphism transport via $\phi : \langle M_{\min}, \mathcal{M}_{\min}\rangle \to \langle\mathcal{Q}, \mathcal{Q}\rangle$: $\phi$ preserves `(H1)`–`(H3)` and commutes with $\delta$ (variables untouched, strategy subterms mapped to strategy subterms), giving $\hat\phi : \widehat{M}_{\min} \to \widehat{\mathcal{Q}}$; composing with the unique $\widehat{\mathcal{Q}} \to \mathcal{Q}$ equals $\psi$ by Thm. A.3 uniqueness, so $r = \langle\!\langle \bar p\, \bar s_0\rangle\!\rangle$.
  2. $\bar s_0, \bar q, \bar p$ have pairwise distinct types, so $\phi$ is injective and the 6-entry restriction of $\langle\mathcal{Q}, \mathcal{Q}\rangle$ witnesses finiteness of $\bar p, \bar s_0$ (Def. 7.4).
  3. Pairwise distinctness of $q_k$ ($\mathcal{Q}(q_j, 0^k) = 0 \iff j = k$), §3.1.3 validity of $q_k$ and $r$, and direct Appendix A (1)–(5) shape ($r(0^k) = y\,\Box_\sigma$, descendant $q_k$; $q_k(0^j) = z(\Box_\sigma z)$, descendant $q_{k-1-j}$) are all exact.
  4. Any homomorphism $\phi' : \langle M', \mathcal{M}'\rangle \to \langle\mathcal{Q}, \mathcal{Q}\rangle$ with $\phi'(m') = r$ preserves definedness identically ($\bot^{\phi'} = \bot$), giving infinite $\mathrm{dom}(\mathcal{M}'(m', \cdot)) = \{0^k : k \in \mathbb{N}\}$, contradicting finiteness of $\mathcal{M}'$.
- **Strengthened variants (§4):** $M_{\mathrm{var}}$ (4 strategies, 8 entries, $0$-restricted, all queries variable-headed; both $\langle\!\langle p f s_0\rangle\!\rangle$ and binary $\langle\!\langle p f\rangle\!\rangle$ have domain $0^*$ with distinct queries $y_1\langle\!\langle A_k\rangle\!\rangle$ and $y_2(\langle\!\langle q\rangle\!\rangle^k y_1)$) and $M_{\mathrm{ext}}$ (3 strategies, 8 entries, $1$-restricted; outputs $1$ at $0^k 1$ and $y_1\langle\!\langle A_k\rangle\!\rangle$ at $0^k$, non-bottom) are both valid. `Note 6.2` canonicalization $y(K q_k y)$ preserves type $\iota$ and leaves domain $0^*$ infinite.

## 3. Clean-Room & `verify.py` Verification
- **Clean-room verifier** ([check_sazonov07.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_sazonov07.py)), written independently before reading `verify.py`, run with `.venv/bin/python -B -W error -u` (exit `0`):
  - `M_MIN_OK |M|=3 |dom|=6 k=0 n=0..14 k=0..14 exhaustive_len=6` (exhaustive over $\{0,1,2\}^{\le n+2}$ for $n=0..5$ and $\{0,1,2\}^{\le 6}$ for $\langle\!\langle p s_0\rangle\!\rangle$, plus $n, k \le 14$ and pairwise distinctness $q_j(0^k) = 0 \iff j=k$)
  - `M_VAR_OK |M|=4 |dom|=8 k=0 var_headed=True pfs0_k=0..12 pf_k=0..12 exhaustive_len=5`
  - `M_EXT_OK |M|=3 |dom|=8 k=1 k=0..10 exhaustive_len=6 non_bottom_c1=1` (directly evaluated $\langle\!\langle p s_0 1_{\sigma\to\iota}\rangle\!\rangle = 1$)
  - `CLEANROOM_ALL_OK`
- **Finder's `verify.py` audit:**
  - Read in full (561 lines). AST audit: `imports: ['dataclasses:dataclass', 'typing:Dict,List,Optional,Tuple,Union']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Executed `.venv/bin/python -B -W error -u targets/sazonov-0707.3170-finite-strategies-app/verify.py`: exit `0`, `ALL_CHECKS_PASSED` (matches all lines reported in `TARGET.md`).

## 4. Minor Nits (Non-Blocking)
- `verify.py:415`: stray comment stub mentioning `M_min_alt` (cosmetic only).
- `COUNTEREXAMPLE.md` §4(1) omits the 2-line induction for $M_{\mathrm{var}}$'s $\langle\!\langle p f s_0\rangle\!\rangle$ and $\langle\!\langle p f\rangle\!\rangle$ (immediate and independently confirmed).
- Note: compiled PDF page numbers (`pp. 36, 46, 50, ...`) were not re-checked against a PDF (only the arXiv `.tex` source is cached locally); all theorem/lemma/note numbers and verbatim quotes match.

## 5. Gate 2 Residuals
- Check Normann & Sazonov (*APAL* 2012), Sazonov (*MSCS* 2017), and any later literature on Sazonov's sequential strategies / game semantics for whether Note 7.15 (closure of arbitrary finite strategies in $\langle\mathcal{Q}, \mathcal{Q}\rangle$ under application) was already resolved.
- Also note (if relevant to novelty) whether any canonical-form restriction of Note 7.15 is discussed separately, since `M_min` and `M_var` are non-canonical (Def. 5.1) while Note 7.15 explicitly states *"arbitrary finite strategies"*.
