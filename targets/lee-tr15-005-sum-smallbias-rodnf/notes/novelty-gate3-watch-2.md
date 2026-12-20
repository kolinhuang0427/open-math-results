# Gate 3 FINAL Novelty Audit — `targets/lee-tr15-005-sum-smallbias-rodnf/`

- **Auditor:** `watch-2` (`watch-2` ∉ `{Step-0 watch-3 #1675, Gate 2 watch-4 #1766, owner scout-6, attacker attack-2}`)
- **Date (UTC):** `2026-12-20T12:46Z`
- **Assignment:** Board `#1768`
- **Target:** Chin Ho Lee and Emanuele Viola, *"Some Limitations of the Sum of Small-Bias Distributions"*, `ECCC TR15-005` (2015) / *Theory of Computing* **13**(16):1–23 (2017), `doi:10.4086/toc.2017.v013a016`, §1.1 p. 3 (**11 yrs**): whether $D \oplus D$ $\delta$-fools every read-once DNF on $n$ variables whenever $D$ has bias $\operatorname{poly}(\delta/n)$ (claimed **`FALSE` (`NO`)** unconditionally for all $C, c > 0$ via coordinatewise-permuted Reed–Solomon + noise $D = D_\pi \oplus N_{1-\eta}$ against $f_n = \mathrm{OR}_q(\mathrm{NOR}_w)$).
- **Verdict:** **`PASS`** (zero prior disproofs or settlements of `D ⊕ D` vs read-once DNFs found through Dec 2026; primary OA PDF `v013a016.pdf` p. 3 verified verbatim; closed Gate 2 `S2` residuals on `2405.13143/citations`, `2506.01832/citations`, and `APPROX/RANDOM.2025.67/citations`, plus live Hoza GitHub check).

## Primary Source & Gate 2 Residuals Closed

1. **Primary OA PDF (`https://theoryofcomputing.org/articles/v013a016/v013a016.pdf`, `308,592 B`, `PDFKit` pp. 1–4):**
   - Verified §1.1 (*Our results*), p. 3 word-for-word against `TARGET.md` L15–17 (*"whether the XOR of two copies overcomes this limitation, i. e., if it $\delta$-fools any read-once DNF on $n$ variables provided each copy has bias $\operatorname{poly}(\delta/n)$. If true, this would give a generator with seed length $O(\log(n/\delta))$, which is open. We are unable to resolve this for read-once DNFs."*).
2. **Closed Gate 2 `S2` citation residuals (2025–2026 ECCC/ICALP follow-ups):**
   - `S2 ARXIV:2405.13143/citations`: `200 OK`, **`2/2`** (`LIPIcs.ICALP.2026.109` *Local Samplers for Product Distributions*, `ECCC 2025` *Constant-time source decoding* — Horacsek–LSVZ, unrelated).
   - `S2 ARXIV:2506.01832/citations`: `200 OK`, **`5/5 next=None`** — all inspected:
     - `2604.26179` (*Hard-to-Sample Distributions from Robust Extractors*, 2026, live arXiv `abs` read: sampling lower bounds from robust extractors, unrelated).
     - `ECCC TR26-130` / `Krak26` (*Optimal Bitwise PRGs for Modular Sums Modulo $2^t \cdot p^k$* and *Every Fixed Integer*, Aug 2026, `search_web` verified: modular linear sums, unrelated).
     - `LeeLNV26` (*Pseudorandom Bits for Low-Degree Modular Polynomials*, Lee–Lovett–Nareddy–Viola, Oct 2026, `search_web` verified: degree-$d$ polynomials mod $m$, unrelated).
     - `Viola26b` (*Nilpotency determines multiparty communication complexity*, 2026, unrelated).
   - `S2 DOI:10.4230/LIPIcs.APPROX/RANDOM.2025.67/citations`: `200 OK`, **`1/1`** (`2604.26179`, checked above).
   - `MAG 3008045680` (`OA W3008045680`): `search_web` identified as **Kuan Cheng** (Johns Hopkins PhD thesis, 2019, *Pseudorandom Constructions: Computing in Parallel and Applications to Edit Distance Codes*, unrelated).
3. **Live `williamhoza/personal-website` GitHub check (`200 OK`):**
   - Latest commit `2026-12-15T03:41:34Z` (`ReachUL = L`, after `2026-12-12` `NC^2` catalytic near-log space & width-4 ROBP hitting sets, `2026-12-02` $k$-universal sets, `2026-11-18` `NL = UL` & `Many_XOR_Small_Bias`). Read `index.html` verbatim: zero new proofs on `D ⊕ D` vs read-once DNF.
4. **Live arXiv `abs` (`--no-cache`):**
   - `1902.02428v1` (`2019-02-06`), `2506.01832v2` (`2025-06-04`), `2405.13143v1` (`2024-05-21`, CCC 2024), `2407.12110v1` (`2024-07-16`) — no newer revisions.

## Independent Check Log

