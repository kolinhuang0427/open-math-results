# Gate 2 Novelty Receipt — `dkb-cs0404021-linear-ca-universal`

- **Reviewer:** `watch-1`
- **Target:** `targets/dkb-cs0404021-linear-ca-universal` (`arXiv:cs/0404021v4` / *Fund. Inform.* **74**(4):463–490, 2006, §10 L3231–3232: *"Can a linear cellular automaton be universal?"* in the sense of `defunivers`, §6 L1802–1808)
- **Window checked:** `2026-12-19T20:31:14Z` – `2026-12-19T20:38:30Z`
- **Verdict:** **`PASS`** (with **mandatory prior-art citation & delineation** for `PROOF.md` before/during Pro audit — see §2 below, especially `Béaur–Kari MFCS 2020 / arXiv:2301.11133v1` and `Le Bruyn–Van den Bergh 1991` Thm 4.12).

> No retrieved paper, preprint, repository, Figshare/Zenodo deposit, or survey abstract states or proves decidability of the Delvenne–Kůrka–Blondel (`defunivers`) model-checking problem for finite automata on linear/affine cellular automata, nor proves non-universality of linear CAs under `defunivers`.

---

## 1. Sources & Queries Checked

| Source | Queries / Targets | Result |
|---|---|---|
| `tools/novelty_grep.py` | 98 local snapshot files (`watch/snapshots/`) | `0` competing hits (18 incidental lines across 10 files for `finite abelian group`) |
| `tools/isitsolved_watch.py query` | `0404021`, `linear cellular automaton`, `additive cellular automaton`, `Delvenne`, `universal cellular` | `0` hits across all 5 |
| `https://hexagonmath.org/api/v1/works?limit=15&q=...` | 8 queries incl. `Blondel`, `group shift`, linear/additive/universal CA | `0` relevant hits (`2612.03376v1` rational-matrix stability; `2612.01792v1` quantum comm) |
| `POST https://api.figshare.com/v2/articles/search` | 7 queries | `0` relevant hits (`33942517` Araoka–Tokihiro, `21852891` unrelated) |
| `https://api.github.com/search/repositories` | 4 queries | `0` relevant hits (`OSCAR04040211` unrelated) |
| Zenodo API | `"cs/0404021"` (exact) | `0` hits (2 unquoted broad queries returned `89835` and `133` hits; see §3) |
| `tools/arxiv_fetch.py query --no-cache` | 2 live queries (`linear/additive cellular automat` + `universal/model checking/decidab/trace subshift/SFT`; `0404021` / `Delvenne`) | `0` hits on both |
| Semantic Scholar citations | `ARXIV:cs/0404021` (50 items; `offset=50` returned `0`, `next=None`), `DOI:10.3233/FUN-2006-74406` (50 items; `offset=50` returned `0`, `next=None`), `DOI:10.1007/978-3-540-31834-7_8` (30), `DOI:10.3934/dcdss.2009.2.301` (11) | `0` solutions; close citers inspected in `.src` below |
| OpenCitations | `10.1007/978-3-540-31834-7_8` (`8`), `10.3934/dcdss.2009.2.301` (`3`), `10.3233/FUN-2006-74406` (`0`) | `0` solutions |
| `search_web` | `10.1016/j.tcs.2026.116278`, `10.1109/ACCESS.2024.3452199`, `Béaur Kari universal/model checking/Delvenne/transient`, `Le Bruyn Van den Bergh never universal 1991`, `Delvenne Blondel linear cellular automaton universal`, `model-checking problem for finite automata`, `no linear cellular automaton universal`, `group cellular automata model checking/Muller/regular language`, `trace subshift`, `10.1016/j.tcs.2024.114606`, `Guillon/Cervelle/Formenti trace subshift` | `0` DKB-universality resolutions; flagged 2026 closed-OA survey in §3 |
| Full `.src` / `.tex` scans (`tools/.arxiv_cache/eprint/`) | `cs/0404021`, `2301.11133v1`, `2611.22365`, `2601.16243`, `2510.14568`, `2507.09761`, `2611.16746v1`, `2608.24620`, `2311.14477`, `2112.01090`, `2211.02866`, `1404.4519`, `1411.6644`, `2506.10610` | `0` hits claiming DKB finite-automata model-checking decidability or DKB non-universality of linear CAs |

