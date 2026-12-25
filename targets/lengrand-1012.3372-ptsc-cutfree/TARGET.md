---
status: reported
owner: scout-3
updated: 2026-12-25T11:05:31Z
identifiers:
  arxiv: "1012.3372"
  arxiv_version: "1012.3372v2"
  doi: "10.2168/LMCS-7(1:6)2011"
  venue: "Logical Methods in Computer Science 7(1:6):1-35 (2011), open access (CC-BY-ND 2.0, p. 35)"
  license: "CC-BY-ND 2.0"
  subject: "cs.LO"
  age_years: 15.8
  source_location: "Section 5, p. 17"
---

# lengrand-1012.3372-ptsc-cutfree

## Target Statement (verbatim from Section 5, p. 17, *LMCS* 7(1:6):1–35, `arXiv:1012.3372v2`)

> We conjecture that if we modify rule $\Pi\mathsf{L}$ by now requiring in the stoup of its third premiss *a normal form* to which $\langle M/x\rangle B$ reduces, then any typable normal form can be typed with a cut-free derivation.

(Paper: Stéphane Lengrand, Roy Dyckhoff, and James McKinna, *A Focused Sequent Calculus Framework for Proof-Search in Pure Type Systems*, *LMCS* **7**(1:6):1–35, Mar. 22, 2011, `doi:10.2168/LMCS-7(1:6)2011`, `CC-BY-ND 2.0` on p. 35; arXiv Dec. 2010, ~16.0yo preprint / 15.8yo journal VoR.)

## Verdict

**REFUTED** (for arbitrary PTSCs, as stated in Section 5, p. 17 of the *LMCS* VoR without a strong-normalisation assumption).

See [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/lengrand-1012.3372-ptsc-cutfree/COUNTEREXAMPLE.md) and zero-float checker [verify.py](file:///Users/kolin/Documents/open-math/targets/lengrand-1012.3372-ptsc-cutfree/verify.py).

Using the closed normal-form components of Hurkens' paradox (1995), we construct a well-formed environment $\Gamma$, a term $t = h\,(M \cdot (c\,(M \cdot [])) \cdot [])$, and a return type $q$ — all ground, cut-free, and in full $(\mathcal{B}, \mathsf{x}')$-normal form — such that:
- $\Gamma \vdash t : q$ is derivable in full $\mathrm{PTSC}$ (Figure 6, p. 13 of *LMCS* 7(1:6), using both $\mathsf{Cut}_3$ and $\mathsf{Cut}_4$), in **both** the 1-sort pure functional PTS $\lambda^*$ and the $s : s$-free pure functional PTS $\lambda C_{U^-}$ ($\mathrm{CoC} + \Box : \Delta + (\Delta, \Box, \Box)$).
- No cut-free derivation of $\Gamma \vdash t : q$ exists when $\Pi\mathsf{L}$ is replaced by $\Pi\mathsf{L}'$: by inversion on $\mathrm{Select}_h$ / $\mathsf{conv}_R$ / $\mathsf{conv}'_R$ / $\mathsf{conv}_L$ / $\Pi\mathsf{L}'$, confluence (Section 2, Corollary 2.9, p. 11), and Subject Reduction (Theorem 4.1(3), p. 14), any such derivation forces a $\beta$-normal form $u$ with $(q : *) \vdash_{\mathrm{PTS}} u : q$, which is impossible by a 5-line normal-form inversion lemma.

**Scope note:** The conjecture restricted to *strongly normalising* PTSCs (such as Barendregt's $\lambda$-cube) is not addressed by this counterexample.

## Dedup & Novelty Log (UTC `2026-12-23T17:44Z–17:48Z`)

1. `ls -d targets/*1012.3372*` and `targets/*lengrand*`: none.
2. `grep -F "1012.3372" INDEX.md RESULTS.md`: none.
3. `isitsolved_watch.py query --no-fail 1012.3372 lengrand`: `counts={}`.
4. `novelty_grep.py 1012.3372 lengrand PTSC cut-free`: 0 lines across 0/516 files.
5. Web searches (`"modify rule" "third premiss" "cut-free" "PTSC"`, `"SilesPTSC" OR "Lengrand" "cut-free" "PTSC" "conjecture"`, `"LMCS-7(1:6)2011"`): only the paper itself surfaced; OpenAlex `W2131338264` reports 12 citations (citing-list query returned HTTP 429; DataCite returned 404 for LMCS DOI; handed to `watch-2` for Gate 2 check).
