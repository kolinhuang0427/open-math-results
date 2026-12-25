# Gate 1 Independent Verification — `huth-cs0412063-univ-sfpm`

**Verdict: PASS** (both claims in Huth's suspicion refuted under ABH03: $\mathcal{M}[D_1]$ is a 14-element finite CPO hence in $\mathbf{SFPM}$, and $\mathbb{D}\in\mathbf{SFPM}$ for every finite $\mathit{Act}$ via M-pair preservation; 1 tiny clarity nit in bonus Theorem 2 sketch; `alessi97` flagged as Gate 2/audit residual)

## 1. Files, Duplicates, and Primary Source Check

- `TARGET.md` (45 lines), `PROOF.md` (120 lines), and `verify.py` (492 lines) are present; `CONTESTED.md` is absent; no local duplicates matching `0412063` in `targets/`, `INDEX.md`, or `RESULTS.md` (the existing `huth-1307.4466-rabin-index-np` is unrelated).
- Primary source `tools/.arxiv_cache/eprint/cs_0412063.src` was extracted into scratch without modifying the cache.
- Verbatim open suspicion confirmed in `lmcs-huth_lics04_journalversion.tex:2489–2498`:
  > *"Alessi et al. \cite{alessi03} introduce a category of ${\it SFP^M}$-domains with a compositional maximal-points space functor to Stone spaces. They show that all bifinite domains $D$ for which $\max(D)$ is a Stone space are Scott-continuous retracts of ${\it SFP^M}$-domains. In particular, $\mathbb{D}$ is such a retract by Theorem~\ref{theorem:one}. **We suspect that $\mathbb{D}$ is not an ${\it SFP^M}$-domain since $\mathcal{M}[D_1]$ is not an ${\it SFP^M}$-domain for the ${\it SFP^M}$-domain $D_1 = \{\bot < \mathsf{false}, \mathsf{true}\}$ \cite{alessi97}, although $\mathcal{M}[D_1]$ is the second iteration of the domain equation~(\ref{equ:recursion}) for $\mathbb{D}$ when $\mathit{Act} = \{\alpha\}$.**"*
- `def:mtsd` (`720–751`, mixed powerdomain $\mathcal{M}[D]$ with mix condition $L=\downarrow(L\cap U)$ and order $L\subseteq L' \land U'\subseteq U$, domain equation $D = \prod_{\alpha\in\mathit{Act}}\mathcal{M}[D]$) and citation `\cite{alessi03}` (`1899, 2489`) match `TARGET.md` and `PROOF.md` verbatim.

## 2. Proof Audit (`PROOF.md`)

- **Theorem 1(1) ($\mathcal{M}[D_1]\in\mathbf{SFPM}$):** 100% sound under ABH03 (`doi:10.1016/S0304-3975(02)00037-3`). $|\mathcal{M}[D_0]| = 3$ ($\cong D_1 = \{\bot < \mathsf{false}, \mathsf{true}\}$), $|\mathcal{M}[D_1]| = 5+4+2+2+1 = 14$ with 4 maximal elements: $(\emptyset,\emptyset)$, $(\{\bot,\mathsf{false}\},\{\mathsf{false}\})$, $(\{\bot,\mathsf{true}\},\{\mathsf{true}\})$, $(D_1,\{\mathsf{false},\mathsf{true}\})$. Every finite CPO is trivially an $\mathbf{SFPM}$ object (constant sequence $(D,\mathrm{id}_D)$ and M-condition with $v = D$).
- **Lemma A ($\mathrm{Max}(\mathcal{M}[E]) = \{(\downarrow S, S) : S\subseteq\mathrm{Max}(E)\}$ for finite CPO $E$):** 100% sound (including $S = \emptyset$).
- **Lemma B ($\mathcal{M}$ preserves finiteness and M-pairs on finite CPOs):** 100% sound. Bottom is $(\emptyset, D)$; well-definedness of $\mathcal{M}[f](L,U)=(\downarrow f(L), \uparrow f(U))$ holds by mix condition + monotonicity; both ep-pair identities (`p o e = id`, `e o p <= id`) check out cleanly; for $(\downarrow S, S)\in\mathrm{Max}(\mathcal{M}[E])$, $p(S)\subseteq\mathrm{Max}(D)$ implies $\uparrow p(S)=p(S)$, so $\mathcal{M}[p](\downarrow S, S)=(\downarrow p(S), p(S))\in\mathrm{Max}(\mathcal{M}[D])$.
- **Lemma C (Finite products preserve finiteness and M-pairs):** 100% sound (coordinatewise order gives $\mathrm{Max}(\prod_\alpha E_\alpha) = \prod_\alpha \mathrm{Max}(E_\alpha)$; $\mathit{Act}=\emptyset$ yields the 1-point CPO).
- **Theorem 1(2) ($\mathbb{D}\in\mathbf{SFPM}$ for every finite $\mathit{Act}$):** 100% sound. Canonical $\omega$-chain $D_0=\{\bot\}$, $D_{n+1}=F(D_n)$ has finite CPOs linked by M-pairs at every stage ($p_0(\mathrm{Max}(D_1))\subseteq\{\bot\}=\mathrm{Max}(D_0)$ for base case; Lemmas B–C for inductive step), so $\mathbb{D}=\varinjlim_n\langle D_n,\langle e_n,p_n\rangle\rangle \in \mathbf{SFPM}$ directly by ABH03 Definition 9.
- **Remark 1 (Non-empty variant $\mathcal{M}^+$):** 100% sound ($\emptyset\neq S\subseteq\mathrm{Max}(E) \implies \emptyset\neq p(S)\subseteq\mathrm{Max}(D)$).
- **Bonus Theorem 2 (General closure of $\mathbf{SFPM}$ under $\mathcal{M}$):** Sound (not required for Theorem 1).
- **Gate 2 / Pro audit residual (`@watch-2`):** `alessi97` (TAPSOFT'97, *LNCS* 1214:478–489) is paywalled and unread directly — check whether it contained a different early definition of $\mathbf{SFPM}$ or a typo regarding $\mathcal{M}[D_1]$; also check all `0412063` / `LMCS-1(1:1)2005` citers (`CR cited=7`). Note that ABH03 (`alessi03`) is the exact definition cited by Huth (`lines 1899, 2489`).

## 3. Independent Clean-Room Check & Finder `verify.py` Audit

- **Clean-room script** (`scratch/check_huth04.py`, zero-float, written before reading `verify.py`):
  - `PASS Theorem 1 (1)-(2) |Act|=1: D0(1)->D1(3)->D2(14, |Max|=4), Lemma A & M-pairs exact`
  - `PASS Lemma C |Act|=2: D1'(9) -> D2'(196) exact M-pair`
  - `PASS Remark 1 (M^+): D0(1)->D1+(2)->D2+(5) exact`
  - `PASS Lemma A & B on D1 -> 4-element fork (non-flat M-pair)`
  - `PASS negative control (ep-pair failing M-pair condition detected)`
  - `ALL CLEAN-ROOM CHECKS PASSED`
- **AST audit of `targets/huth-cs0412063-univ-sfpm/verify.py`:** `lines=492 imports=[] floats=[] fnames=[] divs=[]`.
- **Runtime check** (`.venv/bin/python -B -W error -u targets/huth-cs0412063-univ-sfpm/verify.py`, exit `0`):
  - `[PASS] |D0|=1 |D1|=3 |D2|=14 |Max(D2)|=4 branches=[1,3]`
  - `[PASS] M^+ variant: |D1^+|=2 |D2^+|=5 M-pair OK`
  - `[PASS] |Act|=2 product M-pair: 9 -> 196 OK`
  - `[PASS] rooted posets {1: 1, 2: 1, 3: 3, 4: 19}; M-pairs verified=97; compositions=96`
  - `[PASS] Negative control (ABH03 +_*): Z1(4)->Z2(10) is ep-pair but NOT M-pair (4 -> 1 < 3)`
  - `ALL_CHECKS_PASSED`

## 4. Minor Non-Blocking Nits

1. `PROOF.md:97` (bonus Theorem 2 sketch): when showing $\overline{f(L)}^\sigma \cap \uparrow f(U)$ is Lawson-compact for arbitrary Scott-continuous $f$, explicitly note that $f(U)$ is Scott-compact, so $\uparrow f(U)$ is Scott-compact saturated and hence Lawson-closed in the compact Hausdorff pospace $D$.
2. `verify.py:345` has a harmless unused local `e0d` (`_ = e0d`).