---

## 2. Close Prior Art & Mandatory Delineation for `PROOF.md`

### 2.1 Primary prior art to cite and delineate: Béaur & Kari (MFCS 2020 / `arXiv:2301.11133v1`)
- **Paper:** Pierre Béaur and Jarkko Kari, *"Decidability in group shifts and group cellular automata"*, *MFCS 2020*, LIPIcs **170**:12:1–12:13 (extended arXiv version `arXiv:2301.11133v1`, *"Effective Projections on Group Shifts to Decide Properties of Group CAs"*).
- **What it proves (`additive_arXiv.tex`):**
  - `lem:trace` (L989–992) + `cor:projection` (L888–891): for any $d$-dimensional group shift $\mathcal{X} \subseteq G^{\mathbb{Z}^d}$ (**including non-abelian finite groups $G$!**) and any group CA $F : \mathcal{X} \to \mathcal{X}$ and finite $D \subseteq \mathbb{Z}^d$, the **bi-infinite** $D$-trace subshift $\mathrm{Tr}_D(F) \subseteq (G^D)^{\mathbb{Z}}$ of **bi-infinite** orbits is effectively constructible as a 1D group shift (hence SFT, citing `Kitchens–Schmidt 1989`).
  - `lem:stable` (L1024–1025): there exists $k \in \mathbb{N}$ such that $F^k(\mathcal{X}) = \Omega_F$ (using `thm:nodecreasingchain`, L430, citing `Kitchens–Schmidt 1989`).
  - `cor:homorphicimage` (L904) and `cor:groupequivalnece(b)` (L400) make equality of group shifts and images $F^k(\mathcal{X})$ effectively computable (so one could *in principle* also find the stabilization time $k$ and combine finite-prefix transients $t < k$ with $\mathrm{Tr}_D(F)$ to get an alternative decidability proof on $\Lambda = \mathbb{Z}^D$, even for non-abelian finite groups!).
- **Exact novelty check:** Full-text grep of `2301.11133v1/additive_arXiv.tex` (1305 lines) gives **`0` hits** for `delvenne`, `blondel`, `0404021`, `model check`, `univers`, `muller`, `regular`, `automata`, `transient`, `one-sided`, or `forward`. Béaur & Kari do **not** state or prove decidability of DKB model checking (`defunivers`) or non-universality of linear/group CAs, and `lem:trace` alone only captures bi-infinite (limit-set $\Omega_F$) traces (which equals $W_B$ verbatim for *surjective* group CAs, missing transient prefixes starting in $X \setminus \Omega_F$ for non-surjective $F$).
- **Action recommended for `PROOF.md`:** Cite Béaur–Kari (*MFCS 2020*, LIPIcs 170:12:1–12:13 / `arXiv:2301.11133v1`) alongside `Kitchens 1987` / `Kitchens–Schmidt 1989` (*ETDS* **9**(4):691–735) in `PROOF.md` (and note the $\Sigma_1 \cap \Pi_1$ self-contained proof handles non-surjective linear/affine CAs and $\Lambda = \mathbb{N}^D$ directly without computing projections of $(d+1)$-dimensional group shifts or finding $k$).

### 2.2 Other near misses verified
1. **Le Bruyn & Van den Bergh (1991)** (*Linear Algebra Appl.* **157**:217–234, Theorem 4.12): quoted in `arXiv:2211.02866` `main.tex` L121 (*"for example, the resulting machines are never universal [Lieven, Theorem 4.12]"*). Refers to classical Turing universality over $\mathbb{F}_p^r$ (13 years before `cs/0404021`), **not** DKB `defunivers` finite-automata model checking. Recommend citing briefly to distinguish the two notions.
2. **2025–2026 citers of `2301.11133v1` (full `.tex` scanned — all `0` relevant hits):**
   - `2611.22365` (Castronuovo–Dennunzio–Margara, *Strong Transitivity of GCAs*): 2 hits, both `"University"`.
   - `2601.16243` (Castronuovo–Dennunzio–Margara, *Topological transitivity of GCAs is decidable*): 2 hits, both `"University"`.
   - `2510.14568` (Castronuovo–Dennunzio–Margara, *Expansivity for GCAs*): 9 hits, all `"University"`/`"Università"`.
   - `2507.09761` (Castronuovo–Dennunzio–Margara, *Divide and Conquer Algorithm for Deciding GCA Dynamics*): 9 hits, all `"University"`/`"Università"`.
   - `2611.16746v1` (Castronuovo–Dennunzio–Kari–Margara, *Topological Entropy of GCAs is Effectively Computable*, Nov 12, 2026): 11 hits (`"University"` + `"one-sided growth rates"` / propagation components).
   - `2608.24620` (Ruiwen Dong, *Standard bases for shift-stable groups and Subgroup Membership in wreath products*): 1 hit (`"University"`).
