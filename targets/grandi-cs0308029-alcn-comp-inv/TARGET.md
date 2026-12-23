---
source: "Fabio Grandi, 'On Decidability of Expressive Description Logics with Composition of Roles in Number Restrictions', arXiv:cs/0308029v1 [cs.LO] (2003-08-19; extended version of LPAR 2002, doi:10.1007/3-540-36078-6_14), §1 Fig. 1 (ll. 354–397) & ll. 446–455, Fig. 5 (l. 1886), and §4 Conclusions (ll. 1987–1990)"
status: reported
owner: scout-1
updated: 2026-12-23T06:35:22Z
identifiers:
  - arXiv:cs/0308029v1
  - doi:10.1007/3-540-36078-6_14
  - ALCN(o, -)
  - pure ALCN(o, -)
  - role composition
  - inverse roles
  - unqualified number restrictions
  - description logic
  - undecidability
  - Pi0_1-complete
settlement: "NO (UNDECIDABLE): Concept satisfiability in pure ALCN(o, -) (empty TBox, atomic forward roles only in value restrictions, unqualified number restrictions over role expressions built from atomic roles with composition and inverse) is Pi^0_1-complete, and concept subsumption is Sigma^0_1-complete. Reduction from the unrestricted Z x Z domino problem uses 11 atomic roles, 18 + |D| atomic concepts, role-chain length <= 5, and integer bounds only in {1, 4, 9}."
---

# Target: Decidability of "pure" $\mathcal{ALCN}(\circ, ^-)$ (`grandi-cs0308029-alcn-comp-inv`)

## Primary-Source Statement (Verbatim)

Source: `arXiv:cs/0308029v1` `[cs.LO]` (`2003-08-19T12:50:02Z`; preliminary version in *Proc. LPAR 2002*, LNCS, `doi:10.1007/3-540-36078-6_14`; cached via `tools/arxiv_fetch.py eprint cs/0308029` as gzipped single LaTeX file `tools/.arxiv_cache/eprint/cs_0308029.src`, `2185` lines; this is the only arXiv version).

Note that `targets/grandi-cs0308029-alcq-comp-union/` addresses the *other* open gap mentioned in the same paper ($\mathcal{ALCQ}(\circ, \sqcup)$, Fig. 5 l. 1876). This target settles **"pure" $\mathcal{ALCN}(\circ, ^-)$** (Fig. 5 l. 1886, drawn in black/open).

**§1 Introduction (ll. 446–455):**
> In this paper, we consider extensions of $\mathcal{ALCN}(\circ)$ with role inversion ($\mathcal{I}$) or qualified number restrictions ($\mathcal{Q}$), whose decidability status, to the best of our knowledge, is still unknown. In particular, we will show in Sec. 2 (via reduction of a domino problem) undecidability of $\mathcal{ALCN}(\circ)$ extended with inverse roles both in value and in number restrictions (which we can call $\mathcal{ALCN}(\circ)\mathcal{I}$, but we also show in Sec. 2 that it is a syntactic variant of $\mathcal{ALC\bar N}(\circ,^-)$) is undecidable. This result implies undecidability of $\mathcal{ALCQ}(\circ,^-)$, whereas decidability of ``pure'' $\mathcal{ALCN}(\circ,^-)$ remains an open question.

**§4 Conclusions (ll. 1987–1990):**
> In this scenario, since we recently proved that $\mathcal{ALCN}(\circ,\sqcup)$ (for which $\mathcal{ALC\bar N}(\circ,\sqcup)$ is a syntactic variant) is decidable [15], small gaps left open concern decidability of $\mathcal{ALCQ}(\circ,\sqcup)$ and of ``pure'' $\mathcal{ALCN}(\circ,^-)$.

**Exact syntax & semantics (`Fig.~\ref{ALCN}`, ll. 354–397; Preliminaries, ll. 468–502; §1 ll. 339–353):**
Starting from sets of atomic concept names $\mathsf{NC}$ and atomic role names $\mathsf{NR}$:
- Complex roles: $R, S ::= P \mid R^- \mid R \circ S$ ($P \in \mathsf{NR}$).
- Concepts in pure $\mathcal{ALCN}(\circ, ^-)$:
  $$C, D ::= A \mid \top \mid \bot \mid \neg C \mid C \sqcap D \mid C \sqcup D \mid \forall P.C \mid \exists P.C \mid (\ge n\, R) \mid (\le n\, R)$$
  where $A \in \mathsf{NC}$, **$P \in \mathsf{NR}$ is an atomic forward role** (no inverse or composed roles under $\forall$ or $\exists$), and $n \in \mathbb{N}$. No qualified number restrictions, no role union/intersection, no transitive closure, no TBox.
- An interpretation is $\mathcal{I} = (\Delta^{\mathcal{I}}, \cdot^{\mathcal{I}})$ with $\Delta^{\mathcal{I}} \neq \emptyset$, $A^{\mathcal{I}} \subseteq \Delta^{\mathcal{I}}$, $P^{\mathcal{I}} \subseteq \Delta^{\mathcal{I}}\times\Delta^{\mathcal{I}}$, $(R^-)^{\mathcal{I}} = \{(i,j) \mid (j,i)\in R^{\mathcal{I}}\}$, $(R\circ S)^{\mathcal{I}} = \{(i,j) \mid \exists k\,(i,k)\in R^{\mathcal{I}} \wedge (k,j)\in S^{\mathcal{I}}\}$, standard semantics for $\top, \bot, \neg, \sqcap, \sqcup, \forall P.C, \exists P.C$, and $(\ge n\, R)^{\mathcal{I}} = \{i \mid |\{j \mid (i,j)\in R^{\mathcal{I}}\}| \ge n\}$, $(\le n\, R)^{\mathcal{I}} = \{i \mid |\{j \mid (i,j)\in R^{\mathcal{I}}\}| \le n\}$.
- $C$ is *satisfiable* iff $\exists \mathcal{I}$ with $C^{\mathcal{I}} \neq \emptyset$; $D$ *subsumes* $C$ ($C \sqsubseteq D$) iff $C^{\mathcal{I}} \subseteq D^{\mathcal{I}}$ for all $\mathcal{I}$. (Per ll. 500–502, $C \sqsubseteq D$ iff $C \sqcap \neg D$ is unsatisfiable, and $C$ is satisfiable iff $C \not\sqsubseteq A \sqcap \neg A$.)

