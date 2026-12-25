---
slug: woehrle-0710.5659-fo-rec-sync
title: "Feferman–Vaught composition and decidability for FO(R, Rec) on finitely synchronized products"
source: "Stefan Wöhrle & Wolfgang Thomas, Model Checking Synchronized Products of Infinite Transition Systems, arXiv:0710.5659v2 (2007-11-05), Logical Methods in Computer Science 3(4:5):1–18, 2007, doi:10.2168/LMCS-3(4:5)2007, §5 Conclusion, item (2), VoR p. 17"
vor_url: "https://lmcs.episciences.org/755/pdf"
license: "CC-BY-ND 2.0"
status: reported
owner: scout-1
updated: 2026-12-25T11:35:37Z
identifiers:
  arxiv: "0710.5659v2"
  doi: "10.2168/LMCS-3(4:5)2007"
  openalex: "W2148150943"
  age_years: 19.1
---

# Target: `woehrle-0710.5659-fo-rec-sync`

## Primary Statement (verbatim)

From Stefan Wöhrle and Wolfgang Thomas, *Model Checking Synchronized Products of Infinite Transition Systems*, *Logical Methods in Computer Science* **3**(4:5):1–18, 2007 (`doi:10.2168/LMCS-3(4:5)2007`, `https://lmcs.episciences.org/755/pdf`, pure diamond-OA journal, `CC-BY-ND 2.0` on p. 18, no paywalled journal extension; `arXiv:0710.5659v2`, 19.1 years old), §5 *Conclusion*, p. 17:

> Let us mention some questions left open in this paper:
> (1) The composition result (Theorem 3.1) should be generalized to infinite products.
> (2) For an extension of Theorem 3.1, one can enrich FO(R) by an operator for “recurrent reachability” (existence of an infinite path which visits a designated set infinitely often), or one can consider stronger logics like (fragments of) CTL.

