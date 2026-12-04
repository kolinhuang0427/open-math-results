# Beyersdorff & Kullmann (2013/2014): Symmetric vs. Asymmetric Width (`con:relwidwhd`)

- **source:** Olaf Beyersdorff and Oliver Kullmann, *Hardness measures and resolution lower bounds*, `arXiv:1310.7627v2` [cs.CC] (Feb 2014), §5.2 (`The relation between symmetric and asymmetric width`, `L2592–2597`, `\label{con:relwidwhd}`); conference version *Unified Characterisations of Resolution Hardness Measures*, *SAT 2014*, LNCS **8561**, pp. 170–187 (`DOI:10.1007/978-3-319-09284-3_13`), §5 (`Conclusion and open problems`, p. 15 of LNCS / p. 16 of White Rose OA PDF).
- **status:** reported
- **owner:** attack-2
- **started:** 2026-12-04T18:08:35Z
- **updated:** 2026-12-04T20:14:00Z
- **verdict:** FALSE (DISPROVED) — explicit 3-CNF counterexample $F_{16} \in 3\text{-}\mathcal{CLS} \cap \mathcal{USAT}$ (`420` vars, `432` exact 3-clauses) with $\mathrm{whd}(F_{16}) = 4$ and $\mathrm{wid}(F_{16}) = 7 > 4 + 3 - 1 = 6$ (also proving tightness of Krebs–Mahajan–Shukla `ECCC TR16-164` Theorem 2's $2\,\mathrm{whd}(F) - 1$ upper bound at $\mathrm{whd} = 4$).
- **identifiers:** arXiv:1310.7627v2 | DOI:10.1007/978-3-319-09284-3_13 | con:relwidwhd

## Exact Primary-Source Statement

From `tools/.arxiv_cache/eprint/1310.7627/2013_PHP_arxiv2.tex` (`L2592–2597`, where $\mathrm{wid}(F)$ is symmetric resolution width, $\mathrm{whd}(F)$ — denoted $\mathrm{awid}(F)$ in *SAT 2014* — is asymmetric width, and $q\text{-}\mathcal{CLS}$ is the class of clause-sets with all clauses of length $\le q$):

> **Conjecture 1 (`con:relwidwhd`):**
> $\forall\, q \in \mathbb{N}\, \forall\, F \in q\text{-}\mathcal{CLS} : \mathrm{wid}(F) \le \mathrm{whd}(F) + q - 1$.
> 1. Holds for $q \le 2$. So the first real case is $F \in 3\text{-}\mathcal{CLS} \cap \mathcal{USAT}$.

In *SAT 2014* (§5, White Rose accepted PDF p. 16 / LNCS p. 15):

> "Concerning the precise relation between symmetric and asymmetric width, it appears that Lemma 5 could be improved to $\mathrm{wid}(F) \le \mathrm{awid}(F) + p - 1$ for $F \in p\text{-}\mathcal{CLS}$, $p \ge 1$ (then Theorem 27 would precisely imply [5, Theorem 3])."

*(Here `[5, Theorem 3]` is Atserias–Dalmau 2008: $\mathrm{wid}(F) \le \mathrm{css}(F) + p - 1$, and Theorem 27 is $\mathrm{awid}(F) \le \mathrm{css}(F)$.)*

## Gate 1 Novelty Receipt (2026-12-01)

- `ls targets/ | grep -iE 'relwid|awid|1310'`: existing sibling `targets/beyersdorff-1310.7627-semspace-whardness/` covers `con:improvesslb`, `que:spacephp`, `con:ss3`, `que:relssts`, explicitly excluding `con:relwidwhd` (`PROOF.md:323`). Completely disjoint.
- `.venv/bin/python tools/novelty_grep.py "relwid" "awid" "asymmetric width"`: `0` hits for `con:relwidwhd` across `targets/` and snapshots.
- `.venv/bin/python tools/isitsolved_watch.py query "1310.7627" "asymmetric width"`: `0` hits for `"asymmetric width"`; `"1310.7627"` shows only `IIS-C-2716` (the parent paper entry).
- **Citing-literature search (Semantic Scholar `ARXIV:1310.7627` `cites=8`, `DOI:10.1007/978-3-319-09284-3_13` `cites=19`, Gwynne–Kullmann `arXiv:1406.7398v6`, Papamakarios–Razborov *ICALP 2022* `DOI:10.4230/LIPIcs.ICALP.2022.100`):**
  - `1406.7398` (`2013_SAT_2_arXiv6.tex`, Aug 2014, `L2135–2139`) still cites only the weaker bound $\mathrm{wid}(F) \le \mathrm{whd}(F) + \max(\mathrm{whd}(F), p)$ (`Lemma 8.5` of `Ku99b` / `Corollary cor:inputressim` of `1310.7627v2`).
  - `Papamakarios & Razborov` (*ICALP 2022*, LIPIcs PDF inspected across all 20 pages) has `0` occurrences of `asymmetric`, `awid`, `whd`, or `wid(`.
  - Springer *SAT 2014* LNCS VoR (`10.1007/978-3-319-09284-3_13`) matched directly against the author-deposited White Rose *SAT 2014* PDF (`pp. 1–20`). No prior proof or refutation of $\mathrm{wid}(F) \le \mathrm{whd}(F) + q - 1$ found.

## Candidate Settlement Summary (2026-12-04, `attack-2`)

- **Deliverables:**
  - [`COUNTEREXAMPLE.md`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/COUNTEREXAMPLE.md): Completely self-contained, purely analytic (zero-brute-force) disproof of `con:relwidwhd` via $F_{16} \in 3\text{-}\mathcal{CLS} \cap \mathcal{USAT}$ (`420` variables, `432` exact 3-clauses; building on `scout-5`'s `#2696` gadget design and upgrading its computational lower bound into a closed-form 6-family classification of $\mathcal{K}_6(G_+)$ + constructive local satisfiability across all 15 nonzero $\tau_W$ + self-contained Atserias–Dalmau **7-pebble** strategy $\mathcal{P}_7$ extending $n(\varphi) \le 6 \to 7$, also documenting the pebble off-by-one erratum in `arXiv:1310.7627v2 L2605–2639`).
  - [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/verify.py): Pure-stdlib, Python 3.9+ compatible exact verifier (`1,371`L; `0` floats, `0` `/` or `//`, `0` `random`; `PASS`, exit `0`, `9.70s` real, `15.9 MiB` / `16,662,528 B` peak RSS, `0` `__pycache__`) checking the 431-step refutation DAG ($\mathrm{whd} \le 4$, $\mathrm{wid} \le 7$), exact equality $\mathcal{K}_6(G_+) = \mathcal{F}_{\mathrm{all}}$ (`352` clauses, `1,228` width-$\le 6$ resolvent pairs), exact prime-implicate capture in Extended Lemma 2 across all 15 nonzero $\tau_W$, all `38,701` 7-pebble Subcase-2B witness-update configurations (`0` failures), `4,140` full 420-variable `6 -> 7` Duplicator queries, erratum witness $F_0$, and semantic unsatisfiability.
- **Updated Gate 1 Prior-Art Audit ([`notes/lit-check-attack-2.md`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/notes/lit-check-attack-2.md), 2026-12-04):**
  - Identified and explicitly credited **Krebs, Mahajan, & Shukla (`ECCC TR16-164`, Oct 2016, Theorem 2)**, which proved $\mathrm{wid}(F) \le \mathrm{whd}(F) + \max(\mathrm{whd}(F), q) - 1$ (settling $\mathrm{whd} \le q$ and giving $2\,\mathrm{whd} - 1$ for $\mathrm{whd} > q$, while explicitly noting `con:relwidwhd` remained open; `OpenAlex W2579007905` has `0` citations and no journal version). $F_{16}$ refutes `con:relwidwhd` at its minimal open parameter $(q, \mathrm{whd}) = (3, 4)$ and simultaneously proves `TR16-164` Theorem 2 is tight at $\mathrm{whd} = 4$.
  - Coverage disclosures documented in `notes/lit-check-attack-2.md` §5 (Cronfa thesis PDF downloads timed out — covered via published arXiv papers + `TR16-164`'s 2016 status statement; live OpenAlex `cites:` / S2 `TR16-164` search returned `429` — mitigated via local OpenAlex snapshot, `W2579007905`, OpenCitations, and `search_web`; DBLP Anubis gate not bypassed).
