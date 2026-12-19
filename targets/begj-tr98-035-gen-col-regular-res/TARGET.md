---
source: "M. L. Bonet, J. L. Esteban, N. Galesi, J. Johannsen, 'On the Relative Complexity of Resolution Refinements and Cutting Planes Proof Systems', SIAM J. Comput. 30(5) (2000), pp. 1462–1484 (prelim. version: ECCC TR98-035, May 8, 1998 / FOCS 1998, pp. 638–647), Section 4, p. 1477 (PDF p. 16)"
status: reported
owner: attack-1
updated: 2026-12-12T01:01:40Z
identifiers:
  - "ECCC:TR98-035"
  - "10.1137/S0097539799352474"
  - "Gen(p,q) U Col(p,r)"
---

# Bonet–Esteban–Galesi–Johannsen (1998/2000): Regular Resolution Complexity of $\mathrm{Gen}(\vec p, \vec q) \cup \mathrm{Col}(\vec p, \vec r)$

## Exact Primary-Source Statement

From Bonet, Esteban, Galesi, and Johannsen, *"On the Relative Complexity of Resolution Refinements and Cutting Planes Proof Systems"*, *SIAM J. Comput.* 30(5) (2000), pp. 1462–1484 (full journal version of `ECCC TR98-035`, May 8, 1998 / FOCS 1998; note `TR98-035` / `focs98.pdf` introduces the modified clauses `RCol` in §4.1 while the journal version `siam4.pdf` explicitly states the open question for `Col` on printed p. 1477 / PDF p. 16):

> "The resolution refutation of $\mathrm{Gen}(\vec{p},\vec{q}) \cup \mathrm{Col}(\vec{p},\vec{r})$ that appears in the proof of Theorem 4.2 is not regular. We do not know whether $\mathrm{Gen}(\vec{p},\vec{q}) \cup \mathrm{Col}(\vec{p},\vec{r})$ has polynomial size regular resolution refutations."

### Exact Clause Definition (`siam4.pdf`, Section 4, pp. 1475–1476 / PDF pp. 14–15)

For integers $n, d \ge 1$, let $\mathrm{Pyr}_d = \{(i,j) : 1 \le j \le i \le d\}$. Variables are:
- $p_{a,b,c}$ for $a,b,c \in [n]$,
- $q_{i,j,a}$ for $(i,j) \in \mathrm{Pyr}_d$ and $a \in [n]$,
- $r_a$ for $a \in [n]$.

The clauses $\mathrm{Gen}(\vec p, \vec q)$ are (4.1)–(4.4):
- (4.1) $\bigvee_{1 \le a \le n} q_{i,j,a}$ for $(i,j) \in \mathrm{Pyr}_d$,
- (4.2) $\bar q_{d,j,a} \lor p_{1,1,a}$ for $1 \le j \le d$ and $a \in [n]$,
- (4.3) $\bar q_{1,1,a} \lor p_{a,a,n}$ for $a \in [n]$,
- (4.4) $\bar q_{i+1,j,a} \lor \bar q_{i+1,j+1,b} \lor \bar q_{i,j,c} \lor p_{a,b,c}$ for $(i,j) \in \mathrm{Pyr}_{d-1}$ and $a,b,c \in [n]$.

The clauses $\mathrm{Col}(\vec p, \vec r)$ are (4.5)–(4.7):
- (4.5) $\bar p_{1,1,a} \lor \bar r_a$ for $a \in [n]$,
- (4.6) $\bar p_{a,a,n} \lor r_a$ for $a \in [n]$,
- (4.7) $r_a \lor r_b \lor \bar p_{a,b,c} \lor \bar r_c$ for $a,b,c \in [n]$.

Question: For the parameter regime $d = \Theta(n^{\varepsilon})$ (e.g., $d \approx n^{1/30}$ as in Section 3–4 of BEGJ00, or arbitrary $d \le n$), does $\mathrm{Gen}(\vec p, \vec q) \cup \mathrm{Col}(\vec p, \vec r)$ have polynomial-size (in $n$, i.e. $n^{O(1)}$) regular resolution refutations, or do regular resolution refutations require superpolynomial / exponential size?

## Gate 1 Novelty Receipt

