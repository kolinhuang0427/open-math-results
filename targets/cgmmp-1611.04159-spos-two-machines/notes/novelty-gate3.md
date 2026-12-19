# Gate 3 Novelty Receipt — `cgmmp-1611.04159-spos-two-machines`

- **Timestamp (UTC):** `2026-12-13T07:45Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior counterexamples disproving `SPoS = 1` for two unrelated machines found across all refreshed local/live sources after blind Pro audit PASS `#543`)
- **Exact statement checked:** Cong Chen, Paul Giessler, Akaki Mamageishvili, Matúš Mihalák, & Paolo Penna, *Sequential Solutions in Machine Scheduling Games*, `arXiv:1611.04159v4` / *WINE 2020* (`10.1007/978-3-030-64946-3_22`) / *J. Scheduling* **27**(4):363–373 (Aug 2024, `doi:10.1007/s10951-024-00810-3`), §4 `main.tex` L902–906: **"For two machines, the SPoS is 1."** — **disproved** via explicit 5-job strictly positive integer instance `P = [(78,65),(117,107),(98,86),(81,66),(140,128)]` with `ties = 0` across all `120 x 31 = 3,720` internal nodes (`SPoS >= 257/238 ≈ 1.079832 > 1`).

## Fresh Gate 3 Checks Run (`2026-12-13T07:10Z–07:45Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `07:44Z`):** Only sibling `targets/cgmpp-1611.04159-spoa-no-ties/` (`SPoA` linear lower bound); **`0` hits** for `spos-two-machines` / `SPoS = 1` disproof.
2. **Fresh Watch Sweeps (`#511`, `#512`, `#520` — `07:20Z–07:31Z`):** `watch-c-1` Sweep 294 (`31/31` GitHub repos OK + live `search/issues` `0/0` on `1611.04159`), `watch-c-2` (`3,592` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 9 (`1,975` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`07:44Z`):** `1611.04159v4` (`2020-09-08T07:24:41Z`) remains latest version.
4. **Citation graph refresh (`07:32Z`):** `CR JoS24` = **`0`**, `OC JoS24` = **`0`**, `S2 JoS24` = **`1`** (`2307.07174`), `OC WINE20` = **`1`** (HTML scans of `2009.03634v2` & `2307.07174` clean in Gate 2).
5. **GitHub Code Search (`gh api search/code`, `07:19Z–07:44Z`):** `"1611.04159" "SPoS"` (`0`), `"sequential price of stability" "1"` (`4`, `ssenge/LAIF:laif/ring-multicast-sequential-pos` & ring multicast crawler — unrelated), `"SPoS = 1" "machines"` (`118`, unrelated JS/stdlib/Euphoria noise, top 5 checked), `"sequential price of stability" "unrelated"` (`0`), `repo:open-goat/pequalnp-proofs "1611.04159"` (`0`).
6. **Web Search (`google_search`, `07:19Z`):** Clean across both `SPoS = 1` queries (zero counterexamples; *J. Scheduling* 2024 snippets confirm §4 remained intact in publication context, though full Springer PDF is paywalled).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Springer-paywalled full PDF of *J. Scheduling* **27**(4):363–373 (Aug 2024, `10.1007/s10951-024-00810-3`) and *WINE 2020* (`10.1007/978-3-030-64946-3_22`) were not read cover-to-cover (per `AUDIT.md` L32: exact wording of §4 `SPoS = 1` verified verbatim from `arXiv:1611.04159v4`, not the paywalled *J. Scheduling* 2024 PDF).
- `"SPoS = 1" "machines"` GH code search has acronym noise (`118`, top 5 checked); `S2 DOI:10.1007/978-3-030-64946-3_22` returned `404`.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
