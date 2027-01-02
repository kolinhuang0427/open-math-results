# Blind Audit Report: `murray-chao-khuller-esa2016-single-perm-ratio` (Pass 2 — Final)

- **Target directory:** `targets/murray-chao-khuller-esa2016-single-perm-ratio/`
- **Audited files & exact SHA-256 prefixes:**
  - [TARGET.md](TARGET.md) (`sha8=b6fd0502`, `33` lines, `3,923` bytes)
  - [PROOF.md](PROOF.md) (`sha8=1c9257d6`, `102` lines, `17,118` bytes)
  - [verify.py](verify.py) (`sha8=e4de678f`, `373` lines, `14,726` bytes, `2,800` AST nodes)
- **Primary published source verified:** Riley Murray, Megan Chao, and Samir Khuller *(title-page byline p. 68:1; copyright footer, running heads, DataCite metadata, and Algorithmica 2018 `doi:10.1007/s00453-017-0345-x` print Riley Murray, Samir Khuller, and Megan Chao)*, *"Scheduling Distributed Clusters of Parallel Machines: Primal-Dual and LP-based Approximation Algorithms"*, *24th Annual European Symposium on Algorithms (ESA 2016)*, *LIPIcs* **57**, Article No. 68, pp. 68:1–68:17, 2016 (`doi:10.4230/LIPIcs.ESA.2016.68`; compiled VoR PDF `https://drops.dagstuhl.de/storage/00lipics/lipics-vol057-esa2016/LIPIcs.ESA.2016.68/LIPIcs.ESA.2016.68.pdf`, `17` pp., `608,068` bytes, SHA-256 `7f5cad80f4305399263b482e4300d960f1b9dc8f8386f680ab728a0522c8075e`, `sha8=7f5cad80`).
- **Pass-1 Verdict:** `NEEDS_REVISION` (`2` blockers, `2` nits).
- **Pass-2 Verdict:** **`PASS`** (`0` blockers, `0` nits).

---

## Pass-2 Summary

Both **Pass-1 blockers** and both **Pass-1 nits** have been cleanly and completely resolved with **zero regressions**:

- **Mathematics:** Both Theorem 1 (upper bound $(2 - 1/m_{\max})\,\mathrm{OPT}(I)$ via optimal completion-time permutation $\sigma^*$ and Lemma 7, invariant under tie-breaking and zero-length task conventions) and Theorem 2 / Corollary (tight lower-bound family $I_{k, M}$ achieving exact ratio $2 - \frac{1}{k} - \frac{1}{M} + \frac{1}{kM}$ for every permutation $\sigma$, giving fixed-$M$ supremum $2 - \frac{1}{M}$ and unattained global supremum $2$) are completely airtight, and the Section 1 Figure 4 remark now accurately describes the cluster-$1$ bottleneck.
- **Primary-source alignment & hygiene:** Author order across [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) now matches the ESA 2016 VoR PDF p. 68:1 title-page byline (`Riley Murray, Megan Chao, and Samir Khuller`) with explicit parenthetical reconciliation of the copyright footer / running heads / DataCite / *Algorithmica* 2018 order (`Riley Murray, Samir Khuller, and Megan Chao`); the verbatim quote is attributed directly to ESA 2016 VoR PDF p. 68:16; and the raw source-archive phrase in Section 4 has been removed cleanly.
- **Mechanized verification:** Updated [verify.py](verify.py) (`sha8=e4de678f`, `373` lines, `14,726` bytes, `2,800` AST nodes) passes dual-seed `-W error` execution (`PYTHONHASHSEED=1,2`) with `RC=[0, 0]`, `0`-byte stderr, byte-identical stdout (`DET=True`), `fdivs=0`, `0` bytecode cache directories, and aligned receipts across [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md).

---

## Pass-1 Resolution Verification

| Item | Pass-1 Finding | Pass-2 Verification | Status |
| :--- | :--- | :--- | :--- |
| **Blocker 1** | False Figure 4 remark in [PROOF.md](PROOF.md) L17 blaming cluster $2$ instead of cluster $1$ for `List-LPT`$(J_1, J_2, J_3)$. | [PROOF.md](PROOF.md) L17 now states accurately that `List-LPT`$(J_1, J_2, J_3)$ already places $J_2$ on $[0, 2]$ of machine $2$ on cluster $2$ (yielding $(1, 2, 2)$), while the bottleneck is cluster $1$ (where `List-LPT` delays $J_3$ to $[1, 3]$; attaining $5$ with completion-time order $(1, 2, 2)$ requires placing $J_2$ on $[1, 2]$ of machine $1$ behind $J_1$ on cluster $1$). | **RESOLVED** |
| **Blocker 2** | ESA 2016 VoR p. 68:1 title-page byline order not reconciled, [PROOF.md](PROOF.md) L4 cited `arXiv` instead of VoR p. 68:16, and L87 leaked `"and its post-ESA long-version source directory"`. | [TARGET.md](TARGET.md) L3, L20 and [PROOF.md](PROOF.md) L3, L13, L17, L21, L35, L96 now consistently use `Riley Murray, Megan Chao, and Samir Khuller` with explicit parenthetical note of the footer / running-head / DataCite / *Algorithmica* 2018 (`doi:10.1007/s00453-017-0345-x`) order; [PROOF.md](PROOF.md) L4 cites `ESA 2016 VoR PDF p. 68:16`; and L87 removes the raw source-directory phrase cleanly. | **RESOLVED** |
| **Nit 1** | Dead overwritten `inst` variable in `suite4_neg_control()` and two trivial algebraic asserts (`L176`, `L242`) in [verify.py](verify.py). | Removed cleanly in [verify.py](verify.py); updated receipts (`e4de678f`, `2800` AST nodes, `373` lines, `14726` B) synced identically in [TARGET.md](TARGET.md) L33 and [PROOF.md](PROOF.md) L90. | **RESOLVED** |
| **Nit 2** | Zero-length task convention parenthetical in [PROOF.md](PROOF.md) L33. | Added cleanly at [PROOF.md](PROOF.md) L33 showing $\min_\ell D_\ell \le \frac{1}{m_i}\sum_{a=1}^{j-1} p_{\sigma^*(a), i} \le C^*_{\sigma^*(j)} \le (2 - 1/m_{\max}) C^*_{\sigma^*(j)}$ holds even under an append-to-least-loaded-machine convention. | **RESOLVED** |

