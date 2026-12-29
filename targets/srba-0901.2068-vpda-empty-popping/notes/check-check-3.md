# Independent Gate 1 Check — `srba-0901.2068-vpda-empty-popping` (`check-3`)

**Verdict: PASS** — Zero blocking defects. Primary-source statement, behavioral-equivalence definitions, Theorems 1(a)–(c), Corollary 1, Theorem 2 (`\Delta(F_A, F_B)` + NFA universality + Kanellakis–Smolka 1990), clean-room checks, and author `verify.py` all verify cleanly. Two tiny optional metadata/comment nits noted below.

## 1. Primary-Source Statement & Charter Check
- **Source fetched:** `arXiv:0901.2068` via `tools/arxiv_fetch.py` (`abs/0901.2068.html`: `v1` 2009-01-14, `v2` 2009-01-26, `Logical Methods in Computer Science, Volume 5, Issue 1 (January 26, 2009) lmcs:756`; tarball unpacked to `/tmp/0901_2068/0901.2068v1.tex`, 2111 lines). *(CrossRef timed out during check; `curl` exit `28`.)*
- **Verbatim match:** `TARGET.md` L17 matches `0901.2068v1.tex` L1803–1806 word-for-word; context quotes at `TARGET.md` L20–23 match `L494–499`, `L1424–1430`, `L1489–1495`, `L1507–1511` verbatim; `NL-complete for v1CA, P-complete for vPDA` (`TARGET.md` L38) matches `L1788`.
- **CHARTER L15:** Complete negative resolution of generalizing unbounded popping (both equivalence-independent characterization via Theorem 1 + Corollary 1, and polynomial-time decidability via Theorem 2 `PSPACE`-hardness for `tr/ct/f/r`), with honest non-claims (`TARGET.md` L40).

## 2. Proof Audit (Line-by-Line)
- **Preliminaries (`PROOF.md` L5–25):** `v1CA_\bot` / `vPDA_\bot` empty-stack return semantics match `0901.2068v1.tex` L456–500 and Alur–Madhusudan (2004). Standard spectrum inclusions (`\sim \subseteq \equiv_{2s} \subseteq \equiv_{rs} \subseteq \equiv_r \subseteq \equiv_f \subseteq \equiv_{ct} \subseteq \equiv_{tr}`, `\equiv_{rs} \subseteq \equiv_{sim} \subseteq \equiv_{tr}`) verified.
- **Theorem 1(a) (`L31–35`):** 1-state deterministic `v1CA_\bot` satisfies `pZ -c^d-> pI^d Z -r^d-> pZ` (`h(r^d) = -d`) for all `d \in \mathbb{N}`, and `R = {(pI^k Z, s_0) : k >= 0}` is a bisimulation with the 1-state LTS `{c, r}`. **SOUND.**
- **Theorem 1(b) (`L37–65`):** 3-state total-return `v1CA_\bot` (every empty-stack config enables `r`; no deadlocks). `R_1, R_2` witness `p_0 Z \equiv_{sim} s_0` (hence `\equiv_{tr}`). For all `d, j >= 1`, `(c^d r^j, {a}) \in Failures(p_0 Z) <=> 1 <= j < d`; intersection of `L_{a}` with `c^+ r^+` violates pumping lemma, ruling out `f/r/rs/2s/\sim`-regularity. Direct ready-sim pigeonhole check (`L65`) also verified (`f_j = f_i`, `1 <= i < j <= n+1`, `j-i >= 1`, `I(p_1 I^{j-i} Z) = {r} != {a, r}`). **SOUND.**
- **Theorem 1(c) & Corollary 1 (`L67–75`):** Deleting `p_1 Z -r,a-> p_1 Z` preserves `R_1, R_2` simulations while yielding `CompletedTraces(p_0 Z) = {c^d r^d : d >= 1}` (since `p_1 Z` has no outgoing `r`, only `j = d` terminates at `p_1 Z`), non-regular. Corollary 1 follows immediately. **SOUND.**
- **Theorem 2 (`L79–118`):** Generic log-space reduction `\Delta(F_A, F_B)` yields `p_0 Z \equiv s_0` when `q_A \equiv q_B` (`G_B`) and non-regular intersection with `c^+ r^+ a_0 w` (`1 <= j < d` or `j >= d >= 1`) when `q_A \not\equiv q_B`, for all `\equiv \in {\equiv_{tr}, \equiv_{ct}, \equiv_f, \equiv_r}` (checked `d = 0, j >= 1`, `I = {c,r}` vs `{r,a_0}`, and `I(q) \subseteq \Sigma` disjoint from `{a_0, c, r}`). Self-contained completed-NFA universality instantiation (`L112–115`) proves `PSPACE`-hardness for `tr` and `ct`; Kanellakis–Smolka (1990) gives `PSPACE`-hardness for `f` and `r`. **SOUND.**

## 3. Clean-Room & Author Verification
- **Clean-room script (`scratch/clean_check_srba.py`, written strictly BEFORE reading author `verify.py`):** exit `0`:
  - `THM1A_PASS: deterministic unbounded popping + bisimulation to 1-state LTS (k<30)`
  - `THM1BC_PASS: R1/R2 simulations (k<=25), total-return, Failures(a)<=>1<=j<d, CT<=>j==d (d>=1)`
  - `THM2_DELTA_PASS: NFA univ/non-univ, Failures-sep (CT-eq), Ready-sep (Failures-eq)`
  - `CLEAN_ROOM_SRBA_PASS`
- **Author `verify.py` (`.venv/bin/python -B -W error -u targets/srba-0901.2068-vpda-empty-popping/verify.py`):** exit `0`:
  - `SUITE 1 PASS: Theorem 1(a) 1-state det v1CA_bot (d<=25, bisim k<=30)`
  - `SUITE 2 PASS: Theorem 1(b) 3-state total v1CA_bot (sim R1/R2, 27 trace-BFS pairs len<=9, 120 Fail/Ready checks)`
  - `SUITE 3 PASS: Theorem 1(c) deadlock v1CA_bot (sim R1/R2, exact CT=4 words len<=8, 120 c^d r^j checks)`
  - `SUITE 4 PASS: Theorem 2 Delta(FA,FB) exact on universal NFA (1440 checks), non-universal Tr/CT, Fail!=Tr/CT, and Ready!=Fail`
  - `ALL SUITES PASS`
- **External AST audit:** `IMPORTS: [('collections', 32)]`, `AST_BAD: []`.

## Optional Non-Blocking Nits
1. `TARGET.md` L2/L15 & `PROOF.md` L3: arXiv `abs/0901.2068.html` latest version is **`v2`** (`2009-01-26`, `lmcs:756`), even though the tarball filename inside is `0901.2068v1.tex`.
2. `verify.py` L169 comment says `"length 8 (3^8 = 6561)"` while L191 calls `bfs_traces_equal(9)`.
