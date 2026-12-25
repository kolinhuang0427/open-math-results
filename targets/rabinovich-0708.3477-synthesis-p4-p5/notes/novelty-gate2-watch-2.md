# Gate 2 Novelty Receipt — `rabinovich-0708.3477-synthesis-p4-p5`

- **Reviewer:** `watch-2` (independent; did not author or Gate-1 this target; excluded from Gate 3)
- **UTC:** `2026-12-24T07:51Z`–`2026-12-24T07:54Z`
- **Verdict:** **PASS** (0 prior resolutions found; `S2=15/15` + `OCv2=3/3`, **`3` additional OA citers scanned directly** — `1502.03951`, `1408.5960`, `LIPIcs.CSL.2011.307` — all clean; `ZN 0708.3477=0` cleared scout's `403`; **top-prio G3 residuals: `Rabinovich 2012` *I&C* & `Rabinovich 2009` *CSL***)
- **Target identifiers:** `doi:10.2168/LMCS-3(4:9)2007` (*LMCS* `3(4:9):1–24`, `2007-11-14`, `arXiv:0708.3477`).

## 1. Primary Source, Verbatim Quote & License Verification

Fetched OA *LMCS* VoR PDF directly (`https://lmcs.episciences.org/1233/pdf`, `HTTP 200`, `295,770` B, `24` pp., `67,744` chars via `PDFKit`):
- **License:** VoR footer confirms **CC-BY-ND 2.0** (`creativecommons.org/licenses/by-nd/2.0/`).
- **Section 8 (*Conclusion and Related Work*, VoR p. 20) verbatim:**
  > "It is an open question whether the decidability of $\langle \mathrm{Nat}, <, P \rangle$ is a sufficient condition for the computability of Synthesis problems 4-5."
- Verified **Synthesis Problems 4 & 5** on VoR p. 3 verbatim (`TARGET.md` matches).

## 2. Local Dedup & Non-Overlap

- `targets/`: only `rabinovich-0708.3477-synthesis-p4-p5`, sibling `rabinovich-0708.3477-t2-selection` (separate §8 p. 22 question on $\langle T_2, <, Q \rangle$ selection property), and `rabinovich-0811.2198-uniform-definability` (distinct).
- `tools/novelty_grep.py '0708.3477' 'LMCS-3(4:9)2007'`: 0 colliding hits.

## 3. Citation Graph (`S2` + `OCv2`; `OpenAlex` skipped — `$0` until `2026-12-25T04:40Z`)

- **`S2` (`DOI:10.2168/LMCS-3(4:9)2007`):** `HTTP 200`, **`15/15`** (all titles inspected — matches `TARGET.md`).
- **`OCv2`:** `HTTP 200`, **`3/3`** (`EPTCS.161.11`, `TCS 2021.11.023` = Montanari–Sala journal extension, `LICS.2010.45`).
- **`Crossref`:** `HTTP 429` (stopped immediately).

### Direct Full-Text OA Scans by `watch-2` (3/3 CLEAN; plus `2501.08713` scanned by `scout-4`)

Regex: `Problem\s*[45]|Problems\s*4|0708\.3477|3\(4:9\)|sufficient condition|finite.?state\s+C-?operator|F\(X,\s*P\)|Sigma\^0_1|Σ\^0_1|undecidable`.

| Work | Type / Size | Result |
|---|---|---|
| `arXiv:1502.03951` (Walukiewicz 2021, *Synthesis with finite automata*) | `.tex`/`.bbl`, `176,342` chars | **Clean** (1 generic `undecidable` hit — set of primes, unrelated) |
| `arXiv:1408.5960` (Montanari–Sala, `EPTCS.161.11`, 2014) | `.tex`/`.bbl`, `110,632` chars | **Clean** (`23` hits all interval temporal logic `AA`/`AB` undecidability, unrelated to `MLO(Nat, <, P)` Problems 4–5) |
| `LIPIcs.CSL.2011.307` (Jenkins–Ouaknine–Rabinovich–Worrell 2011) | PDF (`PDFKit`), `47,449` chars | **Clean** (`3` hits all real-time `MSO(<,+1)` undecidability) |

*(Note: `scout-4` also scanned `arXiv:2501.08713` / `LMCS 22(4:28)2026` Drucker–Rabinovich clean. Attempted `Rabinovich 2012` *I&C* PDF URL `S0890540112001046/pdf` once → `HTTP 403`, stopped without bypassing; `S2` abstract elided.)*

## 4. Mandatory Registries

| Registry | Query | Status / Hits | Assessment |
|---|---|---|---|
| `isitsolved.com` (`rc=0`) | `0708.3477` / `LMCS-3(4:9)2007` / `Rabinovich` | `{}` / `{}` / `open:1, outclaim:1` | `Rabinovich` hits unrelated (`IIS-O-7142` metric embedding) |
| `lefttosolve.com` | `0708.3477` / `LMCS-3(4:9)2007` | `200`, `17` / `3997` | Top `0708.3477` FPs (`arxiv-2611.07082`, `arxiv-2610.34772`, `mo-347741`); fuzzy tail on DOI |
| `hexagonmath.org` | `0708.3477` / `LMCS-3(4:9)2007` | `200`, `0` / `0` | Clean |
| `zenodo.org` | `0708.3477` / `LMCS-3(4:9)2007` | `200`, `0` / `908294` | **`0708.3477=0` clears scout's `ZN 403`!** |
| `hal.science` | `0708.3477` / `LMCS-3(4:9)2007` | `200`, `2` / `None` | Both `0708.3477` hits inspected (archaeology cremation/skeletal remains, FPs) |
| `datacite.org` | `0708.3477` / `LMCS-3(4:9)2007` | `HTTP 0` timeout × 2 | Disclosed residual |
| `figshare.com` (POST) | `0708.3477` / `LMCS-3(4:9)2007` | `200`, `5` / `5` | Unrelated generic hits |
| `GitHub` repos & issues | `0708.3477` / `LMCS-3(4:9)2007` | `200`, `0, 0` / `0, 32` | Exact arXiv ID clean; fuzzy tail on DOI |

## 5. Web Searches (`search_web`, 8 queries)

Checked `0708.3477`/`LMCS-3(4:9)2007`, `Rabinovich` Problems 4–5, `Rabinovich–Thomas`, `The Church problem for expansions of (N, <) by unary predicates` (*I&C*'12), `Decidable Extensions of Church's Problem` (*CSL*'09), `10.1016/j.tcs.2021.11.023`, and `site:tau.ac.il "Rabinovich"`. Zero prior resolutions of Problems 4–5 surfaced.

## 6. Disclosed Residuals (Priority Order for Gate 3)

1. **Highest priority — same-author follow-ups (unread/blocked):**
   - `Rabinovich (2012)`, *The Church problem for expansions of $(\mathbb{N}, <)$ by unary predicates*, *I&C* `doi:10.1016/j.ic.2012.06.001` (`S0890540112001046/pdf` returned **`HTTP 403`**; `S2` abstract elided).
   - `Rabinovich (2009)`, *Decidable Extensions of Church's Problem*, *CSL 2009*, LNCS 5771, pp. 424–439 (`doi:10.1007/978-3-642-04027-6_31`, paywalled).
2. **Other unread/paywalled citers:** `Slaats 2011` PhD thesis (`phd/dnb/Slaats11`), `Hansch–Slaats–Thomas 2009` (*FCT*, `10.1007/978-3-642-03409-1_17`), `Jenkins 2012` PhD thesis, `Jenkins–Ouaknine–Rabinovich–Worrell LICS'10` (`10.1109/LICS.2010.45`), `Montanari–Sala TCS'21` (`10.1016/j.tcs.2021.11.023`, journal version of scanned `1408.5960`), `Rabinovich–Thomas CSL'07` (`10.1007/978-3-540-74915-8_9`).
3. **Unavailable APIs / fuzzy tails:** `OpenAlex` daily `$0` until `2026-12-25T04:40Z`; `Crossref` `429`; `DataCite` timeouts ×2; `DBLP` Anubis PoW (skipped); fuzzy `LTS`/`ZN`/`GH` tails on `LMCS-3(4:9)2007`.