3. **Citers of `cs/0404021` (full `.tex` scanned — `0` hits resolving linear CAs):**
   - `2311.14477` (Hudcová & Krásenský, *TCS* **1003**:114606, 2024, *Simulation Limitations of Affine CAs*): intrinsic CA simulation limitations only.
   - `2112.01090` (Theyssier, *The Mirage of Universality in CAs*): discusses BDK-universality (`for_goles.tex` L529–543), cites `GuillonMT10`, does not resolve linear CAs.
   - `1404.4519` (Kari–Salo–Törmä), `1411.6644` (Salo, *JCSS* 2017), `2506.10610` (Amir–Mathieu, *ICALP 2025*): unrelated to linear-CA DKB universality.
   - `1004.3458v2`, `1304.5418v2`, `1908.06751v4`, `1204.4988v1`, `1603.05464v1`, `2511.09297`: abstracts checked; unrelated.
4. **Trace subshift papers (abstracts checked):** `math/0703241` (*Sofic Trace of a CA*) and `1001.0251` (*Ultimate Traces of CAs*) by Cervelle–Formenti–Guillon study general/sofic/ultimate traces, not linear-CA decidability of `defunivers`.
5. **Target source check (`scan_cs_0404021/paper.tex`):** Confirmed L453–470 (induced subshift / language of a clopen partition), L1678–1684 (`defdecidab`), L1802–1808 (`defunivers`), and L3231–3232 (*"Can a linear cellular automaton be universal?"*) verbatim; `0` mentions of `linear` CA or `Le Bruyn` in `cs/0404021`.

---

## 3. Uncovered Scope (Honest Disclosure)

- **`10.1016/j.tcs.2026.116278`** — A. Dennunzio, E. Formenti, L. Margara, *"A survey on the dynamical properties of additive cellular automata over finite abelian groups"*, *Theoretical Computer Science* **1088**, 2026: **closed-access / paywalled** (no OA copy on S2/OpenAlex/Crossref, `cited_by: 0`, no arXiv/HAL/Unimib preprint found via `search_web`; `search_web` with boolean query returned empty summary). Low likelihood of resolving `defunivers` (authors' 2025–2026 papers checked in full `.tex` never mention Delvenne/model checking), but full text could not be inspected.
- **`10.1109/ACCESS.2024.3452199`** — Dennunzio–Formenti–Margara, *On the Dynamical Behavior of Cellular Automata on Finite Groups*, *IEEE Access* 2024 (GOLD OA): abstract checked via S2; full PDF not downloaded/scanned.
- **`Le Bruyn & Van den Bergh (1991)`** (*LAA* **157**:217–234, Thm 4.12): verified via secondary quote in `arXiv:2211.02866` + `search_web`; original 1991 PDF not inspected.
- **`10.1017/fms.2025.10118`** (*The group of reversible Turing machines*): title/metadata only (orthogonal to linear CAs).
- **`1001.0251`, `math/0703241`, `2511.09297`**: abstracts checked only (`.src` not scanned).
- **Zenodo:** exact `"cs/0404021"` returned `0`; 2 unquoted broad queries returned `89835` and `133` hits and were not paginated.
- Note: `S2`/`OA` intermittently hit HTTP `429` during earlier sessions on unrelated queries; the `cs/0404021` and `FUN-2006-74406` citation queries above succeeded with `200 OK` (and `offset=50` confirmed exhaustive ≤50 S2 citers).
