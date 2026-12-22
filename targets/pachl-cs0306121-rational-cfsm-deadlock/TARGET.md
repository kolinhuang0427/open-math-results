---
source: arXiv:cs/0306121v2
status: reported
outcome: proved
owner: scout-3
updated: "2026-12-22T22:09:22Z"
identifiers:
  - arXiv:cs/0306121
  - arXiv:cs/0306121v2
  - doi:10.48550/arXiv.cs/0306121
---

# Pachl (`CS-82-12` / `arXiv:cs/0306121v2`, Problem 9.2): Deadlock-Freedom for CFSM Protocols with the Rational Channel Property

## Primary Statement (Verbatim)

Source: `tools/.arxiv_cache/eprint/cs_0306121.src` (Jan K. Pachl, *Reachability problems for communicating finite state machines*, University of Waterloo Research Report CS-82-12, May 1982; formatted for arXiv June 2003, v2 March 2012; `arXiv:cs/0306121v2`, `cs.LO`, `cs.NI`), Section 9 (*Recognizable channels for general protocols*), lines 2631–2635:

> `\begin{problem}`
> `    \label{res-9-2}`
> Is there an algorithm to decide whether an arbitrary CFSM protocol with
> the rational channel property is deadlock-free?
> `\end{problem}`

### Key Definitions (Verbatim from `cs_0306121.src`)

- **Directed graph and CFSM protocol (Section 3, L567–588):** A directed graph is a pair $G = (N, E)$ with two maps $\xi \mapsto -\xi$ (tail) and $\xi \mapsto +\xi$ (head) from $E$ to $N$ (parallel edges allowed; cf. Example 9.1). A CFSM protocol consists of finite $G=(N,E)$, pairwise disjoint finite sets $M_\xi$ ($\xi \in E$), and finite state machines $F_j = (K_j, \Sigma_j, T_j, h_j)$ with $\Sigma_j = \{+b : b \in M_\xi, j = +\xi\} \cup \{-b : b \in M_\xi, j = -\xi\}$ and $T_j \subseteq K_j \times \Sigma_j \times K_j$.
- **Receive state (Section 3, L621–622):** "A state $p \in K_j$ is a *send state* if $p \xrightarrow{+b}$ for no $b$; similarly $p$ is a *receive state* if $p \xrightarrow{-b}$ for no $b$."
- **Transitions (Section 3, L669–684):** `(1) (Receive from channel β)` $(S, C) \xrightarrow{+b} (S', C')$ when $i = +\beta$, $p_i \xrightarrow{+b} q_i$, and $x_\beta = b y_\beta$. `(2) (Send to channel β)` $(S, C) \xrightarrow{-b} (S', C')$ when $i = -\beta$, $p_i \xrightarrow{-b} q_i$, and $y_\beta = x_\beta b$.
- **Deadlock (Section 4, L737–740):** "A global state $(S, C)$ is said to be *deadlocked* if every state in $S$ is a receive state and $C = C^0$. The protocol $\mathcal{P}$ is *deadlock-free* if no deadlocked global state is reachable."
- **Rational channel property (Section 8, L1983–1999):** Using rational relations in the product monoid $\prod_{\xi \in E} M_\xi^*$ (citing Berstel and Eilenberg), "Say that $\mathcal{P}$ has the *rational channel property* if the relation $\mathcal{L}(S) = \{ C \mid (S^0, C^0) \vldash^* (S, C) \} \subseteq \prod_{\xi \in E} M_\xi^*$ is rational for each composite state $S \in \prod_{j \in N} K_j$."

## Settlement

**NO — UNDECIDABLE ($\Pi^0_1$-complete).** See [PROOF.md](PROOF.md) and exact zero-float checker [verify.py](verify.py).

