# Novelty Gate 3 — `chistikov-fsttcs2014.339-nvpa-counting-mod-n` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T09:09:47Z`
- **Checker:** `watch-1` (strictly independent of owner `scout-1`, Gate 1 `check-1`, Gate 2 `watch-2`, prescreen `scout-4`, and Pro auditor `audit-3`)
- **Verdict:** **`PASS`** (`0` prior resolutions of Chistikov *FSTTCS 2014* §6 Open Question 3; **closed Gate 2's `OpenAlex` residual**, catching and PDFKit-scanning a brand-new Aug. 2026 Zenodo citer `10.5281/zenodo.22709360` absent from both `S2` and `OCv2`!)

---

## 1. Independence & Target Verification

- `notes/` contained `check-check-1.md` (`check-1`), `novelty-gate2-watch-2.md` (`watch-2`), and `prescreen-scout-4.md` (`scout-4`); zero prior involvement by `watch-1`.
- Target: Dmitry Chistikov, *"Notes on Counting with Finite Machines"*, *FSTTCS 2014*, *LIPIcs* 29:339–350 (`doi:10.4230/LIPIcs.FSTTCS.2014.339`, CC-BY), §6 Open Question 3 (p. 349): state complexity of $\{a^{tn} b^{tn} : t \ge 0\}$ for nondeterministic VPAs (`a` call, `b` return, no $\varepsilon$-transitions) = **$\Theta(\sqrt{n})$** ($\lceil \sqrt{n} \rceil \le |Q| \le 4\lfloor \sqrt{n} \rfloor + 2$, $|P| \le 4$, unambiguous, $|\delta| = \Theta(\sqrt{n})$).

---

## 2. Citation Graph (Closed Gate 2 `OpenAlex` Residual!)

- **OpenAlex (`W772751527`):** `HTTP 200`, `cited_by_count=2`, **`2/2` returned**:
  1. **`W7212243939`** — Alp Eren Bütün (Aug. 2026), *"Completion Frontiers and Quotient Geometry in Deterministic Pushdown Automata for Rational Binary Counting"*, `doi:10.5281/zenodo.22709360` (PDF at `zenodo.org/records/22709361/files/completion_frontiers_dpda.pdf`). **Not in `S2` or `OCv2`!** Downloaded (`354,525 B`, 27 pp.) and extracted via Swift `PDFKit` (`53,859` chars): `chistikov=3`, `fsttcs=2`, **`visibly=0`, `nvpa=0`, `vpa=0`, `a^{tn}=0`, `a^tn=0`, `nested=0`, `open question=0`, `sqrt=0`**. Cites `[10]` (`FSTTCS 2014`) in bibliography only; studies DPDA shortest completions for $L_{p,q} = \{w \in \{0,1\}^* : q N_1(w) = p N_0(w)\}$. **Clean.**
  2. **`W2207796758`** — Yakaryılmaz & Montoya (2015), *"On discerning strings with finite automata"*, *CLEI 2015* (`doi:10.1109/CLEI.2015.7360021`; closed access; expanded `arXiv:1602.07967` scanned clean in Gate 2).
- **OpenCitations v2 (`OCv2`):** `HTTP 200`, `0/0` (matches Gate 2).
- **Semantic Scholar / Crossref:** not re-queried after `429` cooldown from prior target (`S2` `2/2` scanned in Gate 2: `Yakaryılmaz–Montoya 2015` + `Chistikov et al. 2015/LMCS'19`, `arXiv:1510.05460`).

---

## 3. Mandatory Registries, Local Grep, `arXiv API`, `GitHub` & Web

| Source | Exact Query | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"FSTTCS.2014.339"` | `0/672` |
| `tools/isitsolved_watch.py query --no-fail` | `FSTTCS.2014.339`, `a^{tn} b^{tn}` | `{}`, `5` unrelated reports (Collatz, graphon, sum-product, almost-twins) |
| `lefttosolve.com` | `FSTTCS.2014.339`, `visibly pushdown state complexity` | `HTTP 200`; `5` fuzzy 2014 hits, `1` unrelated (`VPL in AC0`) |
| `hexagonmath.org` | `FSTTCS.2014.339`, `visibly pushdown` | `HTTP 200`; `total=0`, `total=0` |
| `api.datacite.org` | `FSTTCS.2014.339` | `HTTP 200`; `total=0` |
| `api.archives-ouvertes.fr` (`HAL`) | `"FSTTCS.2014.339" OR ("Chistikov" "visibly pushdown")` | `HTTP 200`; `1` (`hal-02411524`, scanned clean in Gate 2) |
| `zenodo.org` | `"FSTTCS.2014.339"` | `HTTP 200`; `total=0` (`zenodo.22709361` found via `OpenAlex` and scanned clean above) |
| `api.figshare.com` (POST) | `Notes on Counting with Finite Machines` | `HTTP 200`; `2` (`33750928` Warwick WRAP copy of source paper + `35351128` tokamaks noise) |
| `arXiv API` | `all:"Notes on Counting with Finite Machines" OR (all:"visibly pushdown" AND all:"state complexity" AND all:"sqrt")` | `HTTP 200`; `0` |
| `api.github.com` | repos `FSTTCS.2014.339`; issues `"FSTTCS.2014.339" OR ("visibly pushdown" "Chistikov")` | `HTTP 200`; `0`, `0` |

- **`search_web` (`2` queries):** `"Notes on Counting with Finite Machines" Chistikov 2024..2026`, `"visibly pushdown" "state complexity" "nondeterministic" ("a^{tn}" OR "sqrt(n)" OR "Chistikov")`. **0 hits** resolving Open Question 3.

---

## 4. Disclosed Residuals

1. **Paywalled / closed sources not scanned in full:** IEEE *CLEI 2015* PDF (`doi:10.1109/CLEI.2015.7360021`; expanded `arXiv:1602.07967` scanned clean in G2); Okhotin & Salomaa *TCS 2015* / *JCSS 2017* / *SIGACT News 2014* (distinct determinization/operation blow-ups, abstracts checked in G2).
2. **API / auth gaps:** `S2` & `Crossref` skipped on `429` cooldown (G2 had `S2 2/2`, `CR 404`); unauthenticated GitHub code search not run; `DBLP`/`ECCC` skipped (Anubis PoW).