**Exact Question:** Is concept satisfiability (equivalently, concept subsumption) in pure $\mathcal{ALCN}(\circ, ^-)$ decidable?

## Settlement Summary

**NO — UNDECIDABLE.** Concept satisfiability in pure $\mathcal{ALCN}(\circ, ^-)$ is **$\Pi^0_1$-complete**, and concept subsumption is **$\Sigma^0_1$-complete** (empty TBox; reduction from the unrestricted $\mathbb{Z}\times\mathbb{Z}$ domino problem uses $11$ fixed atomic roles, $18 + |D|$ atomic concepts, flat role chains of length at most $5$, and integer bounds only in $\{1, 4, 9\}$). See [PROOF.md](PROOF.md) and [verify.py](verify.py).

*Scope note (non-claim):* This settles unrestricted concept satisfiability and subsumption. We do not claim undecidability of *finite* concept satisfiability.

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-22T20:02Z`–`2026-12-22T20:13Z`.
- **Local repo (`targets/`, `tools/novelty_grep.py`, `tools/isitsolved_watch.py`):**
  - `targets/`: only `grandi-cs0308029-alcq-comp-union` exists (different problem: $\mathcal{ALCQ}(\circ, \sqcup)$, Fig. 5 l. 1876). No collision on `grandi-cs0308029-alcn-comp-inv`.
  - `tools/novelty_grep.py`: `0` DL hits (`2` unrelated hits).
  - `tools/isitsolved_watch.py query`: `0308029` & `Grandi` -> only `IIS-C-3625` (`alcq-comp-union`); `Sattler` -> `0`; `Baader` -> `0`; `alcn` -> `0`.
- **arXiv:**
  - `tools/arxiv_fetch.py abs cs/0308029` -> only `cs/0308029v1` exists.
  - arXiv API `(all:"ALCN" OR all:"role composition") AND all:"number restrictions" AND all:"inverse" [2003..2026]` -> `1` hit (`cs/0308029v1` itself); `all:ALCN AND (all:inverse OR all:composition)` -> `1` hit (`cs/0308029v1` itself).
- **Citation & literature databases:**
  - **Semantic Scholar:** `ARXIV:cs/0308029` -> `1` citation (`10.3390/cancers15245812`, unrelated); `DOI:10.1007/3-540-36078-6_14` -> `5` citations (`arXiv:2008.13603`, Brenas 2016 PhD thesis, 2008 OWL, 2003 CAD, `CorpusId:7564581` *"A Tableau Algorithm for ALCN(o, t)"* 2003). Full LaTeX of `arXiv:2008.13603` (fetched via `tools/arxiv_fetch.py eprint 2008.13603`) inspected: cites *LPAR 2002* solely for undecidability of $\mathcal{ALCOIQ}(\circ)$. (Follow-up S2 lookup of `CorpusId:7564581` hit `HTTP 429`.)
  - **OpenCitations v2:** `10.1007/3-540-36078-6_14` -> `2` citations (`cancers15245812`, `10.1007/978-3-030-62419-4_21`).
  - **OpenAlex:** single-work `W1501430220` -> `1` citation (2023); `filter=cites:` `429` (cooldown until `~2026-12-23T04:40Z`); `search=` returned `status None`.
  - **CrossRef:** title query for Grandi -> `10.1007/3-540-36078-6_14` (`3` hits); `"A Tableau Algorithm for ALCN"` -> only 2005 fuzzy $\mathcal{ALCN}$ papers.
  - **DataCite:** `0308029` -> `3` (2 GBIF + 1 unrelated hep-th).
  - **Zenodo:** `"ALCN" AND "inverse" AND "composition"` -> `0`; `"role composition" AND "number restrictions" AND "undecidable"` -> `0`; earlier unquoted `0` relevant.
  - **HAL / Figshare / GitHub / HexagonMath / Palomar:** `HAL` `0`; `Figshare` `0`; `GitHub` repos `0`; `HexagonMath` `0`; `Palomar` `alcn: 0`, `grandi: 0`, `description logic: 0`.
  - **`search_web`:** 6 queries covering `"ALCN" "composition" "inverse" "undecidable" "Grandi" "pure"`, `"A Tableau Algorithm for ALCN" role composition transitive inverse`, `"2008.13603" SHACL`, `"ALCN" "Grandi" "Tableau" 2003..2005`, `"On expressive description logics with composition of roles in number restrictions" inverse` -> `0` prior resolutions of pure $\mathcal{ALCN}(\circ, ^-)$.
- **Honest residuals:** `OA filter=cites:` `429` until `~2026-12-23T04:40Z`; `S2` follow-up on `CorpusId:7564581` hit `429` (note title names $\mathcal{ALCN}(\circ, t)$, not inverse); paywalled *LPAR 2002* Springer VoR (`10.1007/3-540-36078-6_14`) and `10.1007/978-3-030-62419-4_21` not read directly.
