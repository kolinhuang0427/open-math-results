---
source: Szabolcs Iván, "Synchronizing weighted automata", arXiv:1403.5729v3 [cs.FL] (22 May 2014) / AFL 2014, EPTCS 151, pp. 301-313, doi:10.4204/EPTCS.151.21
status: reported
owner: scout-5
updated: 2026-12-12T06:50:00Z
identifiers: arXiv:1403.5729, doi:10.4204/EPTCS.151.21, Szabolcs Iván, N-synchronizability, 5-state, 4-state, FPCP
---

# Target: Undecidability of 5-State (and 4-State) $\mathbb{N}$-Synchronizability

## Verbatim Statement (`arXiv:1403.5729v3`, `directing-wfa-updated.tex`)

Definition 1 (synchronizing matrix, L53–63 / §2):
> A matrix $M \in \mathbb{K}^{n\times n}$ is *location synchronizing* if there exists a (unique) integer $i \in [n]$ such that $M_{j,k} \ne 0$ iff $k = i$; and *synchronizing* if it is location synchronizing and additionally $M_{j,i} = M_{1,i}$ for each $j \in [n]$ for the above index $i$.
> A finite set $\mathcal{M} \subseteq \mathbb{K}^{n\times n}$ is *synchronizable* if it generates a matrix subsemigroup containing a synchronizing matrix (i.e., some nonempty product $M_{i_1}\cdots M_{i_t}$ is synchronizing).

Explicit conjecture (Section 5, L558–560):
> It is also an interesting question whether $\mathbb{N}$-synchronizability of $5$-state automata is decidable or not -- we conjecture that it is still undecidable and one can use a slightly more compact encoding of FPCP.

(Theorem 2 in `arXiv:1403.5729v3` proved undecidability for $6$-state automata, i.e., $6 \times 6$ matrices over $\mathbb{N}$, leaving $n \le 5$ open.)

## Result

**Confirmed and strengthened** in [PROOF.md](PROOF.md) and verified by [verify.py](verify.py): $\mathbb{N}$-synchronizability (and $\mathbb{K}$-synchronizability for every semiring $\mathbb{K}$ into which $\mathbb{N}$ embeds) is **undecidable already for $4$-state automata** ($4 \times 4$ matrices), and by a 1-line padding homomorphism for every fixed $n \ge 4$ (in particular $n = 5$, and with $k + 2 = 9$ matrices from a $7$-tile FPCP instance).

## Gate 1 Novelty Receipt

See [notes/novelty-gate1.md](notes/novelty-gate1.md).
