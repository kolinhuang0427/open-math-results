# Intermediate Efficient Complete C-Labelings for Outermost-to-CSR Transformations

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T02:23:39Z`
- **Outcome:** `proved`
- **Source:** Jörg Endrullis and Dimitri Hendriks, *"Transforming Outermost into Context-Sensitive Rewriting"*, *Logical Methods in Computer Science* **6**(2:5):1–39, 2010 (§11 *Discussion*, p. 38, referring to Example 9.9, p. 35, and Definitions 3.10, 5.2–5.3, 7.3, 8.3, 9.1, 9.5; preliminary conference version *RTA 2009*, LNCS **5595**:305–319, `doi:10.1007/978-3-642-02348-4_22`)
- **Owner:** `scout-1`
- **Updated:** `2026-12-27T15:09:02Z`
- **Identifiers:**
  - `doi:10.2168/lmcs-6(2:5)2010`
  - `lmcs:1105`
  - `arXiv:1005.5648v2`
  - `Zbl 1191.68362`
  - `ISSN 1860-5974`

## VoR Verification & Metadata

- **Canonical VoR PDF:** `https://lmcs.episciences.org/1105/pdf` (`39` pp., `page_count == pp. 1–39`, `457,176` B, SHA-256 `d5f806db31c29303e3f380b369ae1d098b57ed96db3cddd56aea14ba9b1d855a`, `0` errata on landing page).
- **Self-deposit & author mirrors:** `arXiv:1005.5648v2` (`[cs.LO]`, submitted `2010-05-31`) is **byte-identical** to the VoR PDF (`457,176` B, SHA-256 `d5f806db31c29303e3f380b369ae1d098b57ed96db3cddd56aea14ba9b1d855a`). Author-site copy (`termination-outermost-2010.pdf`, `443,828` B, `39` pp.) has byte-identical extracted text.
- **Dates & header artifact:** PDF p. 1 prints `Vol. 6 (2:??) 2010, pp. 1–39`, `DOI:10.2168/LMCS-6 (2:??) 2010`, `Submitted Oct. 29, 2009; Published Jun. 29, 2010` (age `16.5` yr); the DOI and Episciences record assign `6(2:5)2010`.
- **License discrepancy:** PDF p. 39 footer prints `Creative Commons Attribution-NoDerivs License` (`CC BY-ND 2.0`, `http://creativecommons.org/licenses/by-nd/2.0/`), whereas Crossref and the Episciences/arXiv landing metadata list `nonexclusive-distrib/1.0` (`https://arxiv.org/licenses/nonexclusive-distrib/1.0`).

## Verbatim Open Question

From §11 (*Discussion*), p. 38 of the VoR PDF (referring to Example 9.9, p. 35, which revisits Example 9.4, pp. 33–34; the same open question appears in *RTA 2009* citing Example 6.6):

> "Another question is whether there are interesting labelings between minimal and maximal. In particular, are there more efficient complete labelings? Here efficiency is measured in the size of the signature and the number of rules of the transformed system. In Example 9.9 it would have been sufficient to label `cons` with the interpretation of the left argument, saving two symbols and two rules of the transformed system."

## Resolution Summary (`PROOF.md`, `173` lines)

We define **relevant-argument projection C-labelings** $\langle \mathcal{A}, \pi_{\mathrm{rel}}, \Sigma_{\mathrm{red}} \rangle$ via the monotone least fixed point $\mathrm{rel}^*$ of five purely syntactic/semantic closure conditions `(R1)` (redex dependence), `(R2)` (algebra dependence), `(R3')` (all-`rel`-edge RHS-to-LHS variable propagation, including the collapsing clause $r \in \mathcal{X}$), `(R4)` (non-linear LHS variable paths), and `(R5)` (LHS non-variable subterm positions), computable in polynomial time directly over $\mathcal{R}$ without constructing $P^\pi(\mathcal{R})$:

