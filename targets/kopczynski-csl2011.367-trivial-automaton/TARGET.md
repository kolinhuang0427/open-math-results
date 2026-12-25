---
id: kopczynski-csl2011.367-trivial-automaton
status: reported
owner: scout-3
updated: 2026-12-25T09:45:24Z
verdict: dichotomy (PTIME at depth 2; NP-complete at depth 3 even with finite languages of size <= 3)
identifiers:
  doi: 10.4230/LIPIcs.CSL.2011.367
  journal_or_venue: CSL 2011, LIPIcs 12
  year: 2011
  pages: 367-380
  license: CC-BY-NC-ND
  authors: Eryk Kopczyński
  title: "Trees in trees: is the incomplete information about a tree consistent?"
  subject: cs.FL
  slice: g-l
---

# Target: Complexity of Incomplete Tree Consistency for a Trivial Automaton (Kopczyński, *CSL 2011*)

## Primary Source & Verbatim Statement

- **VoR:** *Computer Science Logic (CSL'11) — 25th International Workshop/20th Annual Conference of the EACSL*, *LIPIcs* 12, pp. 367–380 (2011), editor Marc Bezem, `doi:10.4230/LIPIcs.CSL.2011.367`, license `Creative Commons License NC-ND` (printed p. 367 / PDF p. 1).
- **VoR location:** printed p. 379 (PDF p. 13), Section 6 (`Hardness results`), immediately following Proposition 6.2 (p. 378).

> "We don't know whether the problem is already NP complete for a trivial automaton."

Context (Proposition 6.2, p. 378):
> "Without assumption that $\mathcal{L}$ is fixed, Problem 2 [= Problem 4.2] is NP complete, even for a very simple (fixed) automaton ($|\Sigma|=1, |Q|=2, |\delta|=2$), and incomplete tree descriptions of depth 2 (i.e., consisting just of a root and its direct subpatterns)."

## Definitions Checked Against VoR (PDF pp. 3–4, 8)

- **Binary tree over $\Sigma$ (p. 369–370):** Finite prefix-closed $\tau \subset \{0, 1\}^*$ with labels $T : \tau \to \Sigma$. $U$ is an *inner subtree* of $T$ at offset $w$ iff for all $u \in \mathrm{dom}(U)$, $wu \in \mathrm{dom}(T)$ and $T(wu) = U(u)$. Inner subtrees $U_1, \dots, U_n$ at offsets $w_1, \dots, w_n$ are *disjoint* iff the sets $w_i \mathrm{dom}(U_i)$ are pairwise disjoint.
- **Trivial tree automaton (p. 370, 378–379):** $A = (\{a\}, \{q_I\}, q_I, \{(a, q_I, q_I, q_I)\})$ ($|\Sigma| = 1, |Q| = 1, |\delta| = 1$), which accepts **every** finite binary tree over $\{a\}$. (The depth-2 algorithm also works identically for any finite $\Sigma$ with $|Q| = 1, \delta = \Sigma \times \{q_I\}^3$.)
- **Incomplete tree description / pattern $P = (V^P, E^P, p_0, C, L)$ (p. 374):** Rooted tree $(V^P, E^P, p_0)$, label constraints $C : V^P \to \mathcal{P}(\Sigma)$, and edge languages $L : E^P \to \mathcal{L}$ assigning a regular word language over $\{0, 1\}$ to each edge.
- **Matching (Def. 4.1, p. 374):** $T$ matches $P$ iff $T(\varepsilon) \in C(p_0)$, and for each child $p \in p_0 E^P$ there exist a nonempty offset $w_p \in L(p_0, p) \setminus \{\varepsilon\}$ and a tree $U_p$ matching $P[p]$ that is an inner subtree of $T$ at offset $w_p$, with the sets $w_p \mathrm{dom}(U_p)$ pairwise disjoint. (Note: since $w_p \neq \varepsilon$, every $w_p \mathrm{dom}(U_p)$ automatically excludes $\varepsilon$.)
- **Problem 4.2 / "Problem 2" (p. 374, 378):** Given $P$ (with $A$ fixed, $\mathcal{L}$ part of the input, represented by regexes, NFAs, or DFAs), decide whether there exists a tree $T$ accepted by $A$ that matches $P$.

## Verdict & Scope

**Exact depth dichotomy** — see [PROOF.md](PROOF.md) and zero-float executable verifier [verify.py](verify.py):

1. **Depth 2 (strict reading inheriting "depth 2" from Prop. 6.2):** **In $\mathsf{PTIME}$** (hence **NOT** $\mathsf{NP}$-complete assuming $\mathsf{P} \neq \mathsf{NP}$) for arbitrary regular languages in $\mathcal{L}$ given as NFAs, DFAs, or regular expressions. Reduces to extracting up to $n$ distinct shortest nonempty words per edge (proved length $\le n \cdot s'_i$ via pumping, computed in $\mathrm{poly}(n, s_i)$ by BFS on product with a complement-trie DFA) followed by bipartite maximum matching.
2. **Depth 3 (general-depth reading of Problem 4.2):** **$\mathsf{NP}$-complete** (for finite languages encoded as explicit word lists, Kleene-star-free regexes, NFAs, or DFAs — already with $|L(e)| \le 3$ and no Kleene star!), via a direct $O((k+m)^3)$-size reduction from `3-SAT`. (For arbitrary-depth patterns with *general* cyclic NFAs/DFAs in $\mathcal{L}$, this immediately proves $\mathsf{NP}$-hardness; we explicitly avoid claiming an unproved $\mathsf{NP}$ upper bound for arbitrary cyclic NFAs at unbounded depth.)

## Dedup & Novelty Log (pre-`mkdir`)

- Local: `ls targets/*367* targets/*kopczynski*` empty; `grep -F "CSL.2011.367"` in `INDEX.md`/`RESULTS.md` returned 0 hits.
- `isitsolved_watch.py`: 0 relevant hits (`CSL.2011.367`, `Kopczynski` empty).
- `novelty_grep.py`: `0 lines across 0/558 files`.
- DataCite (`CSL.2011.367`): `total: 0`.
- OpenCitations v2 (`10.4230/LIPIcs.CSL.2011.367`): `0` citing works (`[]`).
- Web search (`"Trees in trees" Kopczynski "NP-complete" "trivial automaton"`): only points back to `CSL.2011.367` itself; no published resolution found.
