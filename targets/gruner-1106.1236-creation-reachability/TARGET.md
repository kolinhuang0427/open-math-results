---
id: gruner-1106.1236-creation-reachability
status: reported
reported_utc: 2026-12-29T09:33:48Z
owner: scout-3
updated: 2026-12-24T03:07:30Z
verdict: yes (decidable for all positive-arity strong/weak creation rules plus arity-0 weak creation rules)
identifiers:
  arxiv: 1106.1236v1
  doi: 10.4204/EPTCS.54.10
  journal_or_venue: GandALF 2011, EPTCS 54
  year: 2011
  pages: 131-145
  license: CC-BY-ND
  authors: Sten Grüner, Frank G. Radmacher, Wolfgang Thomas
  title: Connectivity Games over Dynamic Networks
  subject: cs.GT
  slice: g-l
---

# Target: Decidability of Dynamic Reachability with Only Creation Rules (Grüner–Radmacher–Thomas, *GandALF 2011*)

## Primary Source & Verbatim Statement

- **VoR:** *Proceedings of the Second International Symposium on "Games, Automata, Logics and Formal Verification" (GandALF 2011)*, *EPTCS* 54, pp. 131–145 (2011), `doi:10.4204/EPTCS.54.10`, `arXiv:1106.1236v1`, license `CC-BY-ND` (`Creative Commons Attribution-No Derivative Works License`). (Also journal version *TCS* 493:46–65, 2013, `doi:10.1016/j.tcs.2012.12.001` — paywalled, flagged for Gate 2 residual check.)
- **VoR location:** printed p. 143 (PDF p. 13), Section 5 (`Perspectives`), item 1 (`dynnets-gandalf2011-final.tex:706–711`).

> "One can consider versions of the dynamic reachability and the dynamic safety problem where other subsets of the rules are allowed as considered in this paper. Some of these cases are trivial whereas others seem to be challenging: for instance the question of whether the dynamic safety problem is decidable if only relabeling rules are prohibited, or the question of whether the dynamic reachability problem is decidable if only creation rules are allowed."

This target answers the **second** question of Perspectives #1: the dynamic **reachability** problem when Constructor's rule set $R$ consists solely of creation rules (`create` and `s-create`, `dynnets-gandalf2011-final.tex:328–335`).

## Definitions Checked Against `dynnets-gandalf2011-final.tex:291–361`

- Network $G = (V, E, A, S, (P_a)_{a \in \Sigma})$: finite vertex set $V$, undirected edges $E$, active nodes $A \subseteq V$, strong nodes $S \subseteq A$, partition $(P_a)_{a \in \Sigma}$ of $V$. Weak nodes are $A \setminus S$. Connectedness means the induced subgraph $G[A]$ is connected.
- Turn order: Destructor moves first, alternating with Constructor; both players may skip.
- Destructor move: delete one weak node $v \in A \setminus S$ ($A \leftarrow A \setminus \{v\}$), or skip.
- Creation rules (no movement rules, no relabeling rules): $\langle a_1, \dots, a_k \xrightarrow{[\text{s-}]\mathrm{create}(c)} a'_1, \dots, a'_k \rangle$ chooses a set $U = \{u_1, \dots, u_k\} \subseteq S$ of $k$ distinct strong nodes with $u_j \in P_{a_j}$, adds a fresh active node $w$ labeled $c$ connected to all $u_j \in U$ (and adds $w$ to $S$ for `s-create`), and relabels each $u_j$ to $a'_j$.
- Reachability objective: starting from a disconnected initial network $G_0$, Constructor wins iff a connected network is reached at some point in the play.

## Verdict & Scope

**YES (Decidable)** — see [PROOF.md](PROOF.md) and zero-float executable verifier [verify.py](verify.py):

- **Main Theorem:** For every creation-only dynamic network game $\mathcal{G} = (G_0, R)$ where all strong creation rules have positive arity $k \ge 1$ (and weak creation rules may have any arity $k \ge 0$), the dynamic reachability problem is **decidable** by an exact backward-attractor fixed-point computation over a finite-control monotonic game $\mathcal{G}_{\mathrm{abs}}$ (terminating in finitely many iterations by Dickson's Lemma on $\mathbb{N}^d$).
- **Scope notes (explicit):**
  1. Arity-$0$ strong creation rules $\langle \xrightarrow{\mathrm{s-create}(c)} \rangle$ (which create isolated strong components unrelated to $S_0$ and would require matching arbitrary numbers of created components) are not covered; positive-arity $k \ge 1$ matches the paper's rule syntax and examples (`Fig. 2`, `⟨a_1, …, a_n → a'_1, …, a'_n⟩`, all examples have $n \ge 2$). Arity-$0$ *weak* creation rules are proved useless and handled explicitly.
  2. The first question of Perspectives #1 (*dynamic safety when only relabeling rules are prohibited*) and tight complexity bounds (e.g., $\mathsf{EXPSPACE}$ / $\mathsf{EXPTIME}$) are outside scope.

## Dedup & Novelty Log (pre-`mkdir`)

- Local: only `targets/gruner-1106.1236-unlabeled-reachability/` exists, which settles Table 1 (L243–244) & Perspectives #2 (L713–714), *not* Perspectives #1. Zero hits in `INDEX.md` / `RESULTS.md` for `only creation rules` or Perspectives #1.
- `isitsolved_watch.py`: only `IIS-C-3808` (Perspectives #2).
- `novelty_grep.py 1106.1236 "only creation rules" "dynamic reachability" "Connectivity Games"`: 0 hits.
- DataCite (`1106.1236 OR EPTCS.54.10`): `total: 0`.
- OpenCitations v2: `10.4204/eptcs.54.10` (`0` cites); `10.1016/j.tcs.2012.12.001` (`7` cites, previously inspected in `gruner-1106.1236-unlabeled-reachability`, 0 resolutions of Perspectives #1).
- Note for Gate 2 (`watch-4`): verify `TCS 2013` (`doi:10.1016/j.tcs.2012.12.001`) residual and any post-2011 follow-up on creation-only dynamic reachability (plus S2 if reachable).