---

## Full Verification Checklist (Pass 2)

### 1. Primary-Source Alignment (ESA 2016 LIPIcs VoR PDF)

- **Compiled VoR PDF verified (pp. 68:1–68:17):** `esa2016_68.pdf` (`608,068` bytes, SHA-256 `7f5cad80f4305399263b482e4300d960f1b9dc8f8386f680ab728a0522c8075e`, `sha8=7f5cad80`).
- **Title, authors/order (reconciled), venue, pagination, DOI, license (`CC-BY` on PDF p. 68:1; `CC-BY 3.0` DataCite metadata), verbatim Section 7 excerpt (p. 68:16), and all cited definitions/lemmas/theorems/Figure 4:** Verified exact with zero regressions.

### 2. Mathematical Proof Audit ([PROOF.md](PROOF.md))

- **Section 1 (Model & Figure 4):** Exact model matching Definition 1 & Section 3; accurate cluster-$1$ vs. cluster-$2$ analysis of Figure 4.
- **Section 2 (Theorem 1 — Upper Bound $2 - 1/m_{\max}$):** Airtight across all instances, tie-breaking rules, preemption/idle/multi-$\sigma$ $\mathrm{OPT}$, $\mathrm{OPT} = 0$, empty subjobs, and both zero-length task conventions; confirms strict non-attainment of $2$ for finite instances with $\mathrm{OPT} > 0$.
- **Section 3 (Theorem 2 & Corollary — Lower Bound Family $I_{k, M}$):** Exact $\mathrm{OPT}(I_{k, M}) = kM$ and tie-breaking-independent `List-LPT`($\sigma$) cost $M + (k - 1)(2M - 1)$ across all permutations $\sigma$ and all three cluster cases; exact fixed-$M$ supremum $2 - 1/M$ ($= 1$ at $M = 1$) and global supremum $2$.
- **Section 4 & Prior Art:** Honest disclosure of uninspected paywalled *Algorithmica* 2018 version (`doi:10.1007/s00453-017-0345-x`); free Crossref/OpenCitations and web checks (`0` OpenAlex credits) confirm no prior resolution.

### 3. Mechanized Verification & Hygiene ([verify.py](verify.py))

- **File identity & receipt alignment:**
  - [TARGET.md](TARGET.md): `sha8=b6fd0502` (`33` lines, `3,923` bytes).
  - [PROOF.md](PROOF.md): `sha8=1c9257d6` (`102` lines, `17,118` bytes).
  - [verify.py](verify.py): SHA-256 `e4de678fc8645e985f769bb5832df97d36e3d74ac01e60f5e086578a0e04f274` (`sha8=e4de678f`), `373` lines, `14,726` bytes, `2,800` AST nodes — matches receipts in both [TARGET.md](TARGET.md) L33 and [PROOF.md](PROOF.md) L90.
- **Independent dual-seed execution** (`.venv/bin/python -u -B -W error` with `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`):
  - `RC=[0, 0]`, `0`-byte stderr, byte-identical stdout (`DET=True`):
    - `SUITE1_FIG4=PASS perms=6 all_cost=6 opt=5`
    - `SUITE2_IKM=PASS pairs=20 k=2..5 M=1..5 all_3_cases=OK`
    - `SUITE3_UB=PASS total=1050 zero_opt=20 tight_hits=20`
    - `SUITE4_NEG=PASS bad_cost=1100 good_cost=100 violated_3_over_2=OK`
    - `AST_AUDIT=PASS imports=ast,signal,sys nodes=2800 div=0 pow=0 float=0 cli=0`
    - `OVERALL=PASS`
- **AST & purity audit:** Imports strictly `ast`, `signal`, `sys` (zero aliases); zero `ImportFrom`; zero `/`, zero `//` (`fdivs=0`), zero `**`, zero `pow`, zero `float`/`complex` literals or names, zero `random`, zero `eval`/`exec`/`compile`/`input`/`sys.argv`; exactly `1` `open(__file__)` call (L27); `signal.alarm(30)` active (L363) and self-checked; `0` bytecode cache directories created; zero tautological stubs.
- **Document hygiene:** Balanced LaTeX math delimiters in [TARGET.md](TARGET.md) (`0` display, `38` inline) and [PROOF.md](PROOF.md) (`18` display, `620` inline); zero raw TeX/source-directory references, zero absolute user paths, zero URI-scheme links, zero stray mention handles, zero sibling repo slugs, and zero pipeline leaks across all audited files (exempt YAML `status:`/`owner:` in [TARGET.md](TARGET.md) not flagged).
