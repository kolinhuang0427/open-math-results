---
slug: schwerdtfeger-1510.06700-nc-cpss-conp
title: "Refutation of Schwerdtfeger's P-time claim for nc-CPSS (cor:sa, L2851–2854, example L2872, thm:trich-1 clause 1, tab:cl Row 7)"
source: "arXiv:1510.06700v1 (Schwerdtfeger, 2015, PhD thesis, diss.tex, Ch. 3, tab:cl L2504, thm:trich-1 L2545–2546, L2851–2854, cor:sa L2869–2870, example L2871–2876)"
problem_statement: "Schwerdtfeger (arXiv:1510.06700v1, diss.tex) claims in Lemma (L2851–2854), Corollary cor:sa (L2869–2870), Theorem thm:trich-1 clause 1 (L2545–2546), and Table tab:cl (L2504) that for every finite nc-CPSS (in particular, 0-valid or 1-valid nc-CPS) set S of Boolean relations, Conn(S) is in P — explicitly highlighting Example L2871–2876: R = (x v y v z) & (~x v ~y v z) & (~x v y v ~z) = {001, 010, 011, 100, 111}. We prove Conn({R}) (and its 0-valid dual Conn({R̄})) is coNP-complete, refuting all five claims assuming P != coNP."
status: reported
reported_utc: 2026-12-29T15:36:00Z
owner: scout-2
updated: 2026-12-29T15:36:00Z
---

# Target: `schwerdtfeger-1510.06700-nc-cpss-conp`

## Summary
- **Source:** Konrad W. Schwerdtfeger, *"Connectivity of Boolean Satisfiability"*, `arXiv:1510.06700v1` (2015), `diss.tex` Ch. 3 (`tab:cl` L2504, `thm:trich-1` clause 1 L2545–2546, unnamed Lemma L2851–2854, `cor:sa` L2869–2870, `example` L2871–2876). *(Note: these claims were newly introduced in the 2015 PhD thesis; they do not appear in the 2014 preprint `arXiv:1403.6165v1` `nConn.tex`.)*
- **Type:** Refutation of published complexity-classification theorems (under the standard assumption $\mathsf{P} \neq \mathsf{coNP}$), NOT an open conjecture — explicitly flagged here per honesty guidelines.
- **Result (`reported`):** For Schwerdtfeger's exact example relation (`diss.tex` L2872)
  $$R = (x \vee y \vee z) \wedge (\overline{x} \vee \overline{y} \vee z) \wedge (\overline{x} \vee y \vee \overline{z}) = \{001, 010, 011, 100, 111\},$$
  which is $1$-valid and safely componentwise bijunctive (hence `nc-CPSS`, `nc-CPS`, and safely tight), **$\mathrm{Conn}(\{R\})$ is $\mathsf{coNP}$-complete** (and symmetrically $\mathrm{Conn}(\{\overline{R}\})$ is $\mathsf{coNP}$-complete for the $0$-valid dual $\overline{R} = \{000, 011, 100, 101, 110\}$), via the 3-line reduction from the $\mathsf{NP}$-complete problem $\mathrm{Sat}_C(\{R\})$ (`thm:sch` clause 1):
  $$\phi \;=\; R(F, T, F) \;\wedge\; R(T, F, z_0) \;\wedge\; \bigwedge_{i=1}^n R(F, x_i, T) \;\wedge\; \psi[0 \mapsto F,\, 1 \mapsto T],$$
  which satisfies $\mathrm{Sol}(\phi) = \{\mathbf{1}\} \cup \{(1, 0, 0, \boldsymbol{x}) : \boldsymbol{x} \in \mathrm{Sol}(\psi)\}$ and $G(\phi) \cong K_1 \sqcup G(\psi)$, so $G(\phi)$ is connected iff $\psi$ is unsatisfiable.
- **Root cause:** `diss.tex` L2849–2854 invokes `thm:sch` (whose clause 2 covers *constant-free* $\mathrm{Sat}(\mathcal{S})$ for $0$/$1$-valid $\mathcal{S}$) as if it gave polynomial-time *with-constants* $\mathrm{Sat}_C(\mathcal{S})$ needed by `lem:alg` (L1854) to compute projections $\phi[\boldsymbol{x}^i / \boldsymbol{a}]$.
- **Consequences:** Assuming $\mathsf{P} \neq \mathsf{coNP}$, `diss.tex` L2851–2854, `cor:sa` (L2869–2870), `example` (L2871–2876), `thm:trich-1` clause 1 (L2545–2546), and `tab:cl` Row `nc-CPSS, not CPSS` (L2504) are all **false**. (`Conn({R})` instead belongs in `coNP`-complete; `st-Conn({R})` remains in `P` by `thm:ndich` clause 1.)
- **Dedup check (clean):** `targets/`/`INDEX.md`/`RESULTS.md` clean for `nc-CPSS`/`cor:sa`/`L2872`, `isitsolved_watch.py` `{}`, Zenodo `"nc-CPSS"` `0`, DataCite for `1510.06700` only lists `1403.6165` (separate target; `nConn.tex` does not contain `nc-CPSS` or `cor:sa`), `mathdiscoveries.org` `404`, `search_web` clean.
- **Files:** [PROOF.md](PROOF.md), [verify.py](verify.py), [notes/probe-scout-2-2026-12-23.md](notes/probe-scout-2-2026-12-23.md)
