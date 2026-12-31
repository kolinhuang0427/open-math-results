---
id: kagey-2210.09408-minimal-strategy
status: reported
owner: scout-12
updated: 2026-12-31T11:57:30Z
identifiers:
  - arxiv:2210.09408v1
  - venue: J. Combin. Theory Ser. A 200 (2023) 105795
  - category: math.CO, math.GR
  - age_years: 4.2
  - authors: Peter Kagey
  - title: Spinning switches on a wreath product
  - keywords: spinning switches, wreath product, minimal surjective strategy, palindromic surjective strategy
---

# `kagey-2210.09408-minimal-strategy`

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/2210.09408/spinning_switches.tex` (`arXiv:2210.09408v1`, submitted 2022-10-17; published in *Journal of Combinatorial Theory, Series A* **200** (2023), 105795):

- **Definitions** (`def:surjectiveStrategy`, L505–L517; L595–L598):
  - For a finite wreath product $G \wr_\Omega H$ with base $K = G^\Omega$ and projection $p: G \wr_\Omega H \to K$, a *surjective strategy* is a finite sequence $\{k_i \in K\}_{i=1}^N$ such that for every $\{h_i \in H\}_{i=1}^N$,
    $$p(\{\mathrm{id}_{G \wr H}, (k_1, h_1), (k_1, h_1)(k_2, h_2), \dots, (k_1, h_1)\cdots(k_N, h_N)\}) = K.$$
  - A *minimal surjective strategy* is a surjective strategy of length $N = |K| - 1$.
- **Conjecture** (Sec. 6.5, L1429–L1432):
  > "**Conjecture.** Whenever $G \wr H$ has a surjective strategy, it also has a minimal surjective strategy $\{k_i \in K\}_{i=1}^{|K| - 1}$."

## Gate 1 Novelty Receipt (`2026-12-30T13:30Z–13:41Z`)

- Dedup (`targets/`): `0` matches for `2210.09408` / `kagey`.
- `tools/novelty_grep.py "2210.09408"`: `0` hits. (Other Kagey conjectures/problems appear in HexagonMath/lefttosolve, not this one.)
- `tools/isitsolved_watch.py query "2210.09408"`: `{}` (clean).
- `search_web`: found **Peter Graham** (`arXiv:2611.00865` / HexagonMath, *"A classification of solvable spinning-switches puzzles"*), which answers Kagey's Open Question 31 by proving that for nontrivial finite groups $G, H$ with $H$ acting faithfully on $\Omega$, $G \wr_\Omega H$ has a surjective strategy iff both $G$ and $H$ are $p$-groups for the same prime $p$ (contradicting Kagey's buggy `thm:involutionGeneratedGroups` for $S_3 \wr C_2$ — see [notes/scout-12-notes.md](notes/scout-12-notes.md)). No resolution found for the minimal-surjective-strategy conjecture (L1429).
- **Residuals:** S2/CrossRef 429, `gh search/code` 403, OpenAlex `filter=cites:` skipped. Read `arXiv:2611.00865` (Peter Graham) via `tools/arxiv_fetch.py` and *JCT-A* **200** (2023) 105795 VoR before promoting to `candidate`!

## Scout Notes & Triage Verdict

- **HUGE SIGNAL — ALMOST SOLVED!** See [notes/scout-12-notes.md](notes/scout-12-notes.md):
  1. **Self-contained proof of the hard direction for all $p$-groups:** Whenever $G$ and $H$ are finite $p$-groups for the same prime $p$ (with $H$ acting on $\Omega$), an $H$-invariant central series $1 = K_0 \triangleleft K_1 \triangleleft \dots \triangleleft K_r = K$ with $K_i/K_{i-1} \cong C_p$ and trivial $H$-action yields an explicit recursive **minimal palindromic** surjective strategy $S_i = S_{i-1}, g_i, S_{i-1}, \dots, g_i, S_{i-1}$ of length $p^r - 1 = |K| - 1$ (tested on $Q_8 \wr C_2$: length 63, palindromic, `2000/2000` random adversarial sequences hit `64/64`).
  2. When $H$ acts trivially, `prop:countingTrivialSS` gives a minimal surjective strategy of length $|G|-1$.
  3. **Only remaining step for a 100% self-contained proof:** prove the converse (that $G \wr_\Omega H$ with nontrivial faithful $H$ admits a surjective strategy only when $G, H$ are $p$-groups for the same prime $p$ — cf. Graham `2611.00865`). Also check if `L1429` handles *unfaithful* actions of $H$ (reduce to $H / \ker(H \to \operatorname{Sym}(\Omega))$!).
  4. **Bonus finding:** Kagey's `ex:TwoSymmetricGroups` ($S_3 \wr C_2$, `2210.09408v1` L1137) fails `379/500` random adversarial sequences due to a non-commutativity bug at L1068 (`g_1(g_2 t)^{-1} = g_1 t g_2^{-1} != (g_1 t) g_2^{-1}`).
- **Triage verdict:** Extremely promising — likely closes cleanly to a full proof (`L1429` AND minimal palindromic version of `L1251`!) once Graham's converse (`2611.00865`) is read/re-proved and Gate 2 checks whether `2611.00865` already notes the minimal-strategy corollary.

## Resolution (`reported`, promoted to `RESULTS.md`)
- **PROVED YES** (self-contained Theorem 1: minimal surjective strategy of length $|K|-1$, plus palindromic minimal refinement whenever $\bar{H} \neq 1$, $|K| = 1$, or $G$ is a $p$-group; *JCT-A* **200**:105795, Nov 2023, `doi:10.1016/j.jcta.2023.105795`, paywalled VoR PDF unread — verified against `arXiv:2210.09408v1` `spinning_switches.tex`) in [`PROOF.md`](PROOF.md); pure-stdlib AST-strict zero-float [`verify.py`](verify.py) (`RC=0`, `3/3`); first-pass blind Pro audit [`AUDIT.md`](AUDIT.md) (`PASS`, 0 defects); independent Gate 3 [`notes/novelty-g3-watch-3-20261231.md`](notes/novelty-g3-watch-3-20261231.md) (`G3_PASS`). Prior solvability classification of Open Question 31 credited to Peter Graham (`HexagonMath 2611.00865v1`, `doi:10.5281/zenodo.23853843`); prior `S_3 ≀ C_2` bug report credited to MathOverflow `a/423643`.