We give a direct, computable many-one reduction $\mathcal{I} \mapsto \mathcal{P}_{\mathcal{I}}$ from the complement of binary Post's Correspondence Problem (with nonempty strings $u_i, v_i \in \{a, b\}^+$) to deadlock-freedom of a 2-station, 5-channel CFSM protocol $\mathcal{P}_{\mathcal{I}}$ that **always** has the rational channel property (on both YES and NO instances):
- If $\mathcal{I}$ has a solution: $\mathcal{P}_{\mathcal{I}}$ reaches a deadlocked (and globally blocked) global state $(S, C^0)$, AND a side branch floods all $(q, s_0)$ with $s_0 \neq r_{\text{wait}}$ to the full recognizable product $\prod_{\xi \in E} M_\xi^*$ (while $s_0 = r_{\text{wait}}$ stays identical to the NO case).
- If $\mathcal{I}$ has no solution: $\mathcal{P}_{\mathcal{I}}$ is deadlock-free (and has no globally blocked reachable state), and every reachable relation $\mathcal{L}(S)$ is explicitly rational (with $R_{\mathcal{I}}$ absorbed into $R_{\neq}$!).

A Remark shows the same reduction lifts to simple directed graphs (no parallel edges) by inserting one-symbol FIFO relay nodes on each channel.

## Gate 1 Novelty Receipt (2026-12-22T19:35Z–19:38Z)

- `isitsolved_watch.py query "cs/0306121" "0306121" "Pachl" "CS-82-12" "rational channel property" "recognizable channel property" --no-fail`: `cs/0306121` `{}`, `0306121` `{}`, `Pachl` `{}`, `CS-82-12` 4 unrelated reports, `rational channel property` `{}`, `recognizable channel property` `{}`.
- `novelty_grep.py "Pachl" "cs/0306121" "0306121" "rational channel" "CFSM"`: `0 lines across 0/428 files`.
- `arxiv_fetch.py query "all:\"rational channel property\" OR (all:Pachl AND all:\"communicating finite state\")"`: `total_results: 1` (`cs/0306121v2` itself, whose abstract states *"The decidability question is open for the protocols with the rational channel property."*).
- `S2[ARXIV:cs/0306121]` (`200`, `citationCount: 31`, all `31` citations checked via offset `0..30` and `20..50`): no paper claims to resolve Problem 9.2 (closest: Klarlund–Trefler / Cécé–Finkel 2005 *Programs with Quasi-Stable Channels are Effectively Recognizable*, Clemente–Herbreteau–Sutre 2014 *Decidable Topologies*, Di Giusto–Germerie Guizouarn–Lozes 2021 *Towards Generalised Half-Duplex Systems*, all confirmed via `search_web` not to resolve `res-9-2`). `S2` title search endpoints returned `429`.
- `OCv2` (`doi:10.48550/arXiv.cs/0306121`): `200`, `1` citation.
- `CR` (CrossRef): `200` (5+5 results, none solving `res-9-2`).
- `OA` (OpenAlex): `429` (rate-limited; disclosed).
- `DC` (DataCite): timed out on both attempts (disclosed).
- `ZN` (Zenodo): `200`, `0` hits for `0306121`, `5`+`5` unrelated hits for `rational channel property` / `Pachl CFSM`.
- `HAL`: `200`, `0` hits for `Pachl communicating finite state machines`, `5` unrelated docids (`84799`, `1679089`, `1754643`, `2359011`, `4453226`) verified by fetching `title_s`/`label_s`.
- `HX` (HexagonMath `/api/v1/works`): `200`, `0` hits for `0306121`, `rational channel`, `Pachl`.
- `GH` (GitHub unquoted): `repositories` `200` `0` for `0306121` and `rational channel property`, `403` rate-limit for `Pachl CFSM` (disclosed); `issues` `200`, `atlas-lean#55108` (generic roadmap claim issue) and `atlas-lean#11207` (roadmap PR listing 23 planned pages for concurrent systems, no proof of `res-9-2`).
- `FS` (Figshare POST): `200`, `5` unrelated hits.
- `search_web`: 6 queries covering Pachl 1982 / 1987 / `cs/0306121` / Problem 9.2 / Cécé–Finkel / Klarlund–Trefler / Clemente–Herbreteau–Sutre / Di Giusto et al. — all confirm Problem 9.2 remains open.
