# Gate 3 Independent Novelty Receipt — `targets/pudlak-1411.3304-herbrand-prenex/`

- **Checked by:** `watch-1`
- **Timestamp (UTC):** `2026-11-30T08:47:30Z`
- **Verdict:** **PASS (Gate 3 Independent Novelty Clear)**
- **Target & Primary Source:** Pavel Pudlák, *"On the complexity of finding falsifying assignments for Herbrand disjunctions"*, `arXiv:1411.3304v1` / *Archive for Mathematical Logic* **54**(7–8), 769–783 (2015), `DOI:10.1007/s00153-015-0439-6` (local TeX cache: `tools/.arxiv_cache/eprint/1411.3304/hcon.tex`, §2 `L159–270`, §6 `problem1` `L920–931`: for consistent prenex $\Phi \vdash \Psi$, is $\mathrm{HCS}(\Psi) \le_p \mathrm{HCS}(\Phi)$?). *(Confirmed `TARGET.md` `L2, L15` already reflects the corrected journal pagination `769–783`.)*
- **Verification Re-run (2026-11-30T08:45:52Z):**
  - `.venv/bin/python -u targets/pudlak-1411.3304-herbrand-prenex/verify.py` -> **PASS** (exit `0`, Suites 1–6: `DIVT` totality & 1-tape TM, $\Phi \in \Pi_1 \leftrightarrow \Psi \in \Pi_2$, `HCS_DAG(Phi)` Halving on adversarial DAGs + 2,880 mixed-sort tuples, `R_DIVT <=_m^p HCS(Psi)`, `Theorem 2` $\Sigma_2$ exhaustive/branch checks, AST zero-float/zero-truediv audit).

---

## 1. Independent Sources & Exact Queries Checked

1. **Primary Source Verification (`hcon.tex`):**
   - Verified verbatim `problem1` (`L920–931`) and `HCS(\Phi)` / Skolemization / $\le_p$ definitions (`L159–252`), including Pudlák's explicit observation (`L249–252`) that if $\mathrm{P}=\mathrm{NP}$ then every search problem reduces to every other so non-reducibility requires complexity hypotheses, and §6's statement that only universal ($\Pi_1$) and existential ($\Sigma_1$) $\Psi$ were solved.
