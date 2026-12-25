---
id: abbas-dmtcs345-max-np-complete
source: "Nesrine Abbas, Joseph Culberson, and Lorna Stewart, 'Recognizing Maximal Unfrozen Graphs with respect to Independent Sets is CO-NP-complete', Discrete Mathematics & Theoretical Computer Science (DMTCS) Vol. 7, 2005, pp. 141–154 (doi:10.46298/dmtcs.345), Section 5 (p. 151)"
status: reported
owner: scout-2
updated: "2026-12-25T14:21:00Z"
identifiers:
  doi: "10.46298/dmtcs.345"
  hal: "hal-00959035v1"
vor_url: "https://dmtcs.episciences.org/345/pdf"
license: "Diamond OA (DMTCS / Episciences / HAL open-access distribution license, https://about.hal.science/hal-authorisation-v1; © 2005 Discrete Mathematics and Theoretical Computer Science, Nancy, France)"
verdict: YES
---

# Target: Existence of an $\mathbf{NP}$-Complete Monotone Graph Property $P$ with $\mathrm{MAX}(P)$ $\mathbf{NP}$-Complete

- **Paper:** Nesrine Abbas, Joseph Culberson, and Lorna Stewart, *"Recognizing Maximal Unfrozen Graphs with respect to Independent Sets is CO-NP-complete"*, *Discrete Mathematics & Theoretical Computer Science* (**DMTCS**), Vol. **7**, 2005, pp. 141–154 (`doi:10.46298/dmtcs.345`; `hal-00959035v1`; received Sep. 2004, revised Jun. 2005, accepted Jun. 2005; published 2005; diamond-OA final journal with no paywalled journal extension).
- **Outcome:** **YES (PROVED)** — explicitly exhibited by the non-trivial, isomorphism-closed, edge-deletion-monotone graph property
  $$P_0 := \{G = (V, E) : G \text{ is simple, } 3\text{-colorable, and } |E| \le 2|V|\}.$$
  Both $P_0$ and $\mathrm{MAX}(P_0)$ are **$\mathbf{NP}$-complete** (with a completely self-contained polynomial-time padding reduction from general `3-COLORABILITY`, and an $O(|V|^2)$ deterministic characterization of $\mathrm{MAX}(P_0)$ whenever $|E| < 2|V|$). See [PROOF.md](PROOF.md) and [verify.py](verify.py).

## Verbatim Problem Statement (*DMTCS* Vol. 7, 2005, Section 5, p. 151 / PDF p. 11)

> *"We have shown that `NOT-MAX(U(k-SET))` is NP-complete, or equivalently that `MAX(U(k-SET))` is CO-NP-complete. It seems a slightly curious twist that we start with an NP-complete property and on considering the maximal version we obtain a problem in CO-NP-complete. We ask, is there an NP-complete property $P$ such that $\mathrm{MAX}(P)$ is NP-complete?"*

## Verbatim Supporting Definitions (*DMTCS* Vol. 7, 2005, Section 1, p. 141 / PDF p. 1)

> *"Any subset $P$ of the set of all graphs $\Omega$ is said to be a property of graphs, and a graph $G \in P$ is said to have the property. A property is said to be a monotone property (with respect to deletion of edges) if whenever $G \subseteq G'$ are two graphs on the same vertex set and $G'$ has the property, then so does $G$."*
>
> *"Given a non-trivial monotone property $P$, a graph $G$ is maximal with respect to $P$, written $G \in \mathrm{MAX}(P)$, if $G \in P$ but with the addition of any new edge $e$, $G + e \notin P$."*

*(Section 2, p. 143 specifies simple undirected graphs $G = (V, E)$ without loops or multiple edges, and Section 1, p. 141 footnote specifies that $\emptyset$ and $\Omega$ are the trivial properties.)*

## Novelty & Literature Check (`2026-12-25`)

- **Prior literature check:** No earlier matching entry was found for `dmtcs.345` or Culberson's `MAX(P)` question in the literature or public registries.
- **OpenAlex (`W1539135222`, `cited_by_count=1`):** sole citer is Yi Cao, Joseph C. Culberson, and Lorna Stewart, *"DP-Complete Problems Derived from Extremal NP-Complete Properties"*, *MFCS 2009* (*LNCS* **5734**, `doi:10.1007/978-3-642-03816-7_18`), which proves $\mathbf{DP}$-completeness for extremal colorability with restricted degree (`MAX(3-coloring and maximum degree = 4)`) and extremal unfrozen non-implicant (addressing the p. 142 $\mathbf{DP}$-completeness question, **not** the p. 151 $\mathbf{NP}$-completeness question).
- **CrossRef (`10.46298/dmtcs.345`):** `0` citations. **OpenCitations v2 (`doi:10.46298/dmtcs.345`):** `0` citations. **Semantic Scholar (`DOI:10.46298/dmtcs.345`):** `1` citation (the same *MFCS 2009* paper).
- **DataCite (`10.46298/dmtcs.345`):** `0` records. **Zenodo (`"maximal unfrozen"`):** `0` records. **GitHub issues (`dmtcs.345`):** `4` unrelated records (metadata/series/unrelated survey).
- **Web search:** no prior paper answering whether there exists an $\mathbf{NP}$-complete monotone graph property $P$ such that $\mathrm{MAX}(P)$ is $\mathbf{NP}$-complete.

## Scope and Non-Claims

- **Settled:** Answers the verbatim question of Abbas, Culberson, and Stewart (*DMTCS* **7**, 2005, Section 5, p. 151) in the **affirmative**: $P_0 = \{G : G \text{ is simple, } 3\text{-colorable, and } |E(G)| \le 2|V(G)|\}$ is a non-trivial, isomorphism-closed, edge-deletion-monotone graph property (matching Section 1, p. 141 verbatim) such that both $P_0$ and $\mathrm{MAX}(P_0)$ are $\mathbf{NP}$-complete.
- **Not claimed:** The property $P_0$ is monotone with respect to edge deletion (as defined in Section 1, p. 141) but is **not** vertex-hereditary (deleting an isolated vertex from a graph with $|E| = 2|V|$ violates $|E'| \le 2|V'|$) and is not of the unfrozen form $U(Q)$ for another property $Q$. Whether there exists a **vertex-hereditary** (induced-subgraph-closed) or **unfrozen** $U(Q)$ $\mathbf{NP}$-complete property $P$ with $\mathrm{MAX}(P)$ $\mathbf{NP}$-complete is not addressed here. We also do not address the separate $\mathbf{DP}$-completeness question (p. 142, studied by Cao–Culberson–Stewart *MFCS 2009*) or the broad open-ended classification question at the end of Section 5 (p. 151). This is an internally audited written proof with finite exact verification in [verify.py](verify.py), not external peer review and not formalized in Lean 4.
