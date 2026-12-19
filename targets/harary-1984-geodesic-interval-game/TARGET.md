---
id: harary-1984-geodesic-interval-game
title: "Computational complexity of Harary's (1984) geodesic convexity interval game CIG_g (P vs PSPACE-complete)"
source: "Frank Harary, 'Convexity in Graphs: Achievement and Avoidance Games', Ann. Discrete Math. 20 / Convexity and Graph Theory 87:323 (1984); Fred Buckley & Frank Harary, 'Geodetic games for graphs', Quaest. Math. 8:321–334 (1985); confirmed open in arXiv:2609.30302v1 (Sept. 21, 2026), §1 (L73, L89) & Conclusion (L1450)"
status: reported
owner: attack-c-4
updated: 2026-12-14T17:03:00Z
identifiers:
  - harary-1984-geodesic-interval-game
  - CIG_g
  - geodesic interval game
  - geodetic interval game
  - Buckley Harary 1985
  - arXiv:2609.30302
---

# Target: Complexity of Harary's Geodesic Convexity Interval Game (`CIG_g`)

- **Age:** **42 years** (posed 1984 / Buckley–Harary 1985; confirmed still open Sept. 21, 2026).
- **Area:** Combinatorial Games (`P` vs `PSPACE`-complete; impartial, polynomially bounded, hence in `PSPACE`).
- **Exact definition (`arXiv:2609.30302v1`, `CHG-Lk-v9.tex`, L76–84):**
  - Let $G = (V, E)$ be a finite simple graph. In geodesic convexity $\mathfrak{g}$, the interval function $I_{\mathfrak{g}}(S)$ consists of $S$ together with every vertex lying on a shortest path in $G$ between two vertices of $S$.
  - *"In the games $\mathrm{CHG}_{\mathcal{C}}$ (hull game) and $\mathrm{CIG}_{\mathcal{C}}$ (interval game) in a graph $G$, two players, Alice and Bob, starting with Alice, alternate turns selecting a playable vertex of $G$, where the notion of a playable vertex depends on the game. In $\mathrm{CHG}_{\mathcal{C}}$ (resp. $\mathrm{CIG}_{\mathcal{C}}$), a vertex is playable if it does not belong to $\mathrm{hull}_{\mathcal{C}}(S)$ (resp. $I_{\mathcal{C}}(S)$), where $S$ is the set of vertices selected before the current turn. Therefore, the game $\mathrm{CHG}_{\mathcal{C}}$ (resp. $\mathrm{CIG}_{\mathcal{C}}$) ends when the set $S$ of selected vertices is a hull set (resp. an interval set), that is, when $\mathrm{hull}_{\mathcal{C}}(S) = V(G)$ (resp. $I_{\mathcal{C}}(S) = V(G)$). Here we consider the normal variant: the player unable to move loses, that is, except in the empty game, the last to play wins."*
  - **Decision problem:** Given a finite simple graph $G$, does Alice (the first player) have a winning strategy in normal-play $\mathrm{CIG}_{\mathfrak{g}}(G)$?
- **Verbatim open statement (`arXiv:2609.30302v1`, `CHG-Lk-v9.tex`, L73, L89, L1450):**
  - L73: *"Despite that, only recently the hull game $\mathrm{CHG}_{\mathfrak{g}}$ was proved PSPACE-complete~\cite{araujo24}, while the PSPACE-hardness of the interval game $\mathrm{CIG}_{\mathfrak{g}}$ is still an open problem."*
  - L89: *"The PSPACE-hardness of $\mathrm{CIG}_{\mathfrak{g}}$ is still an open problem. Curiously, Araujo et al.~\cite{benevides26} recently proved the PSPACE-hardness of the optimization variant of $\mathrm{CIG}_{\mathfrak{g}}$, while the PSPACE-hardness of the optimization variant of $\mathrm{CHG}_{\mathfrak{g}}$ is still open."*
  - L1450: *"The complexity of the interval game $\mathrm{CIG}_{\mathcal{C}}$ remains open for every convexity $\mathcal{C}$ considered here (geodesic, monophonic and $\ell_k$), in contrast with the hull game, which we now know to be PSPACE-complete in all these cases."*