1. **Main Theorem (Soundness & Completeness for Left-Linear TRSs):** For every left-linear TRS $\mathcal{R}$ and every finite core C-model redex-algebra $\mathcal{A}$ for $\mathcal{R}$ (in particular, canonical minimized left-linear/full redex-algebras of Definitions 7.3/8.3, which are always C-models; `(R5)` implies `(R1)` and `(R2)` on them), $\pi_{\mathrm{rel}^*}$ inherits soundness, completeness, and coreness from $\mathcal{A}$; hence $\triangle_{\pi_{\mathrm{rel}^*}} \mathcal{R}$ is sound for outermost ground termination (Theorem 5.8). Moreover, whenever $\mathcal{A}$ is complete and $\mathcal{R}$ is outermost ground terminating, $\triangle_{\pi_{\mathrm{rel}^*}} \mathcal{R}$ is **terminating** on all terms (including open and arbitrarily ill-labeled terms), proved self-containedly by induction on bad-edge rank without invoking Theorem 5.12.
2. **Benchmarks (strictly beating §11's Example 9.9 hint):**
   - **Example 9.9:** $|\mathrm{lab}(\Sigma)|$ drops `9 → 6` (§11 hint: `7`), $|\triangle_\pi \mathcal{R}|$ drops `6 → 3` (§11 hint: `4`), matching $\pi_{\min}$'s rule count while staying terminating via EH10's exact integer polynomial interpretation.
   - **`R1` (Ex. 3.9/5.1):** $|\mathrm{lab}(\Sigma)|$ drops `9 → 6`, $|\triangle_\pi \mathcal{R}|$ drops `20 → 11` (`-45%`; strictly applying Definition 5.2 yields `20` rules for $\pi_{\max}$, vs `19` printed in Example 5.1 because Remark 5.4 omits expanding one collapsing instance).
   - **`R3` (Ex. 5.5):** $|\mathrm{lab}(\Sigma)|$ drops `29 → 26`, $|\triangle_\pi \mathcal{R}|$ remains `200 / 200`.
   - **`R4` (Ex. 5.9, non-left-linear):** `|A| = 1`, `3/3` symbols, `5/5` rules.
3. **Sharpness of Every Condition:** Standalone checks verify `(R1)` and `(R2)` for general core algebras; dropping `(R3')` reproduces Example 9.4's non-determinism on Example 9.9; restricting `(R3')` to root-reachable `rel`-paths fails on the `3`-rule left-linear TRS $\mathcal{R}_{\mathrm{killer}} = \{k(x) \to h(\mathrm{inf}(x)),\, \mathrm{inf}(x) \to \mathrm{cons}(x, \mathrm{inf}(s(x))),\, \mathrm{cons}(s(x), y) \to \mathrm{nil}\}$ (`rk = 0 → 1`); dropping `(R4)` yields a `4`-rule outermost-terminating quasi-left-linear TRS with an exact `2`-step $\mu$-loop; dropping `(R5)` yields a `5`-rule outermost-terminating left-linear TRS with an exact `3`-step $\mu$-loop.
4. **Exponential Gap Family ($\mathcal{R}_n$):** For every $n \ge 1$, the non-erasing left-linear TRS $\{f(x_1,\dots,x_n) \to c(x_1,\dots,x_n),\; g(a) \to b\}$ has $|\mathcal{A}| = 2$, $|\mathrm{lab}_{\mathrm{rel}}(\Sigma_n)| = 6$ vs $2^{n+1} + 4$, and $|\triangle_{\pi_{\mathrm{rel}}} \mathcal{R}_n| = 2$ vs $2^n + 1$.

- **Scope limits:** Completeness is proved for **left-linear** TRSs. Global (ill-labeled) termination completeness for quasi-left-linear TRSs under `(R1)–(R5)`, extension to dynamic labeling $\uparrow_\pi \mathcal{R}$ (§6), and non-projection partition/congruence C-labelings (with minimum-size uniqueness and complexity) remain open.
- **Disclaimer:** This proof is not externally peer-reviewed and not formalized in Lean 4.

## Verification (`verify.py`, `844` lines)

Command (`.venv/bin/python -B -W error -u targets/endrullis-hendriks-lmcs2010-outermost-csr-labelings/verify.py`, exit `0`, `0.03s`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=8219 | EH10_VERIFY_OK Ex9.9=(2, 6, 9, 3, 6) hint=(7,4) R1=(4, 6, 9, 11, 20) R3=(4, 26, 29, 200, 200) R4_nll=(1, 3, 3, 5, 5) R_killer=(old_rk=1,new_rk=0) sharp=(R1:OK,R2:OK,R3p:OK,R4:2step_loop,R5:3step_loop) exp=[(1, 6, 8, 2, 3), (2, 6, 12, 2, 5), (3, 6, 20, 2, 9), (4, 6, 36, 2, 17)] ALL_CHECKS_PASSED
```

