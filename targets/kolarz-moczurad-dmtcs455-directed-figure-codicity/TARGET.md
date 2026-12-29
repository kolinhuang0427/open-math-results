# Target: Kolarz & Moczurad (DMTCS 2009) — Complexity of Directed Figure Codicity

- **Status:** reported
- **Reported (UTC):** 2026-12-29T01:19Z
- **Owner:** scout-3
- **Claimed (UTC):** 2026-12-28T18:12:16Z
- **Source:** Michał Kolarz and Włodzimierz Moczurad, *"Directed figure codes are decidable"*, *Discrete Mathematics and Theoretical Computer Science* (DMTCS) **11:2** (2009), pp. 1–14. DOI: `10.46298/dmtcs.455`. (Age: **17.5 years**, pre-2012.)
- **Exact Open Problem (Section 7, p. 12):**
  > *"It is interesting to note that the complexity of the codicity verification algorithm depends on the angle spanned by the translation vectors of figures. ... At the other end of spectrum, when the angle tends to zero, the figures resemble words and the algorithm becomes similar to the Sardinas and Patterson's algorithm, cf. Example 8. Estimating the complexity is an obvious subject for further research."*
  Decision problem `DIRECTED-FIGURE-CODE`: Given a finite non-empty alphabet $\Sigma$, an associative merging function $m : \Sigma \times \Sigma \to \Sigma$ (explicit table), and a finite set $X \subseteq \Sigma^\diamond_m$ of directed figures (each a finite connected $D \subseteq \mathbb{Z}^2$, $b \in D$, $e \in \Gamma(D)$, $\ell : D \to \Sigma$), decide whether $X$ is a uniquely decipherable code in $\Sigma^\diamond_m$.