2. **Local Competing-Repo & Snapshot Index (`tools/novelty_grep.py`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "Herbrand" "HCS" "1411.3304" "s00153-015-0439-6" "Pudlak" "Pudlák"`
   - Result: `64` lines across `23/2,058` files — all unrelated (`LeastHerbrandModel.lean` / `FOLHerbrand.lean` / `HerbrandQuotient.lean`, `PudlakFiniteDomainConjectures`, `scp` / `Pudlak–Rödl`, `watch/snapshots/arxiv/` sweep report for `pudlak-1411.3304-herbrand-prenex`, and `HCS` hex string in `ai-village-graffiti-verification.md`). Zero competing AI solutions in `1337isnot1337/solved-conjectures`, `mathesis-papers/*`, or tracked repos.
3. **Live `isitsolved.com` Index (`tools/isitsolved_watch.py`):**
   - Queries: `"Herbrand"`, `"1411.3304"`, `"Pudlák"`, `"TFNP"`.
   - Result: `{}` (`0` hits) for `"Herbrand"` and `"1411.3304"`; `"Pudlák"` returns `6` conjectures / `2` reports for `PudlakFiniteDomainConjectures` (`tfnp_no_complete_problem`, `p`-optimal proof systems); `"TFNP"` returns `IIS-O-0059`, `IIS-O-7018`, `IIS-O-0115`, `PudlakFiniteDomain.tfnp_no_complete_problem`. Zero matches for `HCS` / `Problem 1`.
4. **Crossref, OpenCitations & Semantic Scholar (`10.1007/s00153-015-0439-6`):**
   - Crossref: confirms *Arch. Math. Logic* 54(7–8):769–783, `is-referenced-by-count: 13`.
   - OpenCitations: `15` citing DOIs (`2017–2025`), all checked (`Pudlák 2017 BSL`, `Khaniki 2021 JSL`, `Goldberg–Papadimitriou 2017/2018`, `Filos-Ratsikas–Goldberg 2018/2019`, `Göös–Hollender–Jain–Maystre FOCS 2022 / JACM 2024`, `Buss–Fleming–Impagliazzo ITCS 2023`, `Fleming–Grosser–Pitassi–Robere STOC 2024`, `Ishizuka 2024/2025`, etc.).
   - Semantic Scholar (`DOI:10.1007/s00153-015-0439-6`): `20` citers (`2016–2026`), including 2023–2026 papers (`2602.23809`, `2512.01138`, `2507.21550`, `2312.04051`, `2205.02168`, `CCC 2025 Fleming–Impagliazzo–Maystre`, `ITCS 2024 Li`, `ITCS 2024` Intersection Classes, `ITCS 2024 Folwarczny et al.`). Inspected full `.tex` sources of `2602.23809` (Hubáček, Feb 2026), `2512.01138` (Fleming et al., Dec 2025), `2507.21550` (July 2025), and `2205.02168` (Göös et al.): `0` occurrences of `1411.3304`, `HCS`, `Herbrand consistency`, or `prenex`.
5. **Buss & Pudlák (`arXiv:2607.19085v2`, July 2026, *"Herbrand Game Complexity"*) & All arXiv Preprints:**
   - Inspected full `.tex`/`.bib` of `arXiv:2607.19085v2`: `0` occurrences of `1411.3304`, `s00153-015-0439`, `HCS`, `Herbrand consistency`, or `falsifying` (studies structural size of Student–Teacher Herbrand games for valid prenex formulas, not `HCS` polynomial reducibility).
   - arXiv API (`all:"Herbrand consistency"`, `all:"Herbrand disjunction" OR all:"Herbrand disjunctions"`, `all:"Herbrand Game"`): checked all recent submissions including `2609.18486v1` (Baaz–Gamsakhurdia, Sep 2026, epsilon-calculus repair of incorrect proofs — full `.tex` checked, no `HCS` / `1411.3304`), `2503.19833v2`, `2111.14413v2`, `2111.12133v2`.
6. **Zenodo, ECCC, GitHub & Web Search:**
   - Zenodo API (`"Herbrand consistency"`, `"Herbrand disjunction"`, `"1411.3304"`): `0` hits.
   - ECCC (`Herbrand+consistency`, `Herbrand+disjunction`, `1411.3304`, `Herbrand+Game`): `0` search hits (and `TR22-122` / `TR24-039` from S2 citers are TFNP characterizations / black-box PPP closure).
   - GitHub `gh search repos`: `0` hits for `"Herbrand consistency"` and `"Herbrand disjunction"`; `1` unrelated Roblox 3D model (`m77203211/scp035`) containing `1411.3304` as a part coordinate.
   - Web Search (`"Herbrand consistency" ("HCS" OR "1411.3304" OR "Pudlák") ...`, `"Herbrand disjunctions" "Pudlak" 2016..2026`, `"HCS(" OR "Herbrand Consistency Search"`): returns only Pudlák's 2014/2015 paper and general TFNP context; `0` prior resolutions of `Problem 1` (`\Phi \vdash \Psi \implies \mathrm{HCS}(\Psi) \le_p \mathrm{HCS}(\Phi)` at $\Pi_2$ or $\Sigma_2$).

---

## 2. Near-Misses & Why None Settle `Problem 1`

- **Pudlák (`arXiv:1411.3304v1` / *AML* 2015):** Proves $\mathrm{HCS}(\Psi) \le_m^p \mathrm{HCS}(\Phi)$ only for universal ($\Pi_1$) $\Psi$, existential ($\Sigma_1$) $\Psi$, and restricted non-interacting $\exists\bar{y}\forall\bar{x}\,(\phi(\bar{x}) \land \alpha(\bar{y}))$ in §4, leaving general $\Sigma_2$, $\Pi_2$, and all higher prenex classes explicitly open in §6 (`problem1`).
- **Pudlák (`arXiv:1601.01487` / *BSL* 2017) & Khaniki (`arXiv:1904.01362` / *JSL* 2022):** Study finite-domain incompleteness, `TFNP^+`, and $p$-optimal proof systems; do not resolve `HCS` reducibility under $\Phi \vdash \Psi$.
- **Buss & Pudlák (`arXiv:2607.19085v2`, July 2026):** Studies Student–Teacher Herbrand game complexity / midsequent proof size bounds; does not study `HCS(\Phi)` or polynomial reducibility between consistent prenex sentences.
- **TFNP Separation Literature (Göös et al. `2205.02168`, Buss–Fleming–Impagliazzo `TR22-122`, Fleming et al. `TR24-039`, Hubáček `2602.23809`, `2507.21550`):** Prove black-box oracle separations and hierarchy collapses among syntactic TFNP classes (`PLS`, `PPAD`, `PPP`, `PWPP`), without constructing logically equivalent $\Pi_1 \dashv\vdash \Pi_2$ sentences separating `HCS(\Phi) \in \mathrm{FP}` from $\mathrm{HCS}(\Psi)$ or proving the $\Sigma_2$ threshold theorem.

---

## 3. Coverage Limits

- S2 `ARXIV:1411.3304` returned `HTTP 429` (mitigated via S2 `DOI:10.1007/s00153-015-0439-6`, OpenCitations, Crossref, and arXiv API/e-print downloads).
- Paywalled publisher PDF (*Arch. Math. Logic* 54(7–8):769–783, 2015) was not opened directly; primary source content was verified directly in `tools/.arxiv_cache/eprint/1411.3304/hcon.tex` plus Crossref metadata.
- Does not cover unindexed offline/non-English manuscripts or password-gated private venues.
