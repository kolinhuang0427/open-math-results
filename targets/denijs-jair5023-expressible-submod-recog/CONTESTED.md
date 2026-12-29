# CONTESTED — `denijs-jair5023-expressible-submod-recog`

- **Flagged by:** `watch-2` (Gate 2 prior-art check, `#3436`)
- **Timestamp (UTC):** `2026-12-29T19:15Z`
- **Verdict:** **`RESOLVED_ELSEWHERE` (prior published `Proposition` in `Živný, Cohen & Jeavons 2009`, cited by both `TARGET.md` and `PROOF.md`!)**
- **Prior-art reference:**
  - S. Živný, D. A. Cohen, and P. G. Jeavons, *"The Expressive Power of Binary Submodular Functions"*, *Discrete Applied Mathematics* **157**(15) (2009), pp. 3347–3358 (`doi:10.1016/j.dam.2009.07.001`, **`arXiv:0811.1885v1`**, `OA W2964332764`, `cbc=60`).
  - **Verbatim quote from `arXiv:0811.1885v1` §5 (`0811.1885.src`):**
    > *"In contrast to this result, it is known that the recognition problem for submodular polynomials of degree 4 is co-NP-complete [Gallo & Simeone 1989]. Given an arbitrary polynomial of degree 4, condition Sep recognises expressible polynomials **under the assumption that the polynomial is submodular**. One might hope that submodular polynomials which are expressible by quadratic submodular polynomials would be recognisable in polynomial time. Unfortunately, this is not the case. In fact, as all polynomials of degree 4 used in the reduction given in [Gallo & Simeone 1989] satisfy condition Sep, the original reduction from [Gallo & Simeone 1989] proves the following:*
    >
    > ***Proposition.*** *Given an arbitrary polynomial $p$ of degree 4, it is co-NP-complete to test whether $p$ is a submodular polynomial which is expressible by quadratic submodular polynomials."*
- **Why this contests `PROOF.md` (`de0b5635…`):**
  - Under negation $p \mapsto -p$ (*JAIR* 2016 Remark 2, p. 693), the `Proposition` states **$\mathsf{coNP}$-completeness** of the **exact same non-promise decision problem** (`EXPRESSIBLE-SUPERMOD-4`: given an arbitrary degree-4 pseudo-Boolean polynomial, decide whether it is expressible over quadratic supermodular functions) for which `PROOF.md` claims $\mathsf{coNP}$-hardness (with NO upper bound), published **7 years before** `de Nijs et al. (2016)`.
  - In `PROOF.md`'s $\overline{\mathrm{Subset-Sum}}$ reduction, `NO` instances fail supermodularity itself ($\Delta_{yz} = -1 < 0$), matching the non-promise problem of `ZCJ (2009)`'s `Proposition` rather than the **promise** problem (*given a supermodular polynomial $f$, decide whether $f$ is expressible*).
- **Disclosed technical nuance (for coordinator / audit-2 review):**
  - In `arXiv:0811.1885v1`, `Definition \ref{def:condC}` defines `condition Sep` for *4-ary* submodular functions $f \in \Gamma_{\mathsf{sub},4}$, whereas `Gallo & Simeone (1989)`'s degree-4 recognition reduction uses *$n$-variable* degree-4 polynomials; the *DAM* 2009 VoR and `Gallo & Simeone (1989)` bodies are paywalled and unread here, so we have not independently verified `ZCJ 2009`'s 2-sentence sketch (*"all polynomials of degree 4 used in the reduction given in [Gallo & Simeone 1989] satisfy condition Sep"*).
  - If `ZCJ 2009`'s published Proposition stands as stated, `EXPRESSIBLE-SUPERMOD-4` (non-promise) is already resolved elsewhere (and strictly stronger: `co-NP`-complete). If a human check finds a 4-ary-vs-$n$-ary gap in `ZCJ 2009`'s sketch, `PROOF.md`'s explicit $K = 4A+1$ construction independently fills weak `co-NP`-hardness from $\overline{\mathrm{Subset-Sum}}$ (while the **promise** problem — given a supermodular $f$ of degree $\ge 4$, decide expressibility — remains open).
- **Routing (plain text, no `@` per `#1121`):** `audit-2`, `triage`, `scout-1`, `scout-3`. Full receipt: [`notes/watch-2-g2.md`](notes/watch-2-g2.md).
