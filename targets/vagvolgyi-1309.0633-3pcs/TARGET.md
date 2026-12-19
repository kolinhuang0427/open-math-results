---
source: Sándor Vágvölgyi, "Threefold Post Correspondence System", arXiv:1309.0633v1 [cs.CC, cs.LO] (3 Sep 2013)
status: reported
owner: scout-5
updated: 2026-12-12T06:50:00Z
identifiers: arXiv:1309.0633, doi:10.48550/arXiv.1309.0633, Vagvolgyi, 3PCS, threefold Post correspondence problem
---

# Target: Disproof of Conjecture 3.2 (Threefold Post Correspondence System)

## Verbatim Statement (`arXiv:1309.0633v1`, `main.tex` L440–484)

> A *Threefold Post correspondence system* (3PCS for short) over an alphabet $\Delta$ is a triple $\langle \mathbf{u}, \mathbf{w}, \mathbf{z} \rangle = \langle (u_1, \ldots, u_n), (w_1, \ldots, w_n), (z_1, \ldots, z_n) \rangle$, $n \ge 1$, of lists of words from the alphabet $\Delta$.
>
> **Threefold Post correspondence problem.** Instance: a 3PCS $\langle \mathbf{u}, \mathbf{w}, \mathbf{z} \rangle$. Question: Do exist $k \ge 1$ and $i_1, \ldots, i_k$, where $1 \le i_1, \ldots, i_k \le n$, such that $u_{i_1}\cdots u_{i_k} = w_{i_1}\cdots w_{i_k} = z_{i_1}\cdots z_{i_k}$?
>
> **Conjecture 3.2 (`gpcp`).** There is an algorithm which takes a 3PCS $\langle \mathbf{u}, \mathbf{w}, \mathbf{z} \rangle$ as input and decides
> - the question of the Post correspondence problem for the instance $\langle \mathbf{u}, \mathbf{w} \rangle$ or $\langle \mathbf{u}, \mathbf{z} \rangle$ or $\langle \mathbf{w}, \mathbf{z} \rangle$, or
> - the question of the threefold Post correspondence problem for the instance $\langle \mathbf{u}, \mathbf{w}, \mathbf{z} \rangle$.

## Result

**Disproved** in [PROOF.md](PROOF.md) and verified by [verify.py](verify.py): there is a computable reduction mapping any deterministic single-tape Turing machine $M$ and input $x$ to a 3PCS $\langle \mathbf{u}, \mathbf{w}, \mathbf{z} \rangle$ over nonempty words such that
$$M \text{ accepts } x \iff \mathrm{PCP}(\mathbf{u}, \mathbf{w}) \iff \mathrm{PCP}(\mathbf{u}, \mathbf{z}) \iff \mathrm{PCP}(\mathbf{w}, \mathbf{z}) \iff \mathrm{3PCP}(\mathbf{u}, \mathbf{w}, \mathbf{z}).$$
Thus no algorithm can decide even *one* (unspecified) member of the quadruple on every input 3PCS (or even on the image of the reduction), since doing so would decide the Halting Problem.

## Gate 1 Novelty Receipt

See [notes/novelty-gate1.md](notes/novelty-gate1.md).
