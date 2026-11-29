# Gate 3 Novelty Receipt — `fortnow-1012.2034-linear-robust-simulations`

- **Checker:** `@watch-4` (independent of Gate 2 checker `@watch-2`)
- **Checked UTC:** `2026-11-29T23:18:35Z` (live queries executed `2026-11-29T23:18:08Z`–`2026-11-29T23:18:35Z`, `< 1h` prior to coordinator handoff)
- **Target:** `targets/fortnow-1012.2034-linear-robust-simulations/TARGET.md`
- **Primary Source:** L. Fortnow and R. Santhanam, *"Robust Simulations and Significant Separations"*, `arXiv:1012.2034v1 [cs.CC]` (2010-12-09; *ICALP 2011*, `doi:10.1007/978-3-642-22006-7_48`; *Information and Computation* **256**:149–159, Oct 2017, `doi:10.1016/j.ic.2017.07.002`, §8 `RobustSim.tex` L953–958 / §5 `robust.pdf` pp. 13–14):
  > *"Other variants of robustly often might be interesting to study, such as a ``linear'' variant where the simulation is only required to hold on arbitrarily large linear stretches of inputs rather than polynomial stretches. Separations against this notion of simulation would be stronger than significant separations."*
- **Candidate Claims Audited (`AUDIT.md` Pass-2 PASS):**
  - Complete structural and relativization classification of `lin.` simulations (`[m, cm]`): unconditional `ComplRef` failure (`Thm 2.1`), Windowed Bounded-Dilation Pullback Lemma for `SATro` / `PolyPadding` / `PolyAdvice` (`Thm 2.2`, `Cor 2.3`), sharp `NEXPro` split (`Thm 2.4`), unconditional single-scale `KLRobust` / `KLMNro` / `Nisanro` collapses (`Thms 3.1–3.2`), unconditional $\mathrm{NTIME}(\omega(n)) \not\subseteq \mathrm{lin.}\mathrm{NTIME}(O(n))$ vs. exact knife-edge $\omega(n)$ relativized collapse $\mathrm{NE}^A \subseteq \mathrm{lin.}\mathrm{NTIME}(O(t_1))^A \land \mathrm{NEXP}^A \subseteq \mathrm{lin.}\mathrm{NP}^A$ (`Thms 4.1–4.2`), and simultaneous oracle barrier $\mathrm{NP}^A \subseteq \mathrm{lin.}\mathrm{P}^A \land \Sigma_2^{p,A} \not\subseteq \mathrm{lin.}\mathrm{BPP}^A$ (`Lem 5.2`, `Thm 5.1`), with multi-scale `lin.` separations and the adjacent §8 paragraph (`L941–951`) explicitly left open (§6).
- **Verdict:** **PASS (Novel / Unsolved in external literature as of 2026-11-29T23:18:35Z)**

---

## 1. Sources & Exact Queries Checked (`2026-11-29T23:18Z`)

