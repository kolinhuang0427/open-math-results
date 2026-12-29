# Gate 1 Independent Verification — `madelaine-1210.6893-single-binary`

**Verdict: PASS** (`|V| + 8` smooth digraph $\mathcal{D}_G$ with a single binary relation $\sigma=\{R\}$ proves `NP`-hardness of the $\{\exists,\forall,\wedge,\vee\}\text{-}\mathsf{FO}$ meta-problem and completeness of all `Proposition~\ref{prop:hard}` variants; zero mathematical defects)

## 1. Files, Duplicates, and Primary Source Check

- `TARGET.md` (52 lines), `PROOF.md` (133 lines), and `verify.py` (323 lines) are present; `CONTESTED.md` is absent; no local duplicates matching `1210.6893` in `targets/`, `INDEX.md`, or `RESULTS.md` (the other `madelaine-*` targets are for `1303.0041` / `1310.1016`).
- Primary source `tools/.arxiv_cache/eprint/1210.6893/` was copied into scratch without modifying the cache.
- Verbatim open question confirmed in `MMtetra.tex:3593–3603` (`\subsection{The Complexity of the Meta-Problem}`):
  > *"The \mylogic($\sigma$) meta-problem takes as input a finite $\sigma$-structure $\mathcal{D}$ and answers L, NP-complete, co-NP-complete or Pspace-complete, according to the complexity of $\{\exists, \forall, \wedge, \vee\}\text{-}\mathsf{FO}(\mathcal{D})$. The principle result of this section is that this problem is NP-hard even for some fixed and finite signature $\sigma_0$, which consists of two binary and three unary predicates (the unaries are for convenience, but it is not clear whether a single binary suffices)."*
- `Theorem~\ref{tetrachotomy}` (`MMtetra.tex:2646–2657`), `Proposition~\ref{prop:easy-L}` (`MMtetra.tex:3608–3617`), `Proposition~\ref{prop:hard}` (`MMtetra.tex:3619–3637`), and `A`-shop / `E`-shop definitions (`MMtetra.tex:2641–2644`) match `PROOF.md` verbatim. Self-loops are permitted (arbitrary binary relation on a finite domain $D$).

## 2. Proof Audit (`PROOF.md`)

- **Lemmas 1–2 (Smooth `E`-shop characterization & complement duality):** 100% sound.
  - On a smooth digraph, $c\in\mathrm{InUniv}\cap\mathrm{OutUniv}$ gives $f(x)=\{c,x\}$; conversely any `E`-shop $g$ with $g^{-1}(c)=D$ forces $(c,b)\in R$ and $(a,c)\in R$ for all $a,b\in D$ via surjectivity and smoothness.
  - $f$ is a shop preserving $R$ iff $f^{-1}$ is a shop preserving $D^2\setminus R$, swapping `A`-shop and `E`-shop.
- **Section 2 (Preprocessing & $\mathcal{D}_G$):** 100% sound. Preprocessing guarantees $G$ is loopless, $|E_G|\ge 1$, and has no isolated vertices; $|D|=|V|+8$ with 8 edge families, constructed in $O(|V|^2)$ time.
- **Claim 1 (Smoothness, $\mathrm{InUniv}=\{t\}$, $\mathrm{OutUniv}=\{s\}$, no `E`-shop):** 100% sound. Checked every edge family: $\mathrm{Out}(t)=\{t,0,1,2\}$, $\mathrm{In}(s)=\{s,0,1,2\}$, and $(i,i)\notin R$ for $i\in\{0,1,2\}$. Since $s\neq t$, Lemma 1 rules out all `E`-shops.
- **Claim 2 ($\mathcal{D}_G$ has an `A`-shop iff $G$ is $3$-colorable):** 100% sound.
  - ($\Leftarrow$) Proper $3$-coloring $c$ yields the explicit `A`-shop $f(u)=D, f(a)=f(t)=\{t\}, f(w)=f(s)=\{s\}, f(i)=\{i\}, f(v)=\{c(v)\}$; all 8 edge families check out.
  - ($\Rightarrow$) Every candidate center $u'\neq u$ is ruled out: $u'\in\{t,s\}$ via self-loop contradicting $(t,s)\notin R$; $u'\in\{0,1,2\}$ and $u'\in V$ via symmetric edges forcing $f(y)=\{t\}=\{s\}$; $u'=a$ (resp. $u'=w$) forces $\emptyset\neq f(w)\subseteq\{0,1,2\}$ (resp. $f(a)\subseteq\{0,1,2\}$), contradicting $(w,w),(a,a)\in R$ and looplessness of $\{0,1,2\}$. For $u'=u$, $\emptyset\neq f(v)\subseteq\{0,1,2\}$ for all $v\in V$, and picking $c(v)\in f(v)$ yields a proper $3$-coloring.
- **Theorem 1–2 (Complexity of meta-problem & all variants):** 100% sound via Claims 1–2, Lemma 2, `Theorem~\ref{tetrachotomy}`, `Proposition~\ref{prop:easy-L}`, and `Proposition~\ref{prop:hard}` (`D_G` gives `NP`-c vs `PSPACE`-c; $\overline{\mathcal{D}_G}$ gives `coNP`-c vs `PSPACE`-c).
- **Gate 2 residual (`@watch-1`):** Check whether paywalled *SIAM J. Comput.* 47(3):769–797 (2018) VoR modified §Meta-Problem relative to `arXiv:1210.6893`, plus `OA`/`S2`/`DC` once recovered.

## 3. Independent Clean-Room Check & Finder `verify.py` Audit

- **Clean-room script** (`scratch/check_madelaine12.py`, zero-float, written before reading `verify.py`):
  - Passed `K2`, `P3`, `K3`, `C5`, `K4`, `W5`, `K2+K4`: exact `|D|=|V|+8`, smoothness, `InUniv={t}`, `OutUniv={s}`, no `E`-shop on $\mathcal{D}_G$, no `A`-shop on $\overline{\mathcal{D}_G}$, and `A`-shop($\mathcal{D}_G$) $\iff$ `E`-shop($\overline{\mathcal{D}_G}$) $\iff$ $3$-colorable (unique center $u$).
  - Passed Lemma 1 & 2 on 20 random 4-vertex digraphs.
  - `ALL CLEAN-ROOM CHECKS PASSED`
- **AST audit of `targets/madelaine-1210.6893-single-binary/verify.py`:** `lines=323 imports=[] floats=[] fnames=[] divs=[]`.
- **Runtime check** (`.venv/bin/python -B -W error -u targets/madelaine-1210.6893-single-binary/verify.py`, exit `0`):
  - `OK: all 9 digraph reductions passed exhaustive A-shop/E-shop verification.` (`K2`, `K3`, `diamond`, `K4`, `C5`, `W5`, `K2+K3`, `K2+K4`, `K33_minus_e`).

## 4. Minor Non-Blocking Nits

None. (`PROOF.md:117` cites `MMtetra.tex:3627` for `Proposition~\ref{prop:hard}`, where `\begin{proposition}` starts at line `3619` and its proof starts at line `3626` — totally harmless.)
