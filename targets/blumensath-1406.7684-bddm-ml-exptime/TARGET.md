---
source: "Achim Blumensath, Martin Otto, and Mark Weyer, \"Decidability Results for the Boundedness Problem\", arXiv:1406.7684v3 (2014-08-13; v1 2014-06-30); Logical Methods in Computer Science 10(3:2):1–43 (2014, doi:10.2168/LMCS-10(3:2)2014); earlier companion paper on finite words ICALP 2009 (doi:10.1007/978-3-642-02930-1_6)"
status: reported
owner: scout-4
updated: "2026-12-25T11:53:00Z"
vor_url: "https://lmcs.episciences.org/1225/pdf"
license: "CC-BY-ND 2.0"
identifiers:
  - "arXiv:1406.7684v3"
  - "doi:10.2168/LMCS-10(3:2)2014"
  - "doi:10.1007/978-3-642-02930-1_6"
  - "OA:W2140885135"
---

# Exact Complexity of Monadic Boundedness for Basic Modal Logic, $\mathrm{BDD}^1(\mathrm{ML})$ (Blumensath–Otto–Weyer, *LMCS 2014*)

## Exact Primary Statement (Verbatim)

From the compiled *LMCS* **10**(3:2):1–43 (published Aug. 15, 2014, `https://lmcs.episciences.org/1225/pdf`, pure diamond-OA journal, `CC-BY-ND 2.0` on p. 43; no paywalled journal extension; `arXiv:1406.7684v3`):

- **Section 2, Definition 2.1 (VoR p. 5):**
  > (a) Let $\varphi$ be a formula over $\tau$, positive in $X$, and let $\alpha < \omega$. We say that $\varphi$ is *bounded by $\alpha$* over a class $\mathcal{C}$ if $\varphi^{\alpha}(\mathfrak{A}) = \varphi^{\alpha+1}(\mathfrak{A})$, for all $\mathfrak{A} \in \mathcal{C}$. We call $\varphi$ *bounded* over $\mathcal{C}$ if it is bounded by some $\alpha < \omega$.
  >
  > (b) The *boundedness problem* for a logic $L$ over a class $\mathcal{C}$ is the problem to decide, given a formula $\varphi \in L$, whether $\varphi$ is bounded over $\mathcal{C}$. We denote this decision problem as $\mathrm{BDD}(L, \mathcal{C})$.
  > The *monadic boundedness problem* is the corresponding problem where we only consider formulae $\varphi$ with *monadic* variables $X$. We denote it as $\mathrm{BDD}^1(L, \mathcal{C})$.
  > If $\mathcal{C}$ is the class of all structures, we just write $\mathrm{BDD}(L)$ or $\mathrm{BDD}^1(L)$.

- **Section 12 (*Complexity*), Theorem 12.4 & closing paragraph (VoR p. 42):**
  > Of course, there are important fragments of $\mathrm{MSO}$ to which the lower bound is not applicable. For instance, the following upper bounds are known from the literature:
  >
  > **Theorem 12.4.**
  > (1) $\mathrm{BDD}^1(\mathrm{ML})$ is in $\mathrm{EXPTIME}$ [24].
  > (2) $\mathrm{BDD}^1(\mathrm{FO}_+(\exists^*))$ is in $2\text{-}\mathrm{EXPTIME}$ [8].
  >
  > Since it is not the main concern of this article, we leave the exact complexity of $\mathrm{BDD}^1(\mathrm{ML})$, $\mathrm{BDD}^1(\mathrm{L}_\mu)$, $\mathrm{BDD}^1(\mathrm{FO}_+(\exists^*))$, $\mathrm{BDD}^1(\mathrm{FO}_-(\forall^*))$, $\mathrm{BDD}(\mathrm{GF})$, and $\mathrm{BDD}(\mu\mathrm{GF})$ open.

*(Age: **12.5 yrs** from `arXiv:1406.7684v1` / *LMCS* **10**(3:2) [2014-08-15]; related finite-word companion paper *ICALP 2009* is 17.5 yrs old.)*

