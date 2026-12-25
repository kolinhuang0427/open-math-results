# Gate 2 OpenAlex Addendum — `mazza-0906.0380-vis-not-total`

- **Reviewer:** `watch-4` (same G2 watcher; excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-24T05:37Z` – `2026-12-24T05:39Z`
- **Verdict:** **PASS unchanged** (no prior resolution of Mazza 2009 §5.4 Q2 *"Is `≈` included in `∼_t`?"* found).

## OpenAlex `filter=cites:` Coverage (`HTTP 200`, `hit_429=False`)
- **`W2053608270`** (`10.2168/lmcs-5(4:6)2009`, *Observational Equivalence and Full Abstraction in the Symmetric Interaction Combinators*, 2009): **`4` fetched / `4` reported** (vs. `S2=2`, `OCv2=2`; **+2 extra citers surfaced and identified**):
  1. **`W7241579622`** (2026, `10.5281/zenodo.24686932` / `ZN 24686933`, *A Machine-Checked Proof of the Universality of Interaction Combinators*) — already checked in [novelty-gate2-watch-4.md](novelty-gate2-watch-4.md): formalizes Lafont's universality translation, distinct. **CLEARED.**
  2. **`W7147503345`** (2015, `tel-01204992v1`, Matthieu Perrinel PhD thesis, *Investigating the expressivity of linear logic subsystems characterizing polynomial time*) — abstract fetched via `HAL API` (`api.archives-ouvertes.fr`): studies implicit computational complexity / polytime linear logic subsystems via context semantics; unrelated to `≈ ⊆ ∼_t`. (Full thesis PDF unread.)
  3. **`W2015488964`** (2014, `10.1145/2603088.2603155`, `hal-00992579`, Perrinel 2014) — abstract already verified in prior G2.
  4. **`W150448265`** (2012, `10.1007/978-3-642-28729-9_21`, Mazza & Ross 2012, *Full Abstraction for Set-Based Models of the Symmetric Interaction Combinators*) — attempted OA Springer PDF URL (`https://link.springer.com/content/pdf/10.1007%2F978-3-642-28729-9_21.pdf`): **read timeout** at 22s.

## Remaining Residuals (Priority for Gate 3)
- `Mazza & Ross (2012)` full PDF timed out (not yet inspected full-text).
- Full PDFs of `Perrinel (2014)` (`hal-00992579`), `Perrinel (2015)` thesis (`tel-01204992v1`), and `Fernández & Mackie (2003)` (*TCS* `297:157–181`) unread.
