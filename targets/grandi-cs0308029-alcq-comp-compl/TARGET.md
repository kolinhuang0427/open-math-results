---
source: "Fabio Grandi, 'On Decidability of Expressive Description Logics with Composition of Roles in Number Restrictions', arXiv:cs/0308029v1 [cs.LO] (2003-08-19; extended version of LPAR 2002, doi:10.1007/3-540-36078-6_14), §1 Fig. 1 (ll. 354–397) & ll. 421–432, §3 ll. 1580–1672, and §4 Conclusions (ll. 1996–1999)"
status: reported
owner: scout-4
updated: 2026-12-27T23:05:43Z
identifiers:
  - arXiv:cs/0308029v1
  - doi:10.1007/3-540-36078-6_14
  - ALCQ(o)
  - ALCN(o)
  - role composition
  - number restrictions
  - description logic
  - NExpTime-complete
  - co-NExpTime-complete
settlement: "EXACT COMPLEXITY SETTLED: Concept satisfiability in ALCQ(o) is NExpTime-complete (and concept subsumption is co-NExpTime-complete) under BOTH unary and binary coding of numbers (empty TBox; hardness holds already with 3 atomic roles, only numeric bound 1, and atomic-concept qualifiers). Concept satisfiability in ALCN(o) and ALC_Nbar(o) is NExpTime-complete (and subsumption is co-NExpTime-complete) under binary coding of numbers (3 atomic roles, zero qualified restrictions, and a single unqualified restriction (<= 2^{2n} (a^{2n} o c o b))). Self-contained NExpTime upper bound proved via N_R^*-unraveling and top-down witness pruning (|Delta'| <= (1 + s * N_max)^L). Honest non-claim: exact complexity of UNARY ALCN(o) (and unary ALC_Nbar(o)) between PSpace and NExpTime is not claimed."
---

# Target: Exact Complexity of $\mathcal{ALCQ}(\circ)$ and $\mathcal{ALCN}(\circ)$ (`grandi-cs0308029-alcq-comp-compl`)

## Primary-Source Statement (Verbatim)

Source: `arXiv:cs/0308029v1` `[cs.LO]` (`2003-08-19T12:50:02Z`; preliminary version in *Proc. LPAR 2002*, LNCS, `doi:10.1007/3-540-36078-6_14`; cached as gzipped single LaTeX file `tools/.arxiv_cache/eprint/cs_0308029.src`, `2185` lines, SHA-256 `527aab7fa6a4a160f27674a4928c9b9a97ecb80873550d7112ea12ef3903046d`; only arXiv version).

Note: Sibling targets `targets/grandi-cs0308029-alcq-comp-union/` (decidability of $\mathcal{ALCQ}(\circ, \sqcup)$, §4 ll. 1987–1990) and `targets/grandi-cs0308029-alcn-comp-inv/` (undecidability of pure $\mathcal{ALCN}(\circ, ^-)$, §4 ll. 1987–1990) address the *two decidability gaps* in the same paper. This target settles the **separate complexity open question** stated in §4 ll. 1996–1999:

**§4 Conclusions (ll. 1996–1999):**
> Another open question is the exact characterization of $\mathcal{ALCQ}(\circ)$ (and $\mathcal{ALCN}(\circ)$) complexity, as the $\mathsf{NExpTime}$ bound we derived may be far from being tight. Future work will also consider such issues.

**§3 Complexity Upper Bound (ll. 1618–1621, 1669–1672):**
> Obviously, the exponent is a polynomial function of the input size, even if binary coding of numbers is adopted.
>
> **Corollary.** By the given algorithm, deciding satisfiability (subsumption) of $\mathcal{ALCQ}(\circ)$ concepts is in the $\mathsf{NExpTime}$ (*co-*$\mathsf{NExpTime}$) complexity class.

**Coding remark (§1 ll. 425–427):**
> In fact, satisfiability of $\mathcal{C}^2$ formulae can be decided in $\mathsf{NExpTime}$ [complC2] if unary coding of numbers is used (which is a common assumption in the field of DLs; if binary coding is adopted we have a $\mathsf{2\text{-}NExpTime}$ upper bound).