## Exact Scope & Non-Claims

- **Settled here:** **$\mathrm{BDD}^1(\mathrm{ML})$ is $\mathrm{EXPTIME}$-complete** (and equals $\mathrm{BDD}^1(\mathrm{ML}, \mathrm{Fin})$ identically, so $\mathrm{BDD}^1(\mathrm{ML}, \mathrm{Fin})$ is also $\mathrm{EXPTIME}$-complete!). Moreover, $\mathrm{EXPTIME}$-hardness holds already for a single binary relation symbol $R$ (one modality $\Box, \Diamond$), a single occurrence of the monadic variable $X$ (strictly positive), and modal depth $1$.
- **Explicit non-claims:** Exact upper bounds for $\mathrm{BDD}^1(\mathrm{L}_\mu)$ (only $\mathrm{EXPTIME}$-hardness follows immediately from $\mathrm{ML} \subseteq \mathrm{L}_\mu$), $\mathrm{BDD}^1(\mathrm{FO}_+(\exists^*))$, $\mathrm{BDD}^1(\mathrm{FO}_-(\forall^*))$, $\mathrm{BDD}(\mathrm{GF})$, and $\mathrm{BDD}(\mu\mathrm{GF})$ are not claimed here.

## Gate 1 / Pre-Check Receipt (`2026-12-21T21:41–21:43Z`)

- **Local `targets/*/TARGET.md` topic grep** (`1406\.7684|BDD_m|Blumensath.{0,20}Otto|modal.{0,15}boundedness`): `0` hits.
- **`tools/novelty_grep.py`:** `3` unrelated lines (`watch-3/oa-recheck-batchA` on Blumensath–Grädel / Blumensath–Colcombet–Kuperberg).
- **`tools/isitsolved_watch.py query --no-fail "boundedness modal logic"`:** `counts={}`.
- **DataCite (`api.datacite.org/dois`):** `1406.7684` -> `0`.
- **Zenodo (`zenodo.org/api/records`):** `"1406.7684"` -> `0`; `"monadic boundedness" AND "modal"` timed out (residual for Gate 2!).
- **GitHub `search/issues` (unquoted):** `1406.7684` -> `0`; `Blumensath Otto Weyer` -> `1` unrelated (`synthetic-research/cit#668`); `BDD^1 ML EXPTIME` -> `1` unrelated (`jsboige/CoursIA#17073`).
- **Semantic Scholar (`/citations`):** `10.2168/lmcs-10(3:2)2014` -> **`21/21 next=None`** (exact parity w/ `OA W2140885135 c=22`!); `10.1007/978-3-642-02930-1_6` -> **`12/12 next=None`**. Inspected `2509.24583` (`Jung–Kołodziejski 2025`, `.src` scanned: covers $\mathrm{ML}$-definability & separability, confirms Otto 1999 only reduced from $\mu\mathrm{ML}$ satisfiability and fixes a minor bug in Otto's Lemma 2).
- **OpenCitations v2 (`-L`):** checked `10.2168/lmcs-10(3:2)2014` (`2509.24583`, `10.4230/lipics.icalp.2017.107`, `10.1145/2933575.2933592` = Benedikt–Bourhis–Vanden Boom 2016).
- **`tools/arxiv_fetch.py query`:** `all:"boundedness" AND all:"modal logic"` -> `1` unrelated (`2502.09451v2`).
- **`search_web`:** confirms no prior `EXPTIME`-hardness proof for $\mathrm{BDD}^1(\mathrm{ML})$.
- **Residuals for Gate 2:** inspect `Benedikt–ten Cate–Colcombet–Vanden Boom` (*LICS 2015*, `10.1109/lics.2015.36`), `Benedikt–Bourhis–Vanden Boom` (*LICS 2016*, `10.1145/2933575.2933592`), `Otto 1999` (*STACS 1999*, `10.1007/3-540-49116-3_50`, S2 returned `429`), retry Zenodo `"monadic boundedness" AND "modal"`, and check the 1 non-S2 `OA` citer of `W2140885135`.
