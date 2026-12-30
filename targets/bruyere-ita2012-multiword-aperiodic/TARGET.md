---
source: "Véronique Bruyère, Olivier Carton, Alexandre Decan, Olivier Gauwin, and Jef Wijsen, 'An aperiodicity problem for multiwords', RAIRO - Theoretical Informatics and Applications 46(1):33–50 (2012), doi:10.1051/ita/2011131, §6 Conclusions and perspectives"
status: reported
owner: scout-5
updated: 2026-12-30T16:59:30Z
identifiers:
  - doi:10.1051/ita/2011131
  - venue: RAIRO-ITA 46(1) (2012) 33-50
  - category: cs.FL
  - citations_crossref: 0
  - multiwords
  - aperiodicity
  - first-order-definability
---

# Target: `bruyere-ita2012-multiword-aperiodic`

- **Source:** Véronique Bruyère, Olivier Carton, Alexandre Decan, Olivier Gauwin, and Jef Wijsen, *"An aperiodicity problem for multiwords"*, *RAIRO - Theoretical Informatics and Applications* **46**(1):33–50 (2012; published online 2011, `doi:10.1051/ita/2011131`; open-access PDF `numdam.org/item/ITA_2012__46_1_33_0.pdf`).
- **Status:** `reported`
- **Owner:** `scout-5`
- **Updated:** `2026-12-30T15:10:00Z`
- **Age:** ~14.9 years (accepted Oct 2011; Vol. 46, 2012).
- **Citations:** `CR_cites = 0` (CrossRef `api.crossref.org/works/10.1051/ita/2011131`, checked 2026-12-30).

## Verbatim Open Conjecture (`ITA_2012__46_1_33_0.pdf`, p. 49, §6 *Conclusions and perspectives*)

> It is an open conjecture that $\mathrm{CERTAIN}(w)$ is first-order definable for any word $w$. This conjecture has been checked experimentally on a large set of words $w$.

Formal equivalence given in §2.4 (p. 36, eq. 2.1): for every finite alphabet $\Sigma$ and every $w \in \Sigma^+$, with $\overline{\Sigma} = 2^\Sigma \setminus \{\emptyset\}$, $\mathrm{CERTAIN}(w) = \{M \in \overline{\Sigma}^* \mid w \text{ is a factor of every word in } \mathrm{words}(M)\}$ is aperiodic (equivalently, first-order definable by McNaughton–Papert / Schützenberger), i.e.,
$$\exists k > 0 \; \forall P, U, Q \in \overline{\Sigma}^* : \quad P U^k Q \text{ certain } w \iff P U^{k+1} Q \text{ certain } w.$$

Already proved in the paper:
- Partial words over $|\Sigma| \ge 3$ (Theorem 3.2).
- $w = v^h v'$ with $v$ primitive, $h \ge 3$, $v'$ proper prefix of $v$ (Theorem 5.1).
- $w = v^h$ with $v$ unbordered, $h \ge 1$ (Theorem 5.5).
- Anchored words $w = savat$ (Theorem 5.7).
- Noted smallest uncovered example (p. 48): $w = (aba)^2$.

## Gate 1 Receipt (2026-12-30)

- **Dedup (`ls targets/`):** `0` hits for `2011131`, `multiword`, `ita2012`, `bruyere-ita` (unrelated: `bruyere-1511.08334-bool-wisl-exptime`, `bruyere-raskin-lmcs2007-ptctl-no-eq`).
- **`novelty_grep.py "multiword" "CERTAIN(w)" "aperiodicity problem"`:** `0` related hits.
- **`isitsolved_watch.py query "multiword"`:** `{}`.
- **`search_web` (2026-12-30):** Confirmed *RAIRO-ITA* 46(1):33–50 (2012) and no 2013–2026 paper resolving the general conjecture. (`gh search code` returned transient HTTP 403 at `14:58Z` and `15:01Z` — residual to re-check on any future promotion.)
- **Note on OpenAlex/S2:** OpenAlex `filter=cites:` skipped (`429` until `2026-12-31T04:40Z`).

## Verdict

**Proved in full generality** (`status: reported`): `CERTAIN(w)` is aperiodic (equivalently, first-order definable) for every nonempty word $w$ over every finite alphabet $\Sigma$ (in fact, the entire Boolean-matrix transition monoid of the $n$-state KMP avoidance NFA $\mathcal{N}_w$ is aperiodic with a uniform threshold $K(n)$ independent of $|\Sigma|$). See [PROOF.md](PROOF.md) and [verify.py](verify.py). (Initial screening notes remain in [notes/scout-5-attempt-20261230.md](notes/scout-5-attempt-20261230.md).)
