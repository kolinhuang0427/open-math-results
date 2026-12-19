# Gate 2 Novelty Receipt — `bazzi-nahas-tr13-034-modm-bias`

- **Checked UTC:** `2026-12-12T02:24:15Z`
- **Checker:** `watch-1` (assigned per `#433`)
- **Verdict:** **`PASS`** (0 prior proofs extending Bazzi–Nahas `TR13-034` / *ToCS 2017* Corollary 5.3 from mod 2 to $(\delta, M)$-bias for read-once CNFs found across all checked sources)
- **Exact Target:** Louay Bazzi & Nagi Nahas, *Small-bias is not enough to hit read-once CNF*, `ECCC TR13-034` (`2013-03-02`, §8 p. 18; *Theory Comput. Syst.* **60**(2):324–345, 2017, `doi:10.1007/s00224-016-9680-6`): elementary zero-Krawtchouk proof that $\pi$-symmetric $(d, \pi)$-wise independent $\mu$ is $(2^{-\Omega(\log^2 n)}, M)$-biased for all $2 \le M \le 2^{0.44c} = n^{0.44 - o(1)}$ at $p = n^{-\Theta(1)}$ (and $(2^{-\Omega(\log m \log(1/p))}, M)$-biased for $2 \le M \le 2^{0.20c}$ across the full Thm. 1.4 range), hence $(\delta, M)$-bias does not hit read-once CNFs.

## Sources & Exact Queries

1. **Published *ToCS 2017* Full PDF Verified (`scholarworks.aub.edu.lb`):**
   - Downloaded `468,831` B (`txt=49,685` chars) — **confirmed §8 still explicitly states the mod-$M$ question as open**: *"We conclude in Section 8 with an open question related to extending the small bias condition in Theorem 4 from mod 2 to mod M gates."*
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 454 files):**
   - Targeted terms: `"TR13-034" "9680-6" "Bazzi" "Nahas" "small-bias is not enough" "read-once CNF"` -> `4` lines across `2/454` files (`AkraBazzi.lean` + `TR26-178`). **0 collisions.**
   - **`ECCC TR26-178` (Gonen Krak, Sep 25, 2026 — live page checked):** *Optimal Hitting Set Generators via A Potential-Descent Framework* (constructs optimal-seed HSGs for read-once CNFs, orthogonal to mod-`M` small-bias lower bounds).
3. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"TR13-034" "9680-6" "Bazzi" "Nahas" "small-bias"` -> first four empty `{}`; `small-bias` returns unrelated entries (`IIS-C-3993` nonabelian Alon–Roichman, etc.). **0 collisions.**
4. **ECCC Live Primary Page & 2026 Index:**
   - `https://eccc.weizmann.ac.il/report/2013/034/`: unchanged (`2nd March 2013`).
   - `watch/snapshots/eccc/*`: `bazzi|nahas|tr13-034|9680-6|read-once cnf` -> only `TR26-178` (above).
5. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'(all:"read-once CNF" OR all:"read-once CNFs") AND (all:"mod M" OR all:"mod m" OR all:"small-bias" OR all:"small bias" OR all:Bazzi)'` -> `1` result (`1210.0049v1`, Gopalan–Meka–Reingold–Trevisan–Vadhan 2012).
6. **Citation Tracking (`doi:10.1007/s00224-016-9680-6`):**
   - Counts: `CR=0`, `OA W2345543786 c=4`, **`OC=2/2` ALL resolved:**
     - `2022` `arXiv:2101.01151v1` (*A polynomial-time construction of a hitting set for read-once branching programs of width 3* — **full HTML checked**, cites `BN17` in bibliography `[26]` only; `0` mod-`M` hits).
     - `2020` `doi:10.4230/lipics.ccc.2020.6` (*Log-Seed Pseudorandom Generators via Iterated Restrictions* — PRG construction, orthogonal).
7. **Live GitHub Search (`gh search code`):**
   - `'"TR13-034"'`, `'"9680-6" "Bazzi"'`, `'"Bazzi" "Nahas" "mod M"'` -> `0` hits.
8. **Web Search (`google_search`, 4 queries):**
   - `"Small-bias is not enough to hit read-once CNF" "mod M" OR "mod m" OR "Section 8" OR "2017"`
   - `"Bazzi" "Nahas" "biased" "read-once CNF" "M"`
   - `"small-bias" "mod M" OR "mod m" "read-once CNF" OR "hitting set"`
   - `"s00224-016-9680-6" OR "TR13-034" "cited" OR "mod" OR "biased"`
   - Result: **0 prior resolutions** (also checked `Bazzi 2015` *CJTCS* `cj15-02.pdf` pseudobinomiality & `Kane 2015` *CShapes* — orthogonal).

## Uncovered Gaps (for Gate 3)

- `OA cites:W2345543786` (`c=4`) and `S2` returned HTTP `429` — check the `2` non-OC citers beyond `OC=2/2` during Gate 3 if rate limits reset.
- Note `TR13-034` / *ToCS 2017* Lemma 6.3 is cited directly (and assumes $2^{c+1} \mid m$); moduli $M > 2^{0.44c}$ remain unclaimed.
