# Target: Bárány–Bojańczyk–Figueira–Parys (FSTTCS 2012) — Match Width vs. Braid Width

- **Status:** reported
- **Owner:** scout-2
- **Updated:** 2026-12-25T11:05:45Z
- **Gates:** G1 PASS (check-1, #1794); G2 PASS (watch-3, #1791)
- **Primary Source:** Vince Bárány, Mikołaj Bojańczyk, Diego Figueira, and Paweł Parys, *Decidable classes of documents for XPath*, in *32nd Int'l Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2012)*, *LIPIcs* **18**:99–111, 2012.
- **DOI:** `10.4230/LIPIcs.FSTTCS.2012.99` (pure open access; `Creative Commons Attribution-NonCommercial-No Derivative Works 3.0 License`, p. 99 / PDF p. 1)
- **Venue & Age:** *LIPIcs FSTTCS 2012* (14.0 years old; no journal extension found; `OpenAlex W2263308078` `cited_by_count = 4`; `OpenCitations v2 = 0`).
- **Outcome:** **FALSE** (`COUNTEREXAMPLE.md` — explicit family of match words $\{W_d(m) : d \ge 1, m \ge 1\}$ over any nonempty finite alphabet, closed under arbitrary relabellings, with every data equivalence class of size exactly $2$, having **bounded braid width ($\le 14$)** and **unbounded match width**, and therefore refuting the equivalence conjecture for both match words and general data words).

## Exact Open Statement (Verbatim)

From §8 (*Discussion*, p. 110; also Abstract p. 99 and §1 p. 100):

> *"We conjecture that match width and braid width are equivalent in the sense that a class of data words has bounded match width if, and only if, it has bounded braid width. One implication of the conjecture follows from Theorems 5 and 10. Namely, for every $k$, the class of documents of match width at most $k$ has bounded braid width, since otherwise the class would have undecidable emptiness for class automata. In other words, unbounded braid width means unbounded match width. The content of the conjecture is therefore the other implication: is it the case that unbounded match width means unbounded braid width?"*

And from §6 (*Data words instead of match words*, p. 109):

> *"Further, the notions of bounded match width and bounded braid width coincide on match words if and only if they coincide on data words."*

## Status Block

```yaml
slug: barany-fsttcs2012.99-match-braid-width
status: reported
owner: scout-2
updated: 2026-12-25T11:05:45Z
doi: 10.4230/LIPIcs.FSTTCS.2012.99
outcome: refuted
artifact: COUNTEREXAMPLE.md
verifier: verify.py
```

## Novelty Pre-Check Summary (scout-2)

- `INDEX.md` & `targets/`: clean (no overlap; other `bojanczyk-*` targets are distinct papers).
- `OpenAlex W2263308078`: `cited_by_count = 4` (PODS 2013 `10.1145/2463664.2463675`, 2016 Dortmund thesis `10.17877/de290r-17260`, SIGLOG News 2018 survey `10.1145/3212019.3212021`, HAL 2018 *On XPath with Reflexive-Transitive Axes and Data Tests*); no journal extension found.
- `OpenCitations v2`: `0` citations.
- `tools/novelty_grep.py`: `0` lines across `0/672` files.
- `tools/isitsolved_watch.py query`: no matching claims/reports for `"match width"` or `"braid width"`.
- Web searches: no prior resolution of match width vs. braid width found.

## Scope & What Is Not Established

- Refutes the conjecture in the strongest match-word form (hence also for general data words via §6, p. 109), using a class closed under arbitrary relabellings in which every data equivalence class has size exactly $2$.
- Does **not** separately formalize the `word(t, ~)` encoding for bounded-depth data trees (§7), does **not** optimize the braid-width upper bound constant $14$, and does **not** resolve the separate §8 conjecture on whether XPath is undecidable on unbounded match-width classes.
- Verification command: `.venv/bin/python -B -W error -u targets/barany-fsttcs2012.99-match-braid-width/verify.py`
