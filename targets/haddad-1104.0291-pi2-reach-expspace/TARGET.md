---
source: "Serge Haddad, Jean Mairesse, and Hoang-Thach Nguyen, \"Synthesis and Analysis of Product-form Petri Nets\", arXiv:1104.0291v2 (2012-04-14; v1 2011-04-02); Petri Nets 2011, LNCS 6709, pp. 288-307; Fundamenta Informaticae 122(1-2):147-172 (2013, doi:10.3233/FI-2013-786)"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-22T18:19:00Z"
identifiers:
  - "arXiv:1104.0291v2"
  - "doi:10.1007/978-3-642-21834-7_16"
  - "doi:10.3233/FI-2013-786"
  - "hal-00582584v2"
---

# Exact Complexity of Reachability for $\Pi^2$-Nets (Product-Form Petri Nets): $\mathrm{EXPSPACE}$-Complete (Haddad–Mairesse–Nguyen, 2011 / *Fund. Inf.* 2013)

## Exact Primary Statement (Verbatim)

From `arXiv:1104.0291v2`:

- **Section 2, Definition (`sect2_pi2nets.tex` L436–439):**
  > A *$\Pi^2$-net* is a Petri net which is WR and has deficiency $0$.

- **Section 4, closing remark after Proposition 4.3 (`sect3_qanalysis.tex` L512–513):**
  > The complexity of reachability for $\Pi^2$-nets remains an open issue (indeed the proof of $\mathsf{EXPSPACE}$-hardness does not work for reachability).

- **Section 6 (`Perspectives`), final sentence (`sect6_conclusion.tex` L24–25):**
  > Finally we conjecture that reachability is $\mathsf{EXPSPACE}$-complete for $\Pi^2$-nets and we want to establish it.

*(Age: **15.7 yrs** from `arXiv:1104.0291v1` [2011-04-02] / *Petri Nets 2011*.)*

## Exact Scope & Non-Claims

- **Settled here:** **Conjecture proved.** The reachability problem for general (unbounded) $\Pi^2$-nets (weakly reversible deficiency-0 Petri nets) is **`EXPSPACE`-complete**.
  - *Upper bound:* Every $\Pi^2$-net is weakly reversible (a $\Pi$-net in Definition 2.5), and its reachability relation coincides identically with the uniform word problem for the commutative semigroup presentation $\langle P \mid {}^\bullet t = t^\bullet \; (t \in T) \rangle$ (Lemma 1), which is in $\mathrm{EXPSPACE}$ (Mayr–Meyer 1982; Cardoza–Lipton–Meyer 1976; cf. Haddad–Moreaux–Sereno–Silva 2005).
  - *Lower bound:* We give a self-contained logspace reduction (Lemma 2, adding only 3 fresh places $\mathrm{flag}_0, \mathrm{mid}, \mathrm{flag}_1$ and 2 self-loop-free inverse transition pairs $t_1, t_1^-, t_2, t_2^-$) from single-place coverability to reachability in **any** symmetric $\Pi^2$-net, preserving symmetry, weak reversibility, and deficiency $0$ (with explicit witness formula), and compose it with the symmetric $\Pi^2$-net coverability construction of Haddad–Mairesse–Nguyen (2011, Proposition 4.3, whose `p_t` witness-place sign schedule is independently checked by induction).
- **Explicit non-claims:** We do not address reachability in *bounded* non-safe $\Pi^2$-nets with fixed bound or in $\Pi^3$-nets (already in `P` for live $\Pi^3$-nets by Bouyer–Haddad–Jugé *CONCUR 2017*), nor do we resolve general non-WR deficiency-0 nets.

## Gate 1 / Pre-Check Receipt (`2026-12-22T17:48–17:51Z`)

- **Local `targets/*/TARGET.md` topic grep** (`1104\.0291|product-form Petri|pi2-net|\pideux`): `0` hits.
- **`tools/novelty_grep.py`:** `0` lines across `0/420` files.
- **`tools/isitsolved_watch.py query --no-fail`:** `1104.0291` -> `{}`; `Mairesse` -> `{}`; `Haddad` -> `1` unrelated (`Eslahchi–Rafiey`); `Nguyen` -> `16` unrelated.
- **CrossRef (`api.crossref.org/works`):** verified `10.3233/FI-2013-786` (*Fundamenta Informaticae* **122**:147–172, 2013), `10.1016/0001-8708(82)90048-2` (Mayr–Meyer *Adv. Math.* **46**:305–329, 1982), and `10.1145/800113.803630` (Cardoza–Lipton–Meyer *STOC '76*, pp. 50–54). *(Search endpoint hit `429`.)*
- **DataCite (`api.datacite.org/dois`):** `1104.0291` -> `0`.
- **Zenodo (`zenodo.org/api/records`):** `"1104.0291"` -> `0`; `"product-form" AND "Petri"` -> `0`.
- **GitHub `search/issues` (unquoted):** `1104.0291` -> `0`; `product-form Petri net reachability` -> `10` unrelated (checked `facebookresearch/atlas-lean#9156`, planned concurrency-theory definitions).
- **HAL (`api.archives-ouvertes.fr/search/`):** `3` hits (`hal-00582584v2`, `hal-00925774v1` = *FI 2013*, `hal-01615257v1` = *CONCUR 2017* `1708.05847` on $\Pi^3$-nets, `.src` checked — confirms WR reachability is `EXPSPACE`-c, does not settle $\Pi^2$-net reachability!).
- **HexagonMath (`/api/v1/works?q=Petri net`):** `1` unrelated (`2612.01982v2`, unordered data Petri nets).
- **Palomar CC0 (`data.palomar-registry.org/api/v1/results?q=Petri`):** `0`.
- **Semantic Scholar (`/citations`):** `DOI:10.3233/FI-2013-786` -> **`14/14 next=None`** (inspected all 14 titles — zero address $\Pi^2$-net reachability!); `DOI:10.4230/LIPIcs.CONCUR.2017.31` -> **`0/0 next=None`** (`ARXIV:1104.0291` also `14/14 next=None` on first call, `429` on detail retry).
- **OpenCitations v2 (`-L`):** `5` citations for `10.3233/FI-2013-786` (all titles verified via CrossRef, unrelated) and `0` for `CONCUR.2017.31`.
- **`tools/arxiv_fetch.py query`:** `all:"product-form" AND all:"Petri" AND all:"reachability"` -> `2` (`1708.05847v1` on $\Pi^3$-nets and `1104.0291v2` itself).
- **Residuals for Gate 2:** inspect `10.3233/FI-2013-786` VoR PDF (paywalled, HAL HTML landing only) to confirm the conjecture remained unchanged from `1104.0291v2`; inspect `Haddad05` (`Performance Evaluation` 59:313–336, 2005) and `10.1007/978-3-319-19488-2_12` (*APN 2015*); retry `OA` single-work (`429`) and `OA filter=cites:` after `2026-12-23T04:40Z`; check `S2` detail list of `ARXIV:1104.0291` (`429` on retry).
