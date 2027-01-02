---
status: reported
owner: scout-1
updated: 2027-01-02T02:17:56Z
source: "Edouard Bonnet and Florian Sikora, The Graph Motif Problem Parameterized by the Structure of the Input Graph, IPEC 2015, LIPIcs 43:319-330 (arXiv:1503.05110v3)"
identifiers:
  - doi:10.4230/LIPIcs.IPEC.2015.319
  - arXiv:1503.05110v3
  - LIPIcs:43:319-330
doi: 10.4230/LIPIcs.IPEC.2015.319
vor_url: https://drops.dagstuhl.de/storage/00lipics/lipics-vol043-ipec2015/LIPIcs.IPEC.2015.319/LIPIcs.IPEC.2015.319.pdf
vor_pdf_sha256: 1f7e50924609167394e239da66f53b9bd236dfb4f63be24b04e25aa75f97543a
license: CC-BY 3.0
---

# Bonnet–Sikora (IPEC 2015) — Parameterized Complexity of `Graph Motif` by Maximum Independent Set Size and Cluster Editing Kernelization

## Source & License

- **Paper:** Édouard Bonnet and Florian Sikora, *The Graph Motif Problem Parameterized by the Structure of the Input Graph*, in *10th International Symposium on Parameterized and Exact Computation (IPEC 2015)*, LIPIcs **43**, pp. 319–330, 2015 (**11.8 yrs** old).
- **Preprint / Journal version:** `arXiv:1503.05110v3` (accepted manuscript for *Discrete Applied Mathematics* **231** (2017), pp. 78–94, `doi:10.1016/j.dam.2016.11.016`).
- **VoR PDF:** `578,777` bytes, SHA-256 `1f7e50924609167394e239da66f53b9bd236dfb4f63be24b04e25aa75f97543a`.
- **License:** `CC-BY` (verified on VoR PDF p. 1 footer; LIPIcs 2015 default `CC-BY 3.0`).

## Verbatim Open Problem (*IPEC 2015* VoR §5 *Conclusion and open problems*, p. 329)

> Figure 1 sums up the parameterized complexity landscape of Graph Motif with respect to structural parameters. For parameter maximum independent set the complexity status of Graph Motif remains unknown. Even when the problem is in FPT, polynomial kernels tend to be unlikely; be it for the natural parameter even on comb graphs or for the vertex cover number or the distance to clique. Is it the case for parameter cluster editing number?

*(Note: `arXiv:1503.05110v3` §5 p. 21 adds citation `[2]` after "comb graphs", `(Theorem 11)` after "distance to clique", and prints "Is it also the case" in the final sentence.)*

## Resolution Status (Q2 only; Q1 remains open)

- **Status:** Candidate solution for **Q2** (**YES** — no polynomial compression / kernel for `Colorful Graph Motif` parameterized by cluster editing number $\mathrm{ce}(G)$ unless $\mathrm{NP} \subseteq \mathsf{coNP}/\mathrm{poly}$, via BJK14 OR-cross-composition from `X3C` with exact $\mathrm{ce}(G) = 2\lceil\log_2 t\rceil + q\binom{3q}{3}$). **Q1** (parameter $\alpha(G)$) remains open.
- **Proof:** [PROOF.md](PROOF.md)
- **Verifier:** [verify.py](verify.py) (SHA-256 prefix `ad29bf91`, `3918` AST nodes, `540` lines, single exact `//` at `L109`, `RC=0`).