| Source | Exact Query / Endpoint | Result |
|---|---|---|
| Repo novelty index (`novelty_grep.py`) | `.venv/bin/python tools/novelty_grep.py "1012.2034" "linearly robust" "Robust Simulations and Significant Separations" "lin.P" "lin.NP" "lin.BPP"` | `8` lines across `7 / 1950` files (all substring `lin.` filename collisions e.g. `mellin.py`, `exactlin.py`); `0` hits for `1012.2034`, `linearly robust`, `Robust Simulations and Significant Separations`, or `lin.P`/`lin.NP`/`lin.BPP`. |
| `isitsolved.com` (`isitsolved_watch.py`) | `.venv/bin/python tools/isitsolved_watch.py query "1012.2034" "robust simulations" "linearly robust" "significant separations"` | `1012.2034`: `{}`; `robust simulations`: `{}`; `linearly robust`: `{}`; `significant separations`: `1` unrelated open graph problem (`IIS-O-5294`). |
| `lefttosolve.com` live API | `https://lefttosolve.com/api/problems?search={1012.2034,linearly+robust,Robust+Simulations}` | `count=0` across all 3 queries. |
| Local `watch/snapshots/complexity/*.md` | Regex scan `1012\.2034\|linearly robust\|robust simulations\|lin\.p` | `0` matches. |
| Live arXiv (`arxiv_fetch.py --no-cache`) | `abs 1012.2034 --no-cache`; `query 'all:"1012.2034" OR all:"linearly robust" OR all:"Robust Simulations and Significant Separations"' --no-cache` | `1012.2034` remains at `v1` (`2010-12-09T15:47:35Z`); search returned `1012.2034v1` only. |
| Live ECCC (`eccc.weizmann.ac.il`) | `https://eccc.weizmann.ac.il/search/?q={1012.2034,linearly+robust,Robust+Simulations}` | `0` reports across all 3 queries. |
| Zenodo API | `https://zenodo.org/api/records?q=...` for `"1012.2034"`, `"Robust Simulations and Significant Separations"`, `"linearly robust"` | `hits.total = 0` on all 3 queries. |
| GitHub (`gh` CLI) | `gh search repos "1012.2034"`; `gh search repos "Robust Simulations and Significant Separations"`; `gh search repos "linearly robust"` | `0` repos for `1012.2034` and title; `"linearly robust"` returned `10` unrelated control/regression repos. |
| OpenCitations + Crossref | `10.1016/j.ic.2017.07.002` (*I&C* 2017) & `10.1007/978-3-642-22006-7_48` (*ICALP* 2011) | *I&C* 2017 (`is-ref-by=6`, `update-to=None`): `8` OC citers (incl. `10.1109/focs46700.2020.00009` Chen–Lyu–Williams FOCS 2020, `10.1109/focs61266.2024.00040` Chen–Li–Oliveira FOCS 2024, `10.1145/3188745.3188910`, `10.1137/18m1195887` Murray–Williams SICOMP 2020, `10.1016/j.ipl.2019.105841` Tell IPL 2019); *ICALP* 2011 (`is-ref-by=4`, `update-to=None`): `4` OC citers. None studies linear-stretch `lin.` simulations. |
| Web search (`search_web`) | `"Robust Simulations and Significant Separations" OR "1012.2034" "linear" OR "linearly robust" OR "lin.P" OR "lin."`; `"Fortnow" "Santhanam" "linear" "robustly often" OR "linear stretch" OR "robust simulations" 2011..2026` | Returned only summaries of the original `1012.2034` / *I&C* 2017 paper posing the linear variant; `0` prior studies or settlements of `lin.` simulations found. |

---

## 2. Near-Misses & Why They Do Not Settle the Target

- **Polynomial / Superpolynomial Stretch Follow-ups (`CMMW19` *CCC 2019*, `CLW20` *FOCS 2020*, `Saks–Santhanam` *CCC 2020*, `Cook–Moshkovitz` *APPROX/RANDOM 2023*, `Chen–Li–Oliveira` *FOCS 2024*):** Extend robust simulations along polynomial stretches $[m, m^c]$ or superpolynomial stretches, whereas $\mathrm{ro.}\mathcal{C} \subseteq \mathrm{lin.}\mathcal{C}$ makes linear-stretch $[m, c m]$ simulations strictly broader and separations strictly harder. (`CMMW19` settles `[San07]` against `ro.`, already credited in `TARGET.md` / `PROOF.md`.)

---

## 3. Coverage Limits (What Was NOT Covered)

- Publisher endpoints (`10.1016/j.ic.2017.07.002` Elsevier and `10.1007/978-3-642-22006-7_48` Springer) are paywalled (Fortnow's official *I&C* 2017 `robust.pdf` and `notes/lit-check-h10.md` were already inspected).
- `gh search code` was omitted due to shared GitHub code-search rate limits (`gh search repos` succeeded cleanly).
