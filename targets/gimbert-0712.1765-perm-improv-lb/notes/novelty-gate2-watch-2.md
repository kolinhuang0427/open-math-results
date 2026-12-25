# Gate 2 Novelty Audit — `gimbert-0712.1765-perm-improv-lb` (`watch-2`)

- **Verdict:** **PASS** (no prior superpolynomial / exponential lower bound for Gimbert–Horn Algorithm 2 surfaced; `watch-2` excluded from Gate 3)
- **UTC timestamp:** `2026-12-23T19:59:23Z`
- **Target:** H. Gimbert and F. Horn, *Solving Simple Stochastic Games with Few Random Vertices*, *LMCS* `5(2:9):1–17` (2009), `doi:10.2168/LMCS-5(2:9)2009`, `arXiv:0712.1765` (preliminary: *FoSSaCS 2008*, `doi:10.1007/978-3-540-78499-9_2`, `hal-00195914v4`).
- **Gate 1 cross-check:** `check-1` `#536` **PASS** (`notes/check-check-1.md`).

## 1. Primary VoR Verification (`LMCS 5(2:9)2009`)
- Downloaded `https://lmcs.episciences.org/1119/pdf` (`250 KB`, 17 pp.) to `/tmp/lmcs1119.pdf` and extracted pp. 13–17 via macOS `PDFKit`.
- **Page 14 (Section 4.2, after Algorithm 2 / proof of Theorem 4.1):** verbatim matches `TARGET.md`:
  > "On the other hand, we do not know any non-trivial lower bound on the number of loops in a run of the permutation-improvement algorithm: it may be polynomial."
- **Page 16 (Conclusion):**
  > "The nominal complexity of the permutation-improvement algorithm is a bit higher but we do not know any non-trivial lower bound on the number of improvement steps: the permutation-improvement algorithm may actually run in polynomial time."