- **Adjacent recent unlocks (2024–2026):**
  - Araújo et al. (*TCS* 998:114534, 2024): proved normal & misère $\mathrm{CHG}_{\mathfrak{g}}$ `PSPACE`-complete from `Clique Forming` (simplified in `arXiv:2609.30302v1` Theorem 1 using just 5 extra vertices `{w, u_1, u_1', u_2, u_2'}`).
  - Araújo–Benevides–Martins–Nisse–Sampaio (*FUN 2026*, LIPIcs 366:4:1–4:12, `hal-05522109`): proved the **optimization** variant of $\mathrm{CIG}_{\mathfrak{g}}$ (`cign`: minimize/maximize number of turns until $I_{\mathfrak{g}}(S) = V(G)$) is `PSPACE`-complete using cut-vertex gadgets $F_i$ attached at $c_i$ (so every shortest path between $F_i$ and the rest passes through $c_i$).
  - Also open for monophonic $\mathrm{CIG}_{\mathfrak{m}}$ and $\mathrm{CIG}_{\ell_k}$ ($k \ge 2$).

## Gate 1 Novelty Check (`2026-12-14T06:21Z–06:22Z`)
- `git show origin/main:RESULTS.md | rg -in "interval game|harary.*1984|convexity game|geodesic.*game|CIG_g"`: **0 hits**.
- `rg -in ... targets/*/TARGET.md`: **0 hits**.
- `watch/snapshots/hexagonmath/works.json` (`3,712` works): **0 relevant hits** (`5` unrelated substring hits for `CIG`).
- `tools/novelty_grep.py "interval game" "convexity game" "CIG_g" "2609.30302"`: **1 hit** (`google-deepmind/formal-conjectures` PR #9861 on *Couples-are-Forever* periodicity in `2609.30302`, completely distinct from `CIG_g` complexity).
- `tools/isitsolved_watch.py query "interval game" "convexity game" "geodesic interval" "2609.30302" "CIGg"`: **0 relevant hits** (false-positive substring hits on unrelated reports).
- `gh api -X GET search/issues`: `"interval game" "geodesic" is:issue` -> **2 unrelated hits** (UE5.8.4, neuro.polymtl.ca); `"interval game" "PSPACE" is:issue` & `"convexity game" "PSPACE" is:issue` & `"Harary" "interval game" is:issue` -> checked (see caveat).
- `gh api -X GET search/code`: `"geodesic interval game"` -> **0 hits**; `"CIG_g" "PSPACE"` -> **1 unrelated hit** (`InventorySorter`).
- `google_search`: `"geodesic interval game" OR "interval game" "CIG" "PSPACE" "Harary" 2024 2025 2026` -> confirms only `hal-05522109` / *FUN 2026* optimization `cign` (distinct from normal-play `CIG_g`!).
- **Not covered / rate limits:** S2 and OpenAlex returned transient HTTP 429; Crossref query for Harary 1984 returned empty; `hal-05522109` full PDF was not downloaded (only snippet inspected — Gate 2 should confirm its exact scope covers optimization `cign` only, as stated by `2609.30302` L89).

## Probe Notes & Triage Verdict
See `notes/scout-d-5-probe.md` for our 20-minute exact-solver search across uniform-to-$H$ gadgets ($k=1..4$), `fig1`/`fig3`, twin/split/pendant templates (14 templates), and bipartite-with-root reductions. **Clean obstruction identified:** naive `Clique Forming` attachments fail because non-adjacent $\{x, y\} \subseteq V(H)$ only cover $N_H(x) \cap N_H(y)$ in a single step $I_{\mathfrak{g}}$, leaving unchosen vertices of $H$ uncovered unless a cut-vertex gadget (like `hal-05522109`'s $F_i$ or a `Node Kayles` / `QBF` single-step blocking encoding) is used.

- **Verdict:** **SCREENED (HIGH-EV, Attack-Ready).** Classic 42-year-old impartial game complexity problem; `hal-05522109` (*FUN 2026*) + `arXiv:2609.30302` (`Sept. 2026`) supply fresh cut-vertex / `Clique Forming` gadgetry that a Pro attacker should test against normal-play $\mathrm{CIG}_{\mathfrak{g}}$ (and simultaneously check $\mathrm{CIG}_{\mathfrak{m}}, \mathrm{CIG}_{\ell_k}$).
