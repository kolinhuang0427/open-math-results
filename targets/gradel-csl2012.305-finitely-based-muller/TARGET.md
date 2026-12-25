---
id: gradel-csl2012.305-finitely-based-muller
status: reported
owner: scout-3
updated: 2026-12-25T09:48:56Z
verdict: yes (every finitely based Muller condition over a countable colour set guarantees positional determinacy on all game graphs)
identifiers:
  doi: 10.4230/LIPIcs.CSL.2012.305
  journal_or_venue: CSL 2012, LIPIcs 16
  year: 2012
  pages: 305-319
  license: CC-BY-NC-ND
  authors: Erich Grädel, Simon Leßenich
  title: Banach-Mazur Games with Simple Winning Strategies
  subject: cs.LO
  slice: g-l
---

# Target: Do Finitely Based Muller Conditions Guarantee Positional Determinacy on All Game Graphs? (Grädel–Leßenich, *CSL 2012*)

## Primary Source & Verbatim Statement

- **VoR:** *Computer Science Logic 2012 (CSL'12)*, *LIPIcs* 16, pp. 305–319 (2012), editors Patrick Cégielski and Arnaud Durand, `doi:10.4230/LIPIcs.CSL.2012.305`, license `Creative Commons License NC-ND` (printed p. 305 / PDF p. 1).
- **VoR location:** printed p. 313 (PDF p. 9), Section 3.2 (`Muller winning conditions`).

> **Open problem:** *Do finitely based Muller conditions guarantee positional determinacy on all game graphs?*

## Definitions Checked Against VoR (PDF pp. 2–3, 8–9)

- **Banach-Mazur game on a graph (Def. 1.3, p. 306):** Directed graph $G = (V, E)$ without terminal vertices, initial vertex $v$, winning condition $\mathrm{Win} \subseteq \mathrm{Paths}(G, v)$. Player 0 moves first and the players strictly alternate; in each move, the active player prolongs the finite path played so far by a nonempty finite path $\pi_i$. Player 0 wins the resulting infinite path $\alpha$ iff $\alpha \in \mathrm{Win}$; otherwise Player 1 wins.
- **Positional determinacy (Def. 1.6, pp. 307–308):** Over a colour set $C$, a winning condition $W \subseteq C^\omega$ defines $\mathrm{Win} = \{\alpha \in \mathrm{Paths}(G, v) : \Omega(\alpha) \in W\}$ on every arena $(G, v, \Omega : V \to C)$. $W$ *guarantees positional determinacy on all game graphs* if every Banach-Mazur game with $W$ (on any arena, possibly uncountable, without terminal vertices) is determined and the winning player has a positional winning strategy $f : V \to \mathrm{FinPaths}(G)$.
- **Muller condition (Def. 3.6, p. 312):** Pair $(\mathcal{F}_0, \mathcal{F}_1)$ with $\mathcal{F}_0 \subseteq \mathcal{P}(C)$ and $\mathcal{F}_1 = \mathcal{P}(C) \setminus \mathcal{F}_0$, where **"We will always assume that $C$ is countable."** Player $\sigma \in \{0, 1\}$ wins $\alpha$ iff the set $\mathrm{Inf}(\Omega(\alpha))$ of colours occurring infinitely often on $\alpha$ belongs to $\mathcal{F}_\sigma$.
- **Finitely based (Def. 3.8, p. 312):** $\mathcal{F} \subseteq \mathcal{P}(C)$ is *finitely based* if for each infinite $Z \in \mathcal{F}$, there is a finite basis $X \subseteq Z$ such that every $Y$ with $X \subseteq Y \subseteq Z$ also belongs to $\mathcal{F}$. A Muller condition $(\mathcal{F}_0, \mathcal{F}_1)$ is *finitely based* if both $\mathcal{F}_0$ and $\mathcal{F}_1$ are finitely based.

## Verdict & Scope

**YES** — see [PROOF.md](PROOF.md) and zero-float executable verifier [verify.py](verify.py):

- **Main Theorem:** Every finitely based Muller condition $(\mathcal{F}_0, \mathcal{F}_1)$ over a countable colour set $C$ (finite or countably infinite) guarantees (uniform) positional determinacy on **all** game graphs $G = (V, E, \Omega)$ without terminal vertices (of arbitrary cardinality, in `ZFC`).
- **Proof idea:** (1) Prove $(\mathcal{F}_0, \mathcal{F}_1)$ is Borel ($\Delta^0_3$ in $2^C$, $\Delta^0_5$ in $\mathrm{Paths}(G, v)$), yielding determinacy by Corollary 1.2 (Banach–Mazur). (2) Pass to the forward-closed winning trap $W_\sigma^{\mathrm{trap}}$ (where Player $\sigma$ wins when Player $1-\sigma$ moves first) and track both the shrinking reachable-colour set $R(v)$ and the growing *persistent/unkillable* colour set $K(v)$. (3) Prove every $u \in W_\sigma^{\mathrm{trap}}$ can reach some $w$ with $K(w) \in \mathcal{F}_\sigma$ (otherwise Player $1-\sigma$ wins by hitting the minimal basis of $K$ and killing the minimal-index colour in $R \setminus K$). (4) Define the positional move $f_\sigma(u) = \pi_0 \cdot \pi_1 \cdot \pi_2$ (enter $w$ with $K(w) \in \mathcal{F}_\sigma$, visit the minimal finite basis $X(w)$ of $K(w)$ in a fixed $\omega$-enumeration of $[C]^{<\omega}$, and eliminate the minimal-index colour in $R \setminus K$). Along any play, $R_\infty = K_\infty \in \mathcal{F}_\sigma$ and $X(w_k)$ stabilizes at the minimal basis $B_{j^*}$ of $K_\infty$, forcing $B_{j^*} \subseteq \mathrm{Inf}(\Omega(\alpha)) \subseteq K_\infty$, so $\mathrm{Inf}(\Omega(\alpha)) \in \mathcal{F}_\sigma$.
- **Scope note:** Follows Definition 3.6 literally ($C$ countable; uncountable $C$ is outside the paper's setting). Uses standard `ZFC` (matching Proposition 3.2 and Proposition 3.10 in the paper).

## Dedup & Novelty Log (pre-`mkdir`)

- Local: `ls targets/*305* targets/*gradel* targets/*lessenich*` empty; `grep` in `INDEX.md`/`RESULTS.md` for `CSL.2012.305` / `finitely based` returned 0 hits.
- `isitsolved_watch.py`: 0 relevant hits (`CSL.2012.305`, `Grädel`, `Leßenich` = empty; `Banach-Mazur` only hits convex-geometry rotation problem).
- `novelty_grep.py`: 0 relevant hits (only `Banach-Mazur distance` in convex geometry).
- DataCite (`CSL.2012.305`): `total: 0`.
- OpenCitations v2 (`10.4230/LIPIcs.CSL.2012.305`): `2` citing works only — `10.4204/eptcs.220.2` (Brütsch–Thomas 2016, *Playing Games in the Baire Space*) and `10.4204/eptcs.119.5` (Brihaye–Menet 2013, *Simple strategies for Banach-Mazur games and fairly correct systems*), both distinct topics.
- Web search (`"finitely based" Muller "positional determinacy"`, `"Leßenich" "Banach-Mazur"`, `"Grädel" "finitely based" "positional determinacy"`): no published resolution found; all hits cite `CSL 2012` as proving necessity + sufficiency on strongly connected graphs only.
