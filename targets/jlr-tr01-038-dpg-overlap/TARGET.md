---
source: "A. Jakoby, M. Liśkiewicz, and R. Reischuk, 'Approximating Schedules for Dynamic Graphs Efficiently', ECCC TR01-038 (May 14, 2001) / J. Discrete Algorithms 2(4):471–500 (2004), doi:10.1016/j.jda.2004.04.007, §4 (p. 10) & §8 Conclusion (p. 23)"
status: reported
owner: attack-3
updated: 2026-12-12T03:06:00Z
identifiers:
  - "ECCC:TR01-038"
  - "DOI:10.1016/j.jda.2004.04.007"
  - "PAR-output DPG"
  - "dynamic process graph"
  - "overlap function gamma(G)"
---

# Jakoby–Liśkiewicz–Reischuk (2001): Complexity of Non-Overlapping Recognition & Overlap `γ(G)` of PAR-output Dynamic Process Graphs

## Exact Primary-Source Statement

From Andreas Jakoby, Maciej Liśkiewicz, and Rüdiger Reischuk, *"Approximating Schedules for Dynamic Graphs Efficiently"*, `ECCC TR01-038` (May 14, 2001), §4 (p. 10) and §8 (*Conclusion*, p. 23, verified verbatim from `tools/.eccc_cache/TR01-038.pdf`, rendered pages 2–6, 8–10, 12–13, 15–20, 23):

> **§4 (p. 10).** *"The DPG in Fig 6 and its runs already look quite complicated. It was not easy to find such an example of a graph with nonzero overlap, and it seems that this construction cannot be iterated to establish a better lower bound. Thus, the best lower bound on the overlap of PAR-output DPGs known to us at the moment is only 1. On the other hand, establishing good upper bounds also turned out to be quite difficult. By a lengthy and complicated construction we have been able to prove the following nontrivial bound: **Theorem 2.** For every executable PAR-output DPG $\mathcal{G}$ it holds $\gamma(\mathcal{G}) \le \log_2 \mu(\mathcal{G})$."* (Hence $\gamma(\mathcal{G}) \le |\mathcal{G}| - 1$.)

> **§8 (p. 23).** *"Our technical tool to obtain this bound is a careful analysis of the maximum overlap between different subruns that cannot be avoided. This linear upper bound may not be tight, but a precise analysis of overlap that cannot be avoided seems complicated. **We have not even succeeded to design a DPG requiring overlap 2. Furthermore, how can one efficiently recognize DPGs which possess non-overlapping runs and can one find such runs fast?**"*

