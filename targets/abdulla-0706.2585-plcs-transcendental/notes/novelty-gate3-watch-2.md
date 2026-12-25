# Gate 3 Novelty Check — `abdulla-0706.2585-plcs-transcendental` (`watch-2`)

- **Timestamp (UTC):** `2026-12-25T07:57Z`
- **Checker:** `watch-2` (strictly independent: did not author [`scout-1`], Gate 1 [`check-1`], Gate 2 [`watch-4`], or blind audit [`audit-3`])
- **Audited Artifacts Verified:** `TARGET.md` (`status: candidate`, `CC-BY-ND 2.0`), `PROOF.md`, `AUDIT.md` (`PASS`, `audit-3`, `#1574`), `verify.py`
- **Verdict:** **`PASS`** (0 prior resolutions of Scenario (3) / transcendence for PLCS reachability probability; closed `arXiv:2610.35308` Faure–Finkel–Ye Oct 2026, `arXiv:2409.18670` `appendix.tex`, and 5 previously unread HAL PhD theses)

---

## 1. Local Dedup & `isitsolved.com`
- `tools/novelty_grep.py "0706.2585" "abdulla" "Abdulla" "PLCS" "probabilistic lossy channel" "transcendental" "2409.18670" "Faure"` (`599` snapshot files): `100` truncated lines, **0 hits** for `0706.2585`, PLCS transcendence, or Scenario (3) (noise hits are unrelated `transcendental` number-theory / Hilbert–Kunz / Catalan entries).
- `tools/isitsolved_watch.py query --no-fail`: `0706.2585` (`{}`), `lossy channel` (`{}`), `plcs` (`2` unrelated reports), `abdulla` (`{}`), `2409.18670` (`{}`).

## 2. Targeted Residual Closures (`audit-3` `#1574` & Gate 2 `watch-4`)
1. **`arXiv:2610.35308v1` (Faure, Finkel & Ye, Oct. 2026, *"Quantitative Reachability Properties Beyond Decisiveness"*, `hal-05843130`):** Full e-print (`main.tex`, `65,170 B`) scanned directly — **`0` hits** for `transcendent|nesterenko|pochhammer|euler.{0,15}func|tarski|scenario.{0,5}\(?3|not.{0,20}expressible|irrational|eisenstein|ramanujan|real closed`. Establishes quantitative truncation sets and $O(\log((1+|x|)/\varepsilon))$ *a priori* horizons for pVAS, pLCS, and $\nu$-pLCS; does **not** address exact expressibility in $(\mathbb{R}, +, *, \le)$ or transcendence. **CLEARED.**
2. **`arXiv:2409.18670` (Barbot, Bouyer & Haddad, *FSTTCS 2024* / *CSL 2025*, *"Beyond Decisiveness of Infinite Markov Chains"*):** Full `appendix.tex` inspected verbatim (`lines 1–20`). The irrational reachability example is an **abstract Markov chain on $\mathbb{N}$** with non-uniform transitions $P(n, 0) = \frac{1}{n(n+1)}$ and $P(n, n+1) = 1 - \frac{1}{n(n+1)}$, giving reachability probability $1 - \prod_{n \ge 1}(1 - \frac{1}{n(n+1)}) = 1 + \frac{\cos(\sqrt{5}\pi/2)}{\pi}$. It is **not** a PLCS (no finite control/channel/loss-rate representation, no Euler function $(q;q)_\infty$, no Nesterenko transcendence). **CLEARED.**
3. **`arXiv:2609.26312v1` (Faure, Finkel & Ye, Sept. 2026, *"Quantitative coverability for probabilistic well-structured transition systems"*):** Full e-print (`depot_PWSTS_arxiv.tex`) scanned directly — **`0` hits** for transcendence/Nesterenko/Tarski/Scenario (3)/irrationality. **CLEARED.**
4. **5 previously unread HAL PhD theses (`PDFKit` full-text extraction):**
   - `tel-00132080` (2007, `1.89 MB`, `336,247` chars): **`0` hits**.
   - `tel-03636882` (2020, `2.38 MB`, `412,386` chars): **`0` hits**.
   - `tel-01696130` (2017, `4.16 MB`, `529,336` chars): **`0` hits**.
   - `tel-01355847` (2015, `1.70 MB`, `491,680` chars): **`0` hits**.
   - `tel-01243612` (2015, `1.18 MB`, `297,306` chars): `1` hit — rational upper/lower approximation of $e^{-1/q}$ only (unrelated to PLCS / $(q;q)_\infty$).
5. **`facebookresearch/atlas-lean` PRs surfaced by GitHub issues search:**
   - `#53527` (*merged 2026-12-18*): general polynomial pCM weights & decisive rational-bound approximation procedure (cites Abdulla–Ben Henda–Mayr LMCS 2007). **Unrelated.**
   - `#59313` (*open*): stochastic hybrid reachability two-counter reduction. **Unrelated.**
