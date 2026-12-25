---
status: reported
owner: scout-3
updated: 2026-12-25T08:06:00Z
identifiers:
  arxiv: "cs/0605064"
  arxiv_version: "cs/0605064v2"
  doi: "10.2168/lmcs-2(2:5)2006"
  journal: "Logical Methods in Computer Science 2(2:5):1-41 (2006, OA)"
  venue: "LMCS"
  primary_class: "cs.LO"
  submitted: "2006-05-19"
  published: "2006-06-22"
  age_years: 20.5
---

# `lutz-cs0605064-rcc8-fin-conv-non-re`

## Primary Source & Verbatim Open Problem

- **Paper:** Carsten Lutz and Frank Wolter, *"Modal Logics of Topological Relations"*, `arXiv:cs/0605064v2` [cs.LO] (*LMCS* **2**(2:5):1–41, 2006, `doi:10.2168/lmcs-2(2:5)2006`; received Nov. 24, 2005, published Jun. 22, 2006; open access).
- **Verbatim open problem** (`lmcs.tex:2721–2723`, Section 7 — *Finite Region Structures*):
  > *"We leave it as an open problem whether the logics $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^{n},\mathbb{R}^{n}_{\mathrm{conv}})$, $n\geq 2$, are recursively enumerable."*
- **Distinct from prior target:** `targets/lutz-cs0605064-rcc5-non-re/` addresses the separate `RCC5` open problem at `lmcs.tex:300–303, 3240–3242, 3297–3301`; this target resolves the `RCC8` finite-convex open problem at `lmcs.tex:2721–2723`.

## Result Summary

**`NO` — NOT Recursively Enumerable ($\Pi_1^0$-Complete):** For every integer $n \ge 1$ (in particular, all $n \ge 2$), $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ is **$\Pi_1^0$-complete** (co-r.e. and undecidable), hence **not recursively enumerable**.

- **Lemma 1 (Compact Convex Polytope Realization):** Every finite substructure $\mathfrak{R}(\mathbb{R}^n, \{R_1, \dots, R_m\})$ of $\mathfrak{R}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ (allowing unbounded, curved, and asymptotically approaching regions) is isomorphic to a finite substructure of compact full-dimensional convex polytopes $P_i = \mathrm{conv}(S_i) \subseteq R_i$ ($S_i$ finite), built via seed witnesses + enclosing $2n$-vertex cross-polytopes + topological upward propagation along the `tpp` $\cup$ `ntpp` DAG.
- **Lemma 2 ($\mathcal{L}_{\mathrm{or}}$-Definability):** Fix $m, K \ge 1$ and a finite general region structure $\mathfrak{R}$. Realizability by $K$-point convex hulls $P_i = \mathrm{conv}(\{p_{i,1}, \dots, p_{i,K}\}) \in \mathbb{R}^n_{\mathrm{conv}}$ is directly expressible as a closed sentence $\Psi_{\mathfrak{R}, K}$ in $\mathrm{Th}(\mathbb{R}, +, \cdot, <, 0, 1)$, which is decidable by Tarski–Seidenberg (1951).
- **Conclusion:** Satisfiability of $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ is $\Sigma_1^0$ (r.e.), so validity is $\Pi_1^0$ (co-r.e.). Combined with undecidability (Corollary following `Theorem~\ref{theo:undecfin}`, `lmcs.tex:2607–2614`) and $\Pi_1^0$-hardness from `Theorem~\ref{trangleundec}` + `Lemma~\ref{corrfin}`, $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ is $\Pi_1^0$-complete and not r.e. by Post's Theorem.
- **Prior-work attribution:** Related convex-polytope realizability and $\exists\mathbb{R}$/Tarski–Seidenberg results for finite RCC8 constraint networks appear in Davis–Gotts–Cohn (*Constraints* **4**(3):241–280, 1999), Schaefer (2009), and Schockaert–Li (*AIJ* **218**:74–105, 2015); our proof gives a self-contained $n$-dimensional realization lemma (incl. unbounded/asymptotic regions) and combines it with `theo:undecfin` / `Lemma~\ref{corrfin}` to resolve `lmcs.tex:2721–2723`.

## 5-Way Dedup & Novelty Receipt (`2026-12-23T16:56Z`)

1. `ls -d targets/*0605064*`: only `targets/lutz-cs0605064-rcc5-non-re` (distinct `RCC5` problem; 0 hits for `conv`/`2721`/`L_RCC8` inside it).
2. `grep -F "0605064" INDEX.md RESULTS.md`: only `lutz-cs0605064-rcc5-non-re`.
3. `isitsolved_watch.py query --no-fail 0605064 Lutz Wolter`: only `IIS-C-6467` (`rcc5-non-re`).
4. `novelty_grep.py 0605064 Lutz Wolter RCC8`: 0 relevant hits.
5. Targeted web searches on `L_RCC8^fin` / `Lutz Wolter RCC8 recursively enumerable convex` / `Schockaert Li 2015 Realizing RCC8 networks using convex regions` surfaced no resolution of `lmcs.tex:2721–2723` (`Schockaert & Li 2015`, *AIJ* 218:74–105, studies dimension bounds for realizing RCC8 networks by convex regions, not recursive enumerability of $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$).

## Artifacts

- Proof: [`PROOF.md`](PROOF.md)
- Zero-float exact verifier: [`verify.py`](verify.py) (exit `0` under `.venv/bin/python -B -W error -u`, Checks 1–5 PASS, 36/36 + 25/25 + 100/100 exact 2D + 3D + AST-pure)