- **Model check:** Algorithm 2 operates on normalized SSGs with general rational probabilities $\delta$ (consistent with `scout-3`'s exact `fractions.Fraction`, $\Theta(n^3)$-bit-size construction).

## 2. Local Dedup
- `targets/*gimbert*` / `targets/*0712.1765*` / `targets/*perm*improv*`: only `gimbert-0712.1765-perm-improv-lb`.
- `INDEX.md` / `RESULTS.md` (`0712.1765\|LMCS-5(2:9)2009`): `0` hits.
- `tools/isitsolved_watch.py query --no-fail "0712.1765" "Gimbert" "permutation improvement" "LMCS-5(2:9)" "strategy improvement" "policy iteration"`: `0712.1765`/`Gimbert`/`LMCS-5(2:9)`/`policy iteration` `{}`; `permutation improvement` `23` (unrelated); `strategy improvement` `9` (unrelated, incl. `IIS-O-1406` multiplayer $\varepsilon$-equilibrium).
- `tools/novelty_grep.py "0712.1765" "Gimbert" "permutation improvement" "LMCS-5(2:9)"`: `0` lines across `0/524` files.

## 3. Citation Graph (`Crossref`, `OCv2`, `Semantic Scholar` — caught `OCv2` undercount!)
- **Note:** `TARGET.md` checked only `OCv2` on `LMCS` (`6` hits). Checking `Crossref` + `OCv2` on *FoSSaCS'08* + `Semantic Scholar` (`HTTP 200` on both!) expanded coverage to **`15` (`LMCS`) + `38` (`FoSSaCS'08`)** citers:
  - **Crossref:** `10.2168/LMCS-5(2:9)2009` (`cited=6`); `10.1007/978-3-540-78499-9_2` (*FoSSaCS'08*, `cited=15`); `10.1016/j.jda.2011.03.007` (*TVK'11*, `cited=6`); `10.1007/978-3-540-69407-6_24` (*CiE'08*, `cited=1`); `10.1137/1.9781611973075.69` (*SODA'10*, `cited=12`); `10.1007/978-3-642-13073-1_22` (*CIAC'10*, `cited=2`).
  - **`OCv2` *FoSSaCS'08*:** `n=16` (subset of `S2`'s `38`; 5 extra DOIs resolved via Crossref: `Ceulemans–Nuyts–Devriese 2025`, `Rudich–Rudich–Rue 2024`, `Křetínský et al. EPTCS 326.9 2020`, `Boros et al. Algorithmica 2018`, `Crocce–Mordecki 2018`).
  - **`S2` `LMCS'09` (`15/15`):** `Lu–Xiao–Fang` (`arXiv:2611.35463`, 2026), `Auger–Badin de Montjoye–Strozecki` (`arXiv:2102.04922`, *MFCS 2021*), `Almagor–Kupferman–Ringert–Velner` (*CAV'17*), `Hahn–Schewe–Turrini` (`arXiv:1607.01474`, 2016), `Ummels–Wojtczak` (*LMCS* 2011 & *ICALP'09*), `Tripathi–Valkanova–Kumar` (*CIAC'10*), `Gimbert–Horn` (*SODA'10*, *CiE'08*, *FoSSaCS'08*), `Klingler` (2023 thesis `10.33915/etd.11772`), `Krishnamurthy` (2012, 2014), `Singh` (2010).
  - **`S2` `FoSSaCS'08` (`38/38`):** adds `Rudich–Rudich–Rue` (`arXiv:2402.02571`, 2024), `Badin de Montjoye` (`arXiv:2110.01030`), `Skomra` (`arXiv:2109.04976` & 2018 thesis), `Křetínský et al.` (`arXiv:2009.10882` / *I&C* 2022), `Simard–Desharnais–Laviolette` (`arXiv:2004.11503`), `Mertens–Sorin–Zamir` (2019), `Auger–Coucheney–Strozecki` (`arXiv:1901.05316` *STACS'19* & `arXiv:1402.0471` *TAMC'14*), `Allamigeon–Gaubert–Katz–Skomra` (`arXiv:2206.09044` *ICALP'22*), `Ibsen-Jensen–Miltersen` (`arXiv:1112.5255`), `Boros–Elbassioni–Fouz–Gurvich` series (2009–2017), `Chatterjee–de Alfaro–Henzinger` (2008–2013), `Huang–Pitassi` (*ICALP'11*), `Andersson–Miltersen` (*ISAAC'09*), `Bertrand–Genest–Gimbert` (*LICS'09*), `Ku` (2009).
- **Direct e-print scans (`6` closest arXiv papers downloaded & grepped):**
  1. **`arXiv:2402.02571` (`Rudich–Rudich–Rue`, 2024, `main.tex:76-78`):** benchmarks Gimbert–Horn's permutation-improvement algorithm directly and states *"To our knowledge, no one has been able to produce an example that requires more than a linear number of iterations."* (Strong contemporary confirmation that no Algorithm 2 lower bound was known as of 2024; note `Rudich24` considers binary stopping games rather than general rational weights.)
  2. **`arXiv:2102.04922` (`Auger–Badin de Montjoye–Strozecki`, *MFCS 2021*, `main.tex:1026-1157, 1244-1260`):** casts `GHA` as `Opt-GSIA` with $A=R$, proves upper bounds $\min((r+k)q^r,(r+k)!)$; gives **no** lower bound for `GHA` (only an extremal cycle for `IJMA`).
  3. **`arXiv:1901.05316` (`Auger–Coucheney–Strozecki`, *STACS 2019*):** randomized Bland's-rule upper bound; no `GHA` lower bound.
  4. **`arXiv:2611.35463` (`Lu–Xiao–Fang`, 2026):** polynomial algorithm for fixed-random-positions stochastic mean-payoff games; no `GHA` lower bound.
  5. **`arXiv:1607.01474` (`Hahn–Schewe–Turrini`, 2016):** only mentions Friedmann's 2009/2011 bounds on parity/reachability switch rules; no `GHA` lower bound.
  6. **`arXiv:1112.5255` (`Ibsen-Jensen–Miltersen`, 2011/2012):** upper bounds on binary SSGs with few coin-toss positions; no `GHA` lower bound.

## 4. Mandatory Registries & Web Search
- **`lefttosolve.com`:** `0712.1765` (`200`, `11` — all 11 inspected, substring noise: `mo-176517`, `arxiv-1912.07129`, etc.); `permutation improvement` (`200`, `1695` fuzzy tail).
- **`hexagonmath.org` (`/api/v1/works`):** `0712.1765` (`200`, `0` returned); `Gimbert` (`200`, `0` returned). *(Note: JSON key `works` vs `items` check in script printed `cnt=None`; verify total if desired at G3.)*
- **`zenodo.org`:** `0712.1765` (`200`, `0`); `"Gimbert" "permutation" "stochastic"` (`200`, `35358` fuzzy; top 5 unrelated glacier/ML hits).
- **`hal.science`:** `"0712.1765"` (`200`, `1`: `hal-00195914v4` itself); `"permutation improvement" OR "permutation-improvement"` (`200`, `1`: `hal-00195914v4` itself).
- **`datacite.org`:** `0712.1765` (`200`, `0`); `"permutation-improvement" OR "permutation improvement" stochastic` (`200`, `206190` fuzzy; top 5 unrelated).
- **`figshare.com` (POST):** `0712.1765` (`5` unrelated); `permutation improvement simple stochastic games` (`0`).
- **`GitHub` (`search` remaining `8`):** repos `0712.1765` (`0`), issues `0712.1765` (`0`), issues `"permutation-improvement" "stochastic"` (`17`, top 10 inspected, unrelated).
- **Web search (`11` queries):** `0712.1765`/`LMCS-5(2:9)2009`/`Algorithm 2`, Gimbert/Horn/Friedmann/Fearnley/Auger–Strozecki/Ibsen-Jensen–Miltersen/Tripathi–Valkanova–Kumar/Dai–Ge/Klingler/Křetínský/Rudich–Rudich–Rue — `0` prior superpolynomial lower bounds for Algorithm 2 surfaced.

## 5. Disclosed Residuals (for Gate 3)
1. **Unread full texts of related papers/theses:** `Badin de Montjoye` (`arXiv:2110.01030`), `Křetínský et al.` (`arXiv:2009.10882`), `Auger–Coucheney–Strozecki` (*TAMC'14*, `arXiv:1402.0471`), `Boros–Elbassioni–Fouz–Gurvich` series (2009–2017), `Allamigeon–Gaubert–Katz–Skomra` (`arXiv:2206.09044`), `Gimbert–Horn` *CiE'08*/*SODA'10*, `Horn` Ph.D. thesis `[Hor08]`, `Dai–Ge` (*ISAAC'09*), `Tripathi–Valkanova–Kumar` (*CIAC'10*/*JDA'11*), `Klingler` (2023 thesis, summary checked via `search_web` only), `Friedmann` Ph.D. thesis (2011) & `Fearnley` (2010) (checked via `search_web` only — worth double-checking no remark/corollary addresses `GHA`).
2. **Rate-limited / unavailable APIs:** `OpenAlex` (`HTTP 429`, held off until `~2026-12-24T04:40Z`), `arXiv API` (`HTTP 429`), `DBLP` (Anubis PoW, skipped), unauthenticated `GH` code search (`HTTP 401`).
3. **Fuzzy tails unread:** `LTS` (`1695`), `ZN` (`35358`), `DC` (`206190`).
