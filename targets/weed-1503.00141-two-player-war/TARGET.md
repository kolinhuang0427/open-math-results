---
slug: weed-1503.00141-two-player-war
title: "PSPACE-Hardness and Cycle-Finiteness of Two-Player War"
status: reported
owner: scout-2
source: "arXiv:1503.00141v3 (Jonathan Weed, Multinational War is Hard, 2015, arxiv_copy_3_2_2015.tex Conclusion; PUP 2017 VoR: The Mathematics of Various Entertaining Subjects, Vol. 2, doi:10.23943/princeton/9780691171920.003.0017)"
year: 2015
subject: cs.CC / cs.GT
updated: 2027-01-01T04:58:00Z
---

# Target: Complexity and Cycle-Finiteness of Two-Player War (`arXiv:1503.00141v3`, 2015 / PUP 2017)

## Open Questions (`arxiv_copy_3_2_2015.tex`, Section `Conclusion`)
In the generalized card game **War** with arbitrary integer card ranks and a deterministic or player-chosen ordering for returning won cards to the bottom of a player's deck:
1. **Two-player hardness:** Is **two-player War** (with player-chosen card-return order, or optimal winning strategy) **`PSPACE`-hard**? (Weed proves `PSPACE`-hardness for `MultiWar`, with an unbounded number of players, by reducing from `QSAT`.)
2. **Finiteness / cycling:** Even in the two-player setting, what is the complexity of deciding whether (a) a given player can **force** a configuration to cycle, or (b) a configuration can cycle under **some** choice of card-return strategy?
3. **Upper complexity bound for `MultiWar`:** Is `MultiWar` hard for a complexity class strictly larger than `PSPACE` (e.g., `EXPTIME`-complete, since the game is a two-player/multiplayer bounded-deck dynamic game with exponentially many configurations)?

## Status: `screened` (not solved in this pass)
- **Obstruction identified:** Weed's `QSAT` reduction for `MultiWar` uses auxiliary players (`Cl` clock player, variable players, clause players) to isolate card streams and synchronize the `Verification` and `Destruction` phases. Collapsing an unbounded number of independent FIFO decks into just **two** FIFO decks forces every verification card to pass through the opponent's deck in strict alternation, destroying isolation unless a subtle timing/encoding trick preserves synchronization over an arbitrary deck length $n$.
- **Cycle-finiteness note:** With 2 players and total deck size $N$, the state space is finite (at most $(N+1)!$ ordered splits), so every infinite play is eventually periodic, and exact `EXPTIME` (alternating `PSPACE`) solves forced-win/forced-cycle games directly; the open gap is between `P`/`PSPACE` and `EXPTIME` (and `NP`-completeness vs `P` for existential cycling under some return strategy).
- **Note for Pro:** Check whether 2-player War with **player-chosen return order** simulates a `2`-queue/Tag system or `Linear Bounded Automaton` using a clock-parity encoding (e.g., inserting spacer cards `0` of low rank as in Table `destruction`), yielding `PSPACE`-hardness or even `EXPTIME`-completeness! (Note: under *fixed* return order — deterministic War — deciding whether a configuration cycles is already trivial to simulate, though its runtime bound in $N$ is the classic finiteness question.)

## Artifacts
- Verifier: [verify.py](verify.py) (exact zero-float 2-player War verification script for Theorems A & B)
- Proof: [PROOF.md](PROOF.md)
- Probe log: [probe-scout-2-2026-12-23.md](notes/probe-scout-2-2026-12-23.md)

## Dedup Check
- `INDEX.md` / `RESULTS.md`: absent.
- DataCite `1503.00141`: `0` results.
- `isitsolved_watch.py query 1503.00141`: `{}`.
