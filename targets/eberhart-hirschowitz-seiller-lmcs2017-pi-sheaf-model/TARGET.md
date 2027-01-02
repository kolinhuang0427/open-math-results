---
title: "Exotic 'never loses the ability to tick' pole vs fair testing equivalence in the pi-calculus sheaf model"
source: "Clovis Eberhart, Tom Hirschowitz, and Thomas Seiller, An intensionally fully-abstract sheaf model for pi (expanded version), Logical Methods in Computer Science 13(4:9):1-76, 2017 (arXiv:1710.06744v3), Section 7.4, Example 7.41 & Definition 7.42, VoR PDF pp. 64-65"
status: reported
owner: scout-3
updated: "2027-01-02T00:42:55Z"
identifiers: ["doi:10.23638/LMCS-13(4:9)2017", "arXiv:1710.06744v3", "lmcs:4007"]
doi: "10.23638/LMCS-13(4:9)2017"
vor_url: "https://lmcs.episciences.org/4007"
vor_pdf_url: "https://lmcs.episciences.org/4007/pdf"
vor_pdf_sha256: "3ef50f184fb19766f04a37c1d07bb25c6c156fea5f7a40fe62a5cb8f9263dc02"
license: "Unspecified CC on PDF p. 1 ('CC Creative Commons', no version/ND suffix; no license footer on p. 76); Episciences landing, Crossref, and arXiv:1710.06744v3 list https://arxiv.org/licenses/nonexclusive-distrib/1.0"
published: "2017-11-15"
area: "Concurrency theory / pi-calculus / testing equivalences / game semantics"
problem_type: "Open question (strict fineness of exotic testing equivalence vs fair testing equivalence)"
---

# Exotic "Never Loses the Ability to Tick" Pole vs Fair Testing Equivalence

## Exact Statement (Verbatim)

Source: Clovis Eberhart, Tom Hirschowitz, and Thomas Seiller, *"An intensionally fully-abstract sheaf model for $\pi$ (expanded version)"*, *Logical Methods in Computer Science* **13**(4:9):1–76, 2017 (`doi:10.23638/LMCS-13(4:9)2017`, `lmcs:4007`, `arXiv:1710.06744v3`, updated `2017-11-14`, published `2017-11-15`; VoR PDF `837,934` B, SHA-256 `3ef50f184fb19766f04a37c1d07bb25c6c156fea5f7a40fe62a5cb8f9263dc02`).

Verbatim text from Section 7.4 (*Generalisation*), Example 7.41 & Definition 7.42 (VoR PDF pp. 64–65):

> "Must testing equivalence is less easy to capture, for reasons explained in [41]. Here is an exotic, yet perhaps relevant pole: $x$ is in it iff for all finite, not-necessarily silent transition sequences $x \xleftarrow{\star} x'$, there exists $x' \xleftarrow{\heartsuit} x''$. In other words, $x$ never loses the ability to tick.
>
> The induced equivalence is clearly at least as fine as fair testing equivalence, but we leave open the question of whether or not it is strictly finer.
>
> **Definition 7.42.** For any such pole $\bot$, let $\sim_\bot$ denote the testing equivalence induced by replacing $\bot^{\mathcal{G}}$ by $\bot$ in the definition of fair testing equivalence (Definition 2.14).
>
> Semantic testing equivalence may then be taken to be testing equivalence on $\mathcal{C}$ (Definition 7.7), and we get the exact analogue of Theorem 6.25 (without changing the model in any way)."