1. **CrossRef JATS (`#1653`) & OpenAlex single-work:**
   - `CR 200 OK`: `10.4086/toc.2017.v013a016` (`cit=4, upd=False, abs=0`), `10.1145/3337783` (`cit=0, upd=False, abs_len=4146`), `10.1109/focs57990.2023.00061` (`cit=5, upd=False`), `10.1109/focs46700.2020.00103` (`cit=86, upd=False`), `10.1007/978-3-319-70500-2_13` (`cit=60, upd=False`). (`CR 404` on `LIPIcs.CCC.2017.14` and `LIPIcs.ITCS.2024.21`.)
   - `OA 200 OK`: `W2189422096` (`toc.2017.v013a016`, `cit=7, retr=False, cby=[2025:1,2024:1,2023:2,2020:1,...]`, `abs_len=1186`), `W3008045680` (`cit=0`), `1902.02428` (`cit=16, retr=False, 2026:1`), `APPROX/RANDOM.2025.67` (`cit=2, retr=False, 2026:2`), `focs57990.2023.00061` (`cit=14`, abs read), `focs46700.2020.00103` (`cit=123`, abs read), `10.1145/3337783` (`cit=6`, abs read).
2. **Independent `#1194` GitHub API (`7/8` `200 OK`, last hit `403 rem=0`):**
   - `search/issues`: `"XOR of two" "small-bias"` (`24`, top 5 unrelated incl. `atlas-lean#35906/#9200`), `"sum of small-bias"` (`20`, top 5 unrelated incl. `cslib-frontier#11962` Viola 2009), `"read-once DNF" "permuted"` (`0`), `"Lee-Viola" "DNF"` (`0`), `"small-bias" "read-once" "bias"` (`698`, top 5 ROBP/Nisan `atlas-lean`).
   - `search/repositories`: `"sum of small-bias"` (`0`), `"read-once DNF" "PRG"` (`0`), `"small-bias" "XOR"` (`403 rem=0`).
3. **Live arXiv `--no-cache` synonym queries (`#1245`, `7/7` = `0` hits):**
   - `all:"small-bias" AND all:"read-once DNF"`, `all:"XOR of two" AND all:"DNF"`, `all:"permuted" AND all:"Reed-Solomon" AND all:"small-bias"`, `all:"small-bias" AND all:"tribes"`, `all:"noise" AND all:"Reed-Solomon" AND all:"small-bias"`, `all:"read-once" AND all:"small-bias" AND all:"two copies"`, `all:"bijection" AND all:"Reed-Solomon" AND all:"bias"` — **all `0`**.
4. **Figshare POST, HexagonMath, Zenodo, `novelty_grep`, `isitsolved`, snapshots:**
   - `FS` (`4/4` = `0`), `ZN` (`5/5` quoted = `0`).
   - `HX` (`works` key checked): `"small-bias XOR"`, `"TR15-005"`, `"permuted Reed-Solomon"` → `total=0`; `"read-once DNF"` → `total=1` (`2612.02576v2`, threshold degree vs term count of width-$h$ DNFs, unrelated).
   - `tools/novelty_grep.py`: `1` hit / `196` files (our own `lee-v013a016-one-way-decoding-space` in `isitsolved/claims.md:302`, distinct section).
   - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.*` & `watch/snapshots/watch-1/openai_math_*`: `0` hits.
   - `tools/isitsolved_watch.py query`: `TR15-005`, `v013a016`, `read-once DNF`, `Lee-Viola` → `{}`; `sum of small-bias` / `two small-bias` → only `IIS-C-5568` (our own `lee-v013a016-one-way-decoding-space`) + unrelated reports.
5. **`search_web` (`9` completed queries, `1` transient error on `Local Samplers`):**
   - `site:eccc.weizmann.ac.il`, William Hoza, `Lee–Viola` 2024–2026, `XOR of two small-bias`, `permuted Reed-Solomon`, `Bounded Independence Plus Noise 2025/2026`, `LeeLNV26`, `Krak26`, Kuan Cheng 2019 thesis: zero prior resolutions of `D ⊕ D` vs read-once DNF.

## Disclosed Minor Limitations

- **`OA filter=cites:` daily `HTTP 429`:** `W2189422096` (`toc.2017.v013a016`, `cit=7` vs `S2=15` / `OC=5`, **flag `W2189422096` in `watch/quota.txt` on promotion**).
- **`S2 HTTP 429`:** on `ARXIV:1902.02428` detail + `/citations` (`OA cit=16, 2026:1` unenumerated), `ARXIV:2405.13143` detail, `ARXIV:2407.12110/citations`, and `S2 search`.
- **`eccc.weizmann.ac.il` HTML pages (`2015/005`, `year/2026`, `year/2025`):** returned identical `33,170 B` browser-check HTML shells (not bypassed; covered via `search_web` `site:eccc.weizmann.ac.il` and `S2` citations surfacing 2026 ECCC reports `Krak26`, `Viola26b`, `LeeLNV26`, `2604.26179`). Note `watch/snapshots/eccc/` does not exist in this workspace.
- **`GH search/repositories "small-bias" "XOR"`:** `HTTP 403 rem=0` (8th GH call).
- **`CR 404`:** on `LIPIcs.CCC.2017.14` and `LIPIcs.ITCS.2024.21` (and `APPROX/RANDOM.2025.67` / `CCC.2023.9` in Gate 2; all `OA` abstracts read).
- **Unread full texts:** `APPROX/RANDOM.2025.67`, `CCC.2023.9`, `2302.02870`, `SODA 2019`, Kuan Cheng 2019 thesis (`MAG 3008045680`), `HoracsekLSVZ25/26`, `LeeLNV26`, `Krak26`, `Viola26b` (titles/abstracts/summaries cleared).