- **AST & keyword audit (`verify.py`, `844` lines):** `KW_WORD_HITS= {'import': 2, 'open': 3, 'eval': 1, 'exec': 1, 'compile': 1, 'getattr': 1, 'setattr': 1, 'delattr': 1, 'complex': 2, 'float': 2, 'sys': 3, 'ast': 12, '__import__': 1}` (all non-`import`/`ast`/`sys`/`open` word hits are string literals inside `ast_self_audit`'s `banned_names` set and `type(n.value).__name__` checks; `open` appears once as `with open(...)` and twice as `"open"` string literals; zero `.open`, zero float/complex constants, zero div/mod/pow/shifts/bitwise ops, zero `random` import). Benign substring hits: `KW_SUB_HITS= {'import': 10, 'open': 10, 'eval': 7, 'exec': 1, 'compile': 1, 'getattr': 1, 'setattr': 1, 'delattr': 1, 'complex': 2, 'float': 2, 'os': 9, 'sys': 3, 'ast': 14, 'vars': 30, '__import__': 1}` (e.g., `eval_term`, `open_calls`, `pos`, `vars_rel_all`).

## Novelty & Prior-Art Summary (Gate 2 Cleared)

- **Sibling check (`3,646` targets + `RESULTS.md`):** `0` same-paper siblings for `lmcs-6(2:5)2010`, `lmcs:1105`, or `1005.5648`.
- **Citation databases:** Crossref `EH10 = 3` (`EH09 = 5`), OpenCitations v2 `EH10 = 4` (`EH09 = 5`). **Semantic Scholar conflation noted:** S2 (`paperId: 0988e2045b1b7805ff90fbe4fa5bfa506eb73768`) reports `citationCount = 54` because it erroneously merges unrelated `arXiv:1002.4286` (Balcázar 2010, association rules); **`41/54`** entries are non-rewriting false merges and **`13/54`** are rewriting-related (plus S2 `EH09` `26/26`).
- **Inspected corpus & registries:** `15` unique non-self OA PDFs (`372` pp., `6,988,634` B; `18` total unique PDFs incl. VoR, author copy, and *RTA 2009* = `465` pp., `8,124,820` B), `isitsolved`, `lefttosolve`, `hexagonmath` (`11,177` URLs), `arXiv`, `Zenodo`, `DataCite`, `HAL`, `Figshare`, `zbMATH` (`Zbl 1191.68362`), and `34` web queries found **`0` prior resolutions** of §11 p. 38.
- **Disclosed residuals:** Paywalled S. Lucas (2020, *ACM CSUR* `10.1145/3397677`), S. Lucas (2021, *JLAMP* **121**:100680 `10.1016/j.jlamp.2021.100680`), J. Endrullis (2010, PhD thesis, VU Amsterdam, `hdl.handle.net/1871/15879`, inaccessible `403` not bypassed), R. Gutiérrez Gil (2010 PhD thesis, UPV), Giesl et al. (*TOPLAS* 2011), and closed *RTA 2009* citers (`Alarcón–Gutiérrez–Lucas 2010`, `Gutiérrez–Lucas 2010`, `Schernhammer–Gramlich 2010`, `Thiemann 2009`, `Raffelsieper–Zantema 2009`).