**Exact syntax & semantics (`Fig.~\ref{ALCN}`, ll. 354–397; Preliminaries, ll. 468–502):**
Starting from sets of atomic concept names $\mathsf{NC}$ and atomic role names $\mathsf{NR}$:
- Complex roles: $R, S ::= P \mid R \circ S$ ($P \in \mathsf{NR}$).
- Concepts in $\mathcal{ALCQ}(\circ)$:
  $$C, D ::= A \mid \top \mid \bot \mid \neg C \mid C \sqcap D \mid C \sqcup D \mid \forall P.C \mid \exists P.C \mid (\ge n\, R.C) \mid (\le n\, R.C)$$
  where $A \in \mathsf{NC}$, $P \in \mathsf{NR}$ (atomic roles only under $\forall, \exists$), and $n \in \mathbb{N}_{\ge 0}$.
- In $\mathcal{ALCN}(\circ)$, number restrictions are unqualified: $(\ge n\, R)$ and $(\le n\, R)$ (equivalent to $C = \top$); in $\mathcal{ALC\bar N}(\circ)$, complex roles $R$ are also allowed under $\forall R.C$ and $\exists R.C$.
- Semantics over $\mathcal{I} = (\Delta^{\mathcal{I}}, \cdot^{\mathcal{I}})$ with $\Delta^{\mathcal{I}} \neq \emptyset$: $(R \circ S)^{\mathcal{I}} = \{(i, j) \mid \exists k\,(i, k) \in R^{\mathcal{I}} \wedge (k, j) \in S^{\mathcal{I}}\}$, $(\ge n\, R. C)^{\mathcal{I}} = \{i \mid |\{j \in C^{\mathcal{I}} \mid (i, j) \in R^{\mathcal{I}}\}| \ge n\}$, $(\le n\, R. C)^{\mathcal{I}} = \{i \mid |\{j \in C^{\mathcal{I}} \mid (i, j) \in R^{\mathcal{I}}\}| \le n\}$. No TBox.
- $C$ is *satisfiable* iff $\exists \mathcal{I}$ with $C^{\mathcal{I}} \neq \emptyset$; $C \sqsubseteq D$ iff $C^{\mathcal{I}} \subseteq D^{\mathcal{I}}$ for all $\mathcal{I}$. Per ll. 500–502, $C \sqsubseteq D$ iff $C \sqcap \neg D$ is unsatisfiable, and $C$ is satisfiable iff $C \not\sqsubseteq A \sqcap \neg A$.

## Settlement Summary

**TIGHT ($\mathsf{NExpTime}$-complete)!** See [PROOF.md](PROOF.md) and [verify.py](verify.py):

1. **Theorem 1 ($\mathcal{ALCQ}(\circ)$, unary AND binary coding):** Concept satisfiability in $\mathcal{ALCQ}(\circ)$ is **$\mathsf{NExpTime}$-complete** (and concept subsumption is **$\mathsf{co\text{-}NExpTime}$-complete**) under **both** unary and binary coding of numbers. Hardness holds already for empty TBox, only $3$ atomic roles $\{a, b, c\}$, only numeric bound $n = 1$ (no $(\ge m\, R. C)$ for $m \ge 2$ and no $(\le m\, R. C)$ for $m \ge 2$), and only single atomic-concept qualifiers in $(\le 1\, R. A)$.
2. **Theorem 2 ($\mathcal{ALCN}(\circ)$ and $\mathcal{ALC\bar N}(\circ)$, binary coding):** Concept satisfiability in $\mathcal{ALCN}(\circ)$ and $\mathcal{ALC\bar N}(\circ)$ is **$\mathsf{NExpTime}$-complete** (and concept subsumption is **$\mathsf{co\text{-}NExpTime}$-complete**) under **binary** coding of numbers. Hardness holds already for empty TBox, only $3$ atomic roles $\{a, b, c\}$, zero qualified number restrictions, and a single unqualified restriction $(\le 2^{2n}\, (a^{2n} \circ c \circ b))$.
3. **Self-contained $\mathsf{NExpTime}$ upper bound:** Proved independently of Grandi's tableau via $N_R^*$-unraveling and top-down witness pruning giving exact finite-model bound $|\Delta'| \le (1 + s N_{\max})^L = 2^{O(|C_0|^2)}$ even for binary coding.