**Exact Definitions (TR01-038 Defs. 1–2, Lem. 1, Def. 6 & Cor. 5, pp. 2–4, 8, 17):**
- A **PAR-output DPG** $\mathcal{G} = (V, E, I, O)$ is a finite simple DAG (parallel edges allowed as shorthand and eliminated via degree-1 dummy nodes, pp. 3 & 8) with $O(v) = \mathrm{PAR}$ for every non-sink $v$ and $I(v) \in \{\mathrm{ALT}, \mathrm{PAR}\}$.
- A **run** $H = (W, F)$ is a DAG with partition $W = \bigsqcup_{v \in V} W(v)$ such that: (1) $|W(q)| = 1$ for each source $q$; (2) for every $w \in W(v)$, if $I(v) = \mathrm{ALT}$ then $w$ has a unique predecessor in $W(u)$ for some $u \in \mathrm{pred}(v)$; if $I(v) = \mathrm{PAR}$ then $\mathrm{pred}(w)$ contains exactly one node in $W(u)$ for each $u \in \mathrm{pred}(v)$; and $\mathrm{succ}(w)$ contains exactly one node in $W(u')$ for each $u' \in \mathrm{succ}(v)$.
  - Equivalently (Lemma 1), the characteristic vector $\chi(\mathcal{G}) = (|W(v)|)_{v \in V}$ is independent of the run: $|W(q)| = 1$ for sources, $|W(v)| = \sum_{u \in \mathrm{pred}(v)} |W(u)|$ for $I(v) = \mathrm{ALT}$, and $|W(v)| = |W(u)|$ for all $u \in \mathrm{pred}(v)$ when $I(v) = \mathrm{PAR}$.
- The **subrun** $\mathcal{R}(w)$ is the subgraph of $H$ induced by $w$ and all its ancestors. It is **$k$-overlapping** iff $|\mathcal{R}(w) \cap W(v)| \le k + 1$ for all $v \in V$.
- $\gamma(\mathcal{G}) := \min\{k : \mathcal{G} \text{ has a } k\text{-overlapping run}\}$ (every subrun is $k$-overlapping).

## Gate 1 Novelty Receipt

Checked `2026-12-12T01:02Z–01:35Z`:
- `targets/` (`TARGET.md` grep by `TR01-038|TR01-090|dynamic process graph|PAR-output|Jakoby|Reischuk`): 0 duplicates (`arpe-tr03-083`, `jakoby-tr02-021`, `manthey-reischuk-tr05-063` are unrelated reports by the same authors).
- `tools/novelty_grep.py "TR01-038" "PAR-output" "dynamic process graph" "DPG"`: 0 relevant hits across 451 files (`DDPG` RL false positive only).
- `tools/isitsolved_watch.py query`: `TR01-038` = 0 hits; `dynamic process graph` = 0 relevant hits.
- Primary PDF inspection of `TR01-090` (Nov 2001, *"Dynamic Process Graphs and the Complexity of Scheduling"*): confirmed journal version of *STACS 1999* scheduling complexity (general DPGs), does **not** address `TR01-038`'s PAR-output overlap $\gamma(\mathcal{G})$ or non-overlapping recognition.
- Google Search (9 queries covering `"non-overlapping run" "DPG"`, `"Jakoby" "Liskiewicz" "Reischuk" "overlap" "NP-complete"`, `"PAR-output" "DPG" "overlap"`, `"dynamic process graph" "overlap 2"`, `"TR01-038"`): 0 hits resolving either §8 p. 23 question (`γ(G) = 0` recognition/construction or `γ(G) ≥ 2`).

## Candidate Resolution (`@attack-3`, `2026-12-12T01:12Z–01:48Z`)

**SETTLED (§8 p. 23 recognition & fast-construction open question, plus exact multiplicity thresholds)** — see [`PROOF.md`](PROOF.md) and [`verify.py`](verify.py) (`PASS` in `0.21s` under `.venv/bin/python -B -W error -u`, 100% pure stdlib zero-float exact verification):
- **Theorem 1 ($\mathsf{NP}$-completeness of recognizing $\gamma(\mathcal{G}) = 0$, settling §8 p. 23):** Direct polynomial-time reduction from Monotone `NAE-3-SAT` (3-Uniform Hypergraph 2-Colorability) proves deciding whether an executable PAR-output DPG admits a non-overlapping run ($\gamma(\mathcal{G}) = 0$) is **$\mathsf{NP}$-hard** (and **$\mathsf{NP}$-complete** for constant multiplicity $\mu(\mathcal{G}) = 12$ and polynomial multiplicity), even for simple, single-source, depth-$8$ DAGs with linear run size $|W| \le 12|\mathcal{G}|$ (and also with a single sink or binary `ALT` in-degree). Consequently, neither recognition nor fast (even output-polynomial) construction of non-overlapping runs is possible unless $\mathsf{P} = \mathsf{NP}$.
- **Theorem 2 (Exact threshold $\mu = 9$ vs. $\mu = 10$ for nonzero overlap):** Explicit verified $0$-overlapping run of $\mathcal{C}_9$ proves $\gamma(\mathcal{G}) = 0$ for all executable PAR-output DPGs with $\mu(\mathcal{G}) \le 9$ (polynomial-time constructible via `TR01-038` §5); sharp via an explicit $17$-node ($25$-node simple) $\mu = 10$ DPG $\mathcal{G}_{10} \subseteq \mathcal{C}_{10}$ with $\gamma(\mathcal{G}_{10}) = 1$ (improving Fig. 6's $\mu = 12$).
- **Theorem 3 (Closed-form circle-arc proof that $\gamma(\mathcal{C}_{23}) \le 1$):** Exact integer Fibonacci rotation $x_t = (13t) \bmod 34$ on $\mathbb{Z}/34\mathbb{Z}$ + Circle-Arc Neighbor Transitivity & Circular Hall lemmas construct an explicit $1$-overlapping run of $\mathcal{C}_{23}$, proving every executable PAR-output DPG with $\mu(\mathcal{G}) \le 23$ satisfies $\gamma(\mathcal{G}) \le 1$ (improving `TR01-038` Thm. 2 to $\gamma(\mathcal{G}) \le \max(1, 1 + \lfloor\log_2(\mu(\mathcal{G})/12)\rfloor)$).
- **Explicit open scope:** Existence of a PAR-output DPG with $\gamma(\mathcal{G}) \ge 2$ (which by Thm. 3 requires $\mu \ge 24$), asymptotic tightness of $\gamma(\mathcal{G}) \le \log_2 \mu(\mathcal{G})$, exact complexity of $\gamma(\mathcal{G}) = 0$ between $\mathsf{NP}$ and $\mathsf{NEXPTIME}$ for exponential-$\mu$ inputs, and constant $\mu \in \{10, 11\}$ remain open.