## Gate 1 Novelty Receipt (UTC: 2026-12-28T18:11:20Z–2026-12-28T18:15Z)
- `ls targets/ | grep -iE "kolarz|moczurad|dmtcs.?455|figure|polyomino|codic"`: **0 hits**.
- `python3 tools/novelty_grep.py "directed figure" "Kolarz" "Moczurad" "codicity"`: **0 lines across 0/1130 files**.
- `python3 tools/isitsolved_watch.py query "directed figure" --no-fail`: 0 relevant hits (only unrelated geometry/Bitcoin/lean reports); `query "codicity"`: `[]`.
- `python3 tools/arxiv_fetch.py query '"directed figure" AND code' --max-results 10`: 1 hit — `arXiv:1604.02167v3` (W. Moczurad, *DMTCS* 19:1 #11, 2017, `10.23638/DMTCS-19-1-11`). Read in full (28 pp.): studies decidability vs. undecidability of UD/MSD/SD/ND codes with/without merging (no complexity bounds for UD $m$-codes; cites Kolarz & Moczurad 2009 Prop. 3).
- OpenCitations v2:
  - `10.46298/dmtcs.455`: `[]`.
  - `10.23638/dmtcs-19-1-11`: 1 citer (`10.1007/978-3-319-73117-9_39`, Anselmo–Giammarresi–Madonia 2017, *Encoding Pictures with Maximal Codes of Pictures*).
  - `10.1007/978-3-642-45278-9_42` (Moczurad 2013, domino graphs): `[]`.
  - `10.1007/978-3-642-15381-5_30` (Moczurad 2010, weak equality): `1604.02167v1` and `10.1007/978-3-642-35926-2_25` (IWOCA 2012).
  - `10.1007/978-3-642-35926-2_25`: `10.1007/978-3-030-51466-2_27` (Madonia 2020, *Two-Dimensional Codes*) and `10.1007/978-3-319-23021-4_5` (Anselmo–Giammarresi–Madonia 2015, *Unbordered Pictures*).
- Crossref (`query.author=Moczurad&query.title=directed+figure`): lists only 2008–2017 decidability/density papers (no complexity paper).
- GitHub (`"directed figure" code`): 0 repos.
- DataCite (`"directed figure" code`): 1 hit (`10.48550/arxiv.1604.02167`).
- Zenodo (`"directed figure codes"`): 0 hits.
- `search_web`: checked `"directed figure" ("PSPACE" OR "NP-complete" OR "EXPTIME" OR "coNP")`, `"Kolarz" "Moczurad"` + thesis/dissertation, `"Two-Dimensional Codes" Madonia "directed figure"`, `"Sardinas-Patterson" "two-dimensional" "PSPACE"`, `"directed figure" "Kozen"`. No complexity classification exists; exact complexity remains open.

## Result Summary
**Full Settlement:** `DIRECTED-FIGURE-CODE` is **`PSPACE`-complete**, and remains **`PSPACE`-complete** even for the fixed binary alphabet $\Sigma = \{0, 1\}$, fixed associative merging function $m = \pi_2$ (last-write-wins) or $m = \pi_1$ (first-write-wins), and **uniform constant translation vector** $\operatorname{tran}(x) = (2, 0)$ (angle $\alpha = 0$, all figures one-sided and collinear).
- **Upper bound (`PSPACE`):** Exact 2D cone separation + Cramer bounding-box theorem proves every reduced configuration along a greedy minimal-progress witness occupies $O(M^6 \log(|\Sigma| + 1))$ bits ($1 \le M \le \max_{x \in X} |\operatorname{dom}(x)|$ once empty/zero-translation cases are handled; valid including $|\Sigma| = 1$, with $X = \emptyset$ rejected as trivially a code), placing non-codicity in $\mathsf{NPSPACE} = \mathsf{PSPACE}$. Also identifies and fixes a subtle omission in Kolarz & Moczurad (2009), p. 6 and Step 5 (p. 9) (non-left-cancellative merging allows $x_0 \cdot x_1 = x_0 \cdot y_1$ with $x_1 \ne y_1$ even when no distinct first figures initiate a double factorization; fixed via the prefix-sharing phase $(\varepsilon, \varepsilon, \mathsf{diff}=0)$).
- **Lower bound (`PSPACE`-hard):** Direct polynomial-time reduction from binary DFA intersection non-emptiness (Kozen 1977; also proved self-containedly in Lemma 1 from deterministic linear-bounded automaton acceptance) to non-codicity of $X \subseteq \{0, 1\}^\diamond_{\pi_2}$ with uniform $\operatorname{tran}(x) = (2, 0)$ (and to $\pi_1$ with uniform $\operatorname{tran}(x) = (2, 0)$ via unit shift + endpoint reversal + order reversal composed with horizontal reflection $\rho(x, y) = (-x, y)$). Uses a two-stream parity-staggered zipper that forces exact single-write matching on all data pixels and exploits last-write-wins ($\pi_2$) for left-cancellativity on every $x = 2r$ boundary after arbitrary shared prefixes $p \in X^*$.
- **Files & Verification Hashes:**
  - `PROOF.md` (SHA-256: `0e5b011e7cf2738e0932bf8f98c054afc9c81cb2126213f8c8146359cd9b57e1`)
  - `verify.py` (SHA-256: `b1027d8aa5ce838153b586026d9da829981058bb3b6b29b92987b90ad070eb79`; pure-stdlib, zero-float, zero-div, zero-mod, zero-pow, zero-shift, zero-bitop, AST-self-audited)
  - Verification command: `.venv/bin/python -B -W error -u targets/kolarz-moczurad-dmtcs455-directed-figure-codicity/verify.py` — exit code `0`, verbatim stdout `ALL_CHECKS_PASSED`.

## Scope and Non-Claims
1. **Verification status:** Written mathematical proof plus finite computational verification script (`verify.py`); not peer-reviewed and not machine-checked in a proof assistant (e.g., Lean).
2. **Unmodified Kolarz & Moczurad (2009) algorithm:** Settles the complexity of `DIRECTED-FIGURE-CODE` itself and establishes `PSPACE` membership via the fixed reduced-configuration algorithm (whose deterministic BFS over $2^{O(M^6 \log(|\Sigma| + 1))}$ states also yields `EXPTIME`); does not claim a tighter deterministic runtime bound for Kolarz & Moczurad's unmodified algorithm (which omits the Phase 0 common-prefix step on p. 6 and in Step 5 on p. 9).
3. **Merging-function and input scope:** The `PSPACE` upper bound holds for *all* finite non-empty $\Sigma$ and *all* associative $m : \Sigma \times \Sigma \to \Sigma$ (explicit table and explicit pixel lists). `PSPACE`-hardness is proved for fixed $|\Sigma| = 2$ and $m \in \{\pi_1, \pi_2\}$; exact complexity for unary alphabets ($|\Sigma| = 1$), other specific merging functions, bounded-height figures, or partial/non-overlapping catenation without merging (Section 7, paragraph 2) is not claimed.
4. **Code notion:** Covers uniquely decipherable (UD) directed figure codes under exact equality up to translation; weak equality, MSD/SD/ND codes, and infinite catenations/density are not covered.