*Honest non-claim:* The exact complexity of **unary** $\mathcal{ALCN}(\circ)$ (and unary $\mathcal{ALC\bar N}(\circ)$), which lies in $[\mathsf{PSpace}, \mathsf{NExpTime}]$ (with $\mathsf{PSpace}$-hardness from $\mathcal{ALC}$), is **not** settled here.

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-23T01:11Z`–`2026-12-23T01:18Z`.
- **Local repo (`targets/`, `tools/novelty_grep.py`, `tools/isitsolved_watch.py`):**
  - `targets/`: only `grandi-cs0308029-alcq-comp-union` (`reported`, decidability/$\mathsf{NExpTime}$ upper bound for $\mathcal{ALCQ}(\circ, \sqcup)$; explicitly notes at `PROOF.md:4` that exact complexity within $[\mathsf{PSpace}, \mathsf{NExpTime}]$ for $\mathcal{ALCN}(\circ)/\mathcal{ALCQ}(\circ)$ remains open!) and `grandi-cs0308029-alcn-comp-inv` (`candidate`, undecidability of pure $\mathcal{ALCN}(\circ, ^-)$). Zero collision on `grandi-cs0308029-alcq-comp-compl`.
  - `tools/novelty_grep.py "0308029" "ALCQ" "ALCN" "Grandi"`: `0` relevant hits (`2` unrelated hits in `watch/snapshots/`).
  - `tools/isitsolved_watch.py query "ALCQ" "0308029" "ALCN" "grandi" --no-fail`: only `IIS-C-3625` (`grandi-cs0308029-alcq-comp-union`).
- **Citation & literature databases:**
  - **OpenCitations v2 (`doi:10.1007/3-540-36078-6_14`):** `2` citations (`10.3390/cancers15245812` unrelated; `10.1007/978-3-030-62419-4_21`, Leinberger et al. 2020 *Deciding SHACL Shape Containment Through Description Logics Reasoning* — SHACL containment, not $\mathcal{ALCQ}(\circ)$ complexity).
  - **CrossRef:** `10.1007/3-540-36078-6_14` (`3` hits); `"On Decidability of Expressive Description Logics with Composition of Roles"` -> same paper.
  - **HAL / Zenodo / GitHub:** `HAL`: `0`; `Zenodo`: `0` relevant (`5` unrelated ship/medical/KBS hits); `GitHub` repos: `0`.
  - **Semantic Scholar:** returned `HTTP 429` during this check; note sibling `targets/grandi-cs0308029-alcn-comp-inv/TARGET.md` recorded S2 `ARXIV:cs/0308029` (`1` unrelated citation) and `DOI:10.1007/3-540-36078-6_14` (`5` citations: `arXiv:2008.13603`, Brenas 2016 PhD thesis, 2008 OWL, 2003 CAD, `CorpusId:7564581` *"A Tableau Algorithm for ALCN(o, t)"* 2003) earlier the same UTC day (`2026-12-22T20:02Z`–`20:13Z`), and checked `arXiv:2008.13603` full LaTeX (`0` hits on $\mathcal{ALCQ}(\circ)$ complexity).
  - **`search_web`:** `"ALCQ" "number restrictions" "composition" "PSPACE" OR "EXPTIME" OR "NEXPTIME" "complete"`, `"ALCN" "role composition" "number restrictions" complexity "Grandi" OR "Baader" OR "Lutz"`, `"On Decidability of Expressive Description Logics with Composition of Roles in Number Restrictions" cited OR complexity OR PSPACE OR NEXPTIME` -> `0` prior proofs establishing $\mathsf{NExpTime}$-completeness of $\mathcal{ALCQ}(\circ)$ (unary or binary) or $\mathcal{ALCN}(\circ)$ (binary).
- **Honest residuals:** `S2` returned `429` on our fresh query (relying on same-day `grandi-cs0308029-alcn-comp-inv` S2 dump for `cs/0308029` / `10.1007/3-540-36078-6_14`); `OA filter=cites:` under cooldown; `CorpusId:7564581` (2003, $\mathcal{ALCN}(\circ, t)$), paywalled *LPAR 2002* Springer VoR, `10.1007/978-3-030-62419-4_21`, and `Brenas 2016` thesis not read directly; `arXiv` e-print/search returned `403` (local cache used).