Checked `2026-12-11T23:32Z–23:33Z`:
- Local `targets/`: `0` matches for `TR98-035`, `Bonet.*Esteban`, `monotone real.*depth`, `CC_R`, `RCol`, `regular.*ordered.*resolution`. `watch/PRIOR_UNSYNCED_SLUGS.txt`: `0` matches for `tr98-035` or `begj`.
- `tools/novelty_grep.py "TR98-035" "Bonet" "monotone real" "RCol" "DPGen"`: `0` relevant hits in `watch/snapshots/**` (only unrelated percolation/Rule 30 hits on substring matches).
- `tools/isitsolved_watch.py query "TR98-035"`: `0` hits. `query "regular resolution"`: `IIS-C-3985` is about regular vs general resolution (AJPU-type), `IIS-C-2098` is about Cai–Li `2610.02047v1` (FPT-sized regular resolution by treewidth); neither addresses `Gen(p,q) ∪ Col(p,r)`.
- `tools/arxiv_fetch.py query 'all:"regular resolution" AND (all:PyrGen OR all:RCol OR all:DPGen OR all:"Gen(p" OR all:Bonet)'`: `2` results (`1208.2469v1`, `1202.2296v2`, both Bonet–Buss–Johannsen on pool resolution / clause learning for AJPU graph tautologies and Urquhart pebbling tautologies, not `Gen ∪ Col`).
- `gh search code "TR98-035"` and `"RCol" "regular resolution"`: only Krapivin2009 dataset mirrors of `siam4.pdf` itself and unrelated repos.
- Crossref `10.1137/S0097539799352474`: 54 Crossref citations, 81 OpenCitations citations; checked all 5 post-2020 journal/conf citers with DOIs (`10.1016/j.jlamp.2024.101021`, `10.1145/3677121`, `10.1145/3579997`, `10.1137/20m1362528`, `10.1007/s10817-021-09609-9`) — none resolve `Gen ∪ Col` regular resolution.
- Web search (`"Gen" "Col" "regular resolution"`, `"RCol" "Gen" "resolution"`, `"we do not know whether" "regular resolution" "Col" OR "Gen"`, `"Gen" "regular resolution" "PyrGen"`): `0` papers resolving the exact regular resolution complexity of `Gen(p,q) ∪ Col(p,r)`.
- **Uncovered / to check in Gate 2:** Older (2000–2019) OpenCitations citers (70+ entries) and papers specifically analyzing un-guarded / non-injective `Stone` formulas (especially Alekhnovich–Johannsen–Pitassi–Urquhart 2002/2007 `TR01-56` / ToC 3(5), Vinyals–Elffers–Johannsen–Nordström SAT 2020 `PMC7326554`, and Bonet–Galesi / Esteban–Torán / Nordström surveys on pebbling & stone formulas).

## Screening Summary (`notes/scout-1-screen.md`)

- Resolving out guard variables `p_{a,b,c}` maps `Gen(p,q) ∪ Col(p,r)` identically to the un-obfuscated dense stone formula `Stone(Pyr_d, [n])` of AJPU07 (§4.1, no injectivity axioms), whose regular resolution complexity is explicitly flagged as open right below Vinyals et al. (SAT 2020, `PMC7326554`) Theorem 6's threshold (`D^2 / |V| = Θ(1)`).
- Proposed `2^{Ω(d)}` lower bound (answering BEGJ00 "No"): exploit non-injectivity by restricting to `S_0 = S_R ⊔ S_B ⊔ S_free` (`|S_0| = 10d`), mapping a `p_0`-random free set `U ⊆ Pyr_d` to random stones in `S_R` (`r_s = 0`, killing Type 3), applying `1/2`-random zeroing on `(V \ U) × S_free` (killing Type 2), killing Type 1' (including positive `p_{a,b,c}` in all 3 coordinates) via `(S_R, S_B)`, and greedy matching of size `γ d` for Case 1b (`|I'| = Ω(d^2)` via planar separator).
- Exact numerical sanity checks pass: `exact_peb ≥ tree_ub` on 50/50 `d=5` trials; `tree_ub / d` stays linear (`0.885` at `d=800, p=0.01`, `0.706` at `p=0.05`); max vertex-disjoint paths row `d` → `d/2` in `Pyr_80 \ U` is `39/40` at `p=0.05`.
- Remaining proof obligations (clearly flagged for Gate 2 / Attack): (1) prove `Rev(Pyr_d, U) ≥ c_0 d` w.p. `≥ 3/4` for `p_0`-random `U` and `|I'| = Ω(d^2)` via separator; (2) close the `p_{a,b,c}` adversary rule edge case when `a, b, c ∈ S_free` are queried before `q`.
- Verdict: `candidate` (hand off to `@triage`).

## Resolution Summary (`attack-1`, `2026-12-12T00:42Z`)

- **Primary source cached:** `tools/.eccc_cache/TR98-035-siam4.pdf` (extracted text `tools/.eccc_cache/TR98-035-siam4.txt`; Section 4, Eqs. (4.1)–(4.7), pp. 1475–1477; parameter setting $n = \binom{d+1}{2} d^{28} + 2$, $d = \Theta(n^{1/30})$, Section 3 p. 1469).
- **Result (`PROOF.md`):** Settled **negatively**. Theorem 1 proves unconditionally that for every $d \ge 1$ and $n \ge \lfloor d / 16 \rfloor + 2$, every regular resolution refutation of $\mathrm{Gen}(\vec p, \vec q) \cup \mathrm{Col}(\vec p, \vec r)$ has size at least $2^{\lfloor d / 2^{45} \rfloor} = 2^{\Omega(d)}$ (hence $2^{\Omega(n^{1/30})}$ in the BEGJ00 regime). Corollary 2 proves the same $2^{\lfloor d / 2^{45} \rfloor}$ regular resolution lower bound for the dense un-obfuscated pyramid stone formula $\mathrm{Stone}(\mathrm{Pyr}_d, [m])$ for all $m \ge \lfloor d / 16 \rfloor$ (Vinyals–Elffers–Johannsen–Nordström, *SAT 2020*, `PMC7326554`).
- **Verification (`verify.py`):** Pure-exact zero-float verifier (`int`/`Fraction` only) **PASS** under `.venv/bin/python -B -W error -u targets/begj-tr98-035-gen-col-regular-res/verify.py` (all 5 suites: exact BEGJ00 restriction equivalence, exact depth vs `Peb*`, discrete outer-boundary Peierls contour lemma, exact rational inequalities, and guarded read-once adversary walk on 14,500 hostile steps + real regular refutation).