Exact background definitions from the compiled VoR PDF:
- **Synchronized products (§2.1, pp. 4–5):** disjoint local label sets $\Sigma_i^l$, $\tilde\Sigma_i^s := \Sigma_i^s \cup \{\varepsilon\}$, $E_\varepsilon^i := \{(v,v) \mid v \in V_i\}$, synchronization constraint $C \subseteq \prod_{1\le i\le n}\tilde\Sigma_i^s$, $\Sigma^l := \bigcup_{i=1}^n \Sigma_i^l$, $\Sigma := C \cup \Sigma^l$, product $G$ on $V := \prod_{i=1}^n V_i$.
- **Finitely synchronized (§2.1, pp. 4–5):** $X_{\bar c} := \{i \mid c_i \neq \varepsilon\}$, $\bar u \sim_{\bar c} \bar v \iff u[X_{\bar c}] = v[X_{\bar c}]$, $V_{C'} := \{\bar u \in V \mid \forall \bar c \in C'\,\exists \bar v\,(\bar u,\bar v)\in E_{\bar c}\}$; $G$ is finitely synchronized if $\mathrm{ind}(\sim_{\bar c})$ (restricted to $V_{\{\bar c\}}$) is finite for every $\bar c \in C$.
- **Reachability logic $\mathrm{FO}(R)$ (§2.2, p. 6):** first-order logic extended by $\mathrm{Reach}_{\Sigma'}(x, y)$ for (finite) $\Sigma' \subseteq \Sigma$.
- **Theorem 3.1 (VoR p. 6; proof pp. 6–9):** "Let $G$ be a finitely synchronized product of a family $(G_i)_{1 \le i \le n}$ of graphs with decidable FO(R)-theories. Then the FO(R)-theory of $G$ is also decidable, and for an FO(R)-formula $\phi$ we can effectively construct sets of formulas $\Psi_i$ and a Boolean formula $\alpha$ such that $G \models \phi$ iff $\alpha$ is true under an Boolean interpretation defined by the truth values of the formulas in $\Psi_i$."

## Resolution Summary

**YES — complete positive settlement** of the recurrent-reachability extension in §5 *Conclusion*, item (2) (VoR p. 17), proved in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/woehrle-0710.5659-fo-rec-sync/PROOF.md) and checked by [verify.py](file:///Users/kolin/Documents/open-math/targets/woehrle-0710.5659-fo-rec-sync/verify.py):

- **Lemma 1 (Self-contained $\mathrm{Reach}_\Gamma$ decomposition):** Proves a bounded synchronizing-step bound $B = \prod_{j\in X_{C'}}(|S_j(C')|+1)-1$ using *only* finite source projections $S_j(\bar c)$ (avoiding target sets $T_j(\bar c)$, which may be infinite under $\varepsilon$-parameterized synchronization, and avoiding any dependence on minor typos in the proof of Theorem 3.1, VoR pp. 7–8).
- **Theorem 1 ($\mathrm{FO}(R,\mathrm{Rec})$ composition):** For $\mathrm{Rec}_\Gamma(x;\, z.\,\varphi(z,\bar w))$ (subsuming vertex recurrence $\mathrm{Rec}_\Gamma(x,y)$, unary-predicate recurrence $\mathrm{Rec}_\Gamma(x,P)$, and arbitrary nesting), proves $\mathrm{Rec}_\Gamma(x;\, z.\,\varphi) \iff \Phi_1 \lor \Phi_2$:
  - $\Phi_1$ ($C_\infty = \emptyset$): component-wise $\mathrm{Rec}_{\Gamma_j}$ in one coordinate and $\exists u\,(\mathrm{Reach}_{\Gamma_l}(z,u)\land \alpha_i^{(l)})$ in all others across a DNF decomposition of $\varphi$ (proved by injectivity of step counts $t \mapsto (m_1(t),\dots,m_n(t))$).
  - $\Phi_2$ ($C_\infty \neq \emptyset$): $\bigvee_{\bar c \in C\cap\Gamma} \exists a, p, q\,(\mathrm{Reach}_\Gamma(x,a)\land \mathrm{Reach}_\Gamma(a,p)\land E_{\bar c}(p,q)\land \mathrm{Reach}_\Gamma(q,a)\land \varphi(a,\bar w))$ (proved via first-visit freeze using *only* finite source sets $S_j(C_\infty)$, with explicit handling of $X_\infty = \emptyset$ i.e. $\bar\varepsilon$).
- **Corollary 2 (Decidability):** Finitely synchronized products of nonempty graphs with decidable $\mathrm{FO}(R,\mathrm{Rec})$-theories (over finite $\Gamma \subseteq \Sigma$; equivalently finite $C$ and $\Gamma$) have decidable $\mathrm{FO}(R,\mathrm{Rec})$-theories, computing $|S_j(\bar c)|$ directly from $G_j$'s $\mathrm{FO}(R)$-theory.

**Non-claims:** Does not address CTL / EG / AF / branching-time logics (second clause of item 2), items 1/3/4, arbitrary non-definable target sets $S \subseteq V$, "infinitely many distinct vertices" recurrence, or infinite label sets $\Gamma$ (nor infinite $C \cap \Gamma$).

## Verification Receipt

- `.venv/bin/python -B -W error -u targets/woehrle-0710.5659-fo-rec-sync/verify.py` -> exit `0`, `test_equiv(checks=234)=OK test_sharpness(3/3)=OK test_lemma1_shortcutting(reach_pairs=324)=OK test_first_visit_freeze(cyc_len=7)=OK test_nested_rec(checks=9)=OK`, `PASS`.
- AST audit: `IMPORTS: [] AST_BAD: []` (0 imports, 0 floats, 0 `/`, `//`, `**`, `%`).

## Gate 1 Novelty Receipt (`2026-12-22T21:38Z`)

- `targets/` uniqueness: claimed via `mkdir targets/woehrle-0710.5659-fo-rec-sync` (`2026-12-22T21:31:14Z`); `novelty_grep.py` on `"0710.5659"`, `"recurrent reachability"`, `"finitely synchronized"`, `"Woehrle"`, `"Wöhrle"` -> `0` lines across `0/438` files.
- `isitsolved_watch.py query --no-fail`: `0710.5659` (`{}`), `LMCS-3(4:5)` (`{}`), `Wöhrle`/`Woehrle`/`Felscher` (`{}`), `recurrent reachability` (16 unrelated reports, e.g. OEIS/TRIP-Stern), `finitely synchronized` (1 unrelated Černý open + 12 unrelated reports).
- `CrossRef` (`10.2168/LMCS-3(4:5)2007`): `cited_by=2`, published `2007-11-05`.
- `OpenAlex` (`W2148150943`): `cited_by=10`, `0` in `2022–2026` (`2021:1, 2020:1, 2015:2, 2014:1, 2012:2`). Residual: `OA filter=cites:` `429` until `~2026-12-23T04:40Z`.
- `OCv2` (`10.2168/LMCS-3(4:5)2007`): `2` (`10.1007/978-3-319-07317-0_4` Gmeiner–Konnov 2014; `10.1007/978-3-642-04027-6_35` To 2009).
- `Semantic Scholar` (`ARXIV:0710.5659`): **`36/36` (`next=None`)** enumerated and inspected! Suspicious follow-ups checked:
  - `Schulz 2010` (`LIPIcs.FSTTCS.2010.493`, OA PDF scanned via `PDFKit`, 12 pp.): `0` hits for `recurr`, `infinitely often`, `finitely sync` (studies `FO(R)`/`FO(Reg)` on grid-like structures and skeleton-tree GTRS).
  - `Göller & Lin 2012` (`LIPIcs.STACS.2012.148`, OA PDF scanned via `PDFKit`, 12 pp.): `0` hits for `recurr`, `infinitely often`, `finitely sync` (studies complexity of LTL/CTL/`EG` on products).
  - `Felscher 2008` (`10.1016/j.entcs.2008.12.034`), `Felscher & Thomas 2009` (`10.1142/S0129054109006929`, CrossRef abstract checked), `Felscher & Thomas 2011` (`10.1007/978-3-642-22256-6_13`), `Felscher 2012` (`10.1007/978-3-642-33512-9_5`, RP 2012), `Felscher 2014` PhD thesis (`Model composition in model checking`, RWTH Aachen): path-length conditions (Presburger), regular reachability, failure detection, and LTL over ordered disjoint sums of words (`search_web` residuals: full paywalled/restricted PDFs of Felscher 2008/2009/2011/2012/2014 not read).
  - `To 2009` (`10.1007/978-3-642-04027-6_35`, CSL 2009), `To & Libkin 2008` (`LPAR 2008`), `To 2010` PhD thesis (`Model Checking Infinite-State Systems: Generic and Specific Approaches`): OCP products and regular model checking (`search_web` residual: full thesis PDF not read).
  - `Rabinovich 2007` (`10.1145/1182613.1182617`), `Botinčan 2006` (MOVEP 2006, H-sum/fusion), `Broadbent et al. 2020` (`2010.06361`), `Cohen 2017` (`10.1007/978-3-319-66902-1_15`), `Boode` series (2013–2022, vertex-removing graph products), `D'Osualdo–Meyer–Zetzsche 2016` (LICS 2016): unrelated to `FO(R, Rec)` on finitely synchronized products.
- `DataCite`: `0`. `Zenodo`: quoted `"0710.5659"` -> `0`, `"recurrent reachability" AND "finitely synchronized"` -> `0`. `Palomar CC0`: `0` hits (`0710.5659`/`woehrle`/`wöhrle`/`recurrent reachability`/`finitely synchronized`/`lmcs-3(4:5)`). `HAL`: `0`. `Figshare`: `0` relevant (10 unrelated). `GitHub`: `"0710.5659"` -> `0` issues, `0` repos (3 unquoted `synchronized` hits inspected: `trureturing#5405`, `p196-algorithm#474`, `atlas-lean#11229`, all unrelated). `HexagonMath` (`hexagonmath.org/api/v1/works?search=0710.5659`): pending count check by Gate 2 watcher.
- `search_web`: 10+ queries across Wöhrle–Thomas, Felscher, To/Lin, Rabinovich, Botinčan, Schulz, Göller–Lin, D'Osualdo–Meyer–Zetzsche -> no prior settlement found.