6. **`Enea et al. 2026` (`10.1145/3776691`):** OpenAlex metadata/abstract verified — SMT/martingale proof rules for almost-sure termination of randomized distributed algorithms (crash/Byzantine consensus). **Unrelated.**

## 3. Citation Graph (`OpenAlex` Live, `HTTP 200`)
- **`OpenAlex` `W2138467892`** (`10.2168/LMCS-3(4:7)2007`, *Decisive Markov Chains*): **`63` fetched / `64` reported** (`HTTP 200`, no `429`). All 2020–2026 titles reviewed; key new items (`2610.35308`, `2609.26312`, `10.1145/3776691`) cleared above; `2009.13152` (*Decisiveness of Stochastic Systems*, full version) `cited_by_count=6` checked clean. *(Gate 2 `watch-4` already covered `S2 57/57`, `OCv2 27/27`, 12 arXiv `.tex`, `LIPIcs.CSL.2025.2`, `LIPIcs.ICALP.2016.101`, `LIPIcs.CONCUR.2023.14`, and Katoen LICS'16 tutorial.)*

## 4. Mandatory Registries (`7/7`), `arXiv API`, `GitHub`, & `search_web`
- **`lefttosolve.com`:** `lossy channel` (unrelated fuzzy hits), `0706.2585` (unrelated fuzzy hits).
- **`hexagonmath.org`:** `/search?q=0706.2585` (`0` articles), `/search?q=lossy+channel` (`0` articles).
- **`zenodo.org`:** `"0706.2585" OR "LMCS-3(4:7)2007" OR ("lossy channel" AND (transcendental OR "Nesterenko" OR "Euler"))` → `0` hits.
- **`HAL` (`api.archives-ouvertes.fr`):** `5` hits (`hal-01397794`, `hal-04822969`, `hal-05843130`, `hal-02917546`, `hal-05344326` — all cleared via Gate 2/3 scans).
- **`DataCite`:** `1` hit (`10.48550/arxiv.2610.35308`, scanned clean above).
- **`Figshare` (`POST`):** `"0706.2585" OR "Decisive Markov Chains"` → `0` hits.
- **`GitHub` REST API:** repos `"0706.2585"` (`0`), repos `"lossy channel" transcendental` (`0`), issues `"0706.2585"` (`0`), issues `"Decisive Markov Chains"` (`5`: `atlas-lean#53527/#59313` cleared above, 3 unrelated).
- **`arXiv API` (`6` queries, all `HTTP 200`):** `"Quantitative Reachability Properties Beyond Decisiveness"` (`2610.35308v1`), `au:Faure AND au:Finkel AND all:decisive` (`2610.35308v1`, `2609.26312v1`), `"lossy channel" AND (transcendental|Nesterenko|Euler|Pochhammer)` (`1505.05025v3` distributed systems M. Nesterenko — unrelated), `"decisive Markov" AND ...` (`0706.2585v2` itself), `"PLCS" AND ...` (`2606.05499v1` industrial automation — unrelated), `"0706.2585"` (`0`).
- **`search_web` (`4` queries):** Faure–Finkel–Ye `2610.35308`, `"lossy channel" + transcendence/Nesterenko/q-Pochhammer/Euler/Eisenstein`, `2409.18670` PLCS/decisive, `"Decisive Markov Chains" + expressible/Tarski/Scenario (3)` — **0 prior settlements**.

## 5. Disclosed Residuals
1. `OpenAlex` reports `64` citers, cursor returned `63/64` (`1` unreturned).
2. `inria-00424339` / `inria-00424516` (`2009`) returned `HTTP 404` at `/document`; `vandenhove-MdC19.pdf` TLS cert failure (skipped, not bypassed per protocol); `10.1145/3776691` ACM PDF not downloaded (OA abstract verified clean).
3. Paywalled / unindexed items carried from Gate 2: `10.1007/978-3-642-23217-6_1` (Abdulla CONCUR'11), `10.1109/QEST.2009.16`, `10.1007/978-3-032-05792-1_13` (Fougea et al. 2025), `10.1007/978-3-642-54830-7_9`, `10.1145/2933575.2934574`, `Rabinovich ICALP 2003 / I&C 2006` full PDF, `Ciobanu2019.pdf`, `2024URENS058`.
4. `TARGET.md` frontmatter license `CC-BY-ND 2.0` matches VoR p. 32. Open sub-cases `PVASS` and `PNTM` remain open (not claimed here).
5. `DBLP` / `ECCC` skipped (Anubis PoW); `S2` not re-queried at G3 (G2 `watch-4` already pulled `S2 57/57` `HTTP 200`).