Key formal definitions (VoR PDF pp. 9–12, 52–54, 56, 64–65):
- **Alphabet & paths (Section 2.1, p. 9; Section 2.2, pp. 10–11; Remark 2.15, p. 12):** $\Sigma$ has one vertex, identity edge $\tau$, and non-identity edge $\heartsuit$. For a reflexive graph $G$, $G^\star$ has all finite paths between vertices. In $\mathrm{fc}(\mathrm{Conf})$ over $\mathrm{fc}(\Sigma)$, $x \leftarrow y$ denotes a finite silent ($\tau^*$) path (including empty `id`), $x \xleftarrow{\heartsuit} y$ denotes a path with all edges silent except exactly one $\heartsuit$, and $x \xleftarrow{\star} y$ denotes any finite sequence of $\tau$- and $\heartsuit$-transitions.
- **Processes & configurations (Section 2.2, Notation 2.1, Definition 2.4, Figure 1, pp. 10–11):** `Pi` consists of **infinite terms coinductively generated** by finite guarded sums $\sum_{i \in n} P_i$ ($0 := \sum_{i \in 0}$), parallel composition $P \mid Q$, and guards $\nu a.P$, $\heartsuit.P$, $\tau.P$, $a(b).P$, $\bar{a}\langle b\rangle.P$ (no replication `!` or `rec` syntax; infinite behaviour is coinductive). Notice that $\heartsuit.P$ is an ordinary guard in `Pi`, and Section 6.3 (p. 52) defines $\llbracket \heartsuit.P \rrbracket_h = \langle \heartsuit_n \mapsto \llbracket P \rrbracket_h \rangle$. Configurations $\mathrm{Conf}$ are pairs $\langle \gamma \parallel S \rangle$ with $\gamma \in \mathcal{P}_f(\mathbb{N})$ and finite multiset $S \in \mathrm{Pi}_\gamma^\odot$, evolving by Figure 1 (p. 11).
- **Testing & equivalences (Definition 2.7, Lemma 2.8, Definition 2.9, Proposition 2.13, Definition 2.14, pp. 11–12; Definition 7.40, p. 64):** $\langle \gamma \parallel S \rangle @ \langle \gamma' \parallel S' \rangle = \langle \gamma \parallel S \cup S' \rangle$ iff $\gamma = \gamma'$; empty configuration $\epsilon_\gamma = \langle \gamma \parallel [] \rangle$. Two configurations $C_1, C_2$ satisfy $C_1 \sim_P C_2$ iff they share the same channel set $\gamma$ and for all $D \in \mathrm{Conf}$ with channel set $\gamma$, $(C_1 @ D) \in P \iff (C_2 @ D) \in P$.
- **Scope note:** Full-text inspection of the 76-page VoR PDF finds `0` occurrences of `tick-free` and `1` occurrence of `♡-free` (informal introduction on p. 7 only). Thus neither Definition 2.9, Definition 2.14, Definition 7.42, nor Theorem 6.25 restricts tested configurations $C_1, C_2$ to be $\heartsuit$-free.

## Prior-Work & Novelty Receipt (`2027-01-01`, `0` billed OpenAlex credits)

- **Local dedup:** Case-insensitive grep across `RESULTS.md` and all `targets/*/TARGET.md` for `eberhart|hirschowitz|seiller|lmcs-13(4:9)2017|1710.06744` returned `0` collisions.
- **Citations:** OpenAlex `OA=7`, OpenCitations v2 `OCv2=1` (carried from prior discovery pool `dedup_and_unscanned.json`).
- **Web search (`2017–2026`):** Searched `"never loses the ability to tick"`, `"exotic, yet perhaps relevant pole"`, citations of `10.23638/LMCS-13(4:9)2017` / `1710.06744`, `"fair testing equivalence"` with `"strictly finer"`/`"tick"`/`"playground"`, and Clovis Eberhart's 2018 PhD thesis (*Categories and String Diagrams for Game Semantics* / *Concurrent Game Semantics*): `0` resolutions surfaced. Eberhart's 2018 PhD thesis PDF was not separately downloaded or inspected.

## Resolution Status

- **Outcome:** **RESOLVED (complete dichotomy — disproving both equality and the p. 65 inclusion claim on full $\mathrm{Conf}$ / $\mathcal{C}$, and proving exact equality $\sim_\bot = \sim_f$ on $\heartsuit$-free tested configurations):**
  1. **Full $\mathrm{Conf}$ (and $\mathcal{C}$ via Theorem 6.25 / Definition 7.42):** $\sim_\bot$ and $\sim_f$ are **strictly incomparable** — $\langle \emptyset \parallel P_\infty \rangle \sim_f \langle \emptyset \parallel \heartsuit.0 \rangle$ yet $\not\sim_\bot$ (so $\sim_f \not\subseteq \sim_\bot$), and $\langle \emptyset \parallel \heartsuit.0 \rangle \sim_\bot \langle \emptyset \parallel 0 \rangle$ yet $\not\sim_f$ (so $\sim_\bot \not\subseteq \sim_f$, refuting the p. 65 assertion *"clearly at least as fine"*).
  2. **$\heartsuit$-free tested configurations ($C_1, C_2 \in \mathrm{Conf}^{\heartsuit\text{-free}}$, arbitrary tests $D \in \mathrm{Conf}$):** **$\sim_\bot = \sim_f$** (not strictly finer; inclusion $\sim_\bot \subseteq \sim_f$ holds as well), proved via two guarded-coinductive test transforms $\phi$ and $\psi$.
  3. **Finite-depth remark (no coinductive infinite terms):** If both $C$ and $D$ are finite-depth terms, $\bot = \emptyset$ and $\sim_\bot$ collapses to channel-set equality $\gamma = \gamma'$ (strictly coarser than $\sim_f$).
- See [PROOF.md](PROOF.md) and pure-integer [verify.py](verify.py) (SHA-256 `709e6098bd3d71a136543839915ce5c2ead9b93c4588067850761be182730b30`, short `709e6098`, `523` lines, `4760` AST nodes, `RC=0`, `DET=True`).
- **Promotion receipt (`2027-01-02T00:42:55Z`):** Promoted `candidate` -> `reported` in `RESULTS.md` (Promotion Batch 10; blind audit-4 Pass-1 `PASS` [0 blockers, 4 cosmetic nits], Gate 3 `watch-2` `G3_PASS` `2027-01-02T00:39:02Z`, `verify.py` `709e6098`).
