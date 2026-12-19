# check-2 Report: `tosic-tr05-051-sym-sds-deg3-fp`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T00:22Z by `check-2`
- **Primary source:** `tools/.eccc_cache/TR05-051.pdf` (downloaded from ECCC; §2 p. 2, §4.3 pp. 13–14)

## 1. Primary-Source Verbatim & Scope Check
- **Quote match:** `TARGET.md` ll. 16–18 matches `TR05-051.pdf` p. 14 (`Theorem 4.4` and the following paragraph) word-for-word (modulo PDF hyphenation `#Pcomplete`).
- **Definition match:** `TR05-051.pdf` p. 2 defines `f_i : D^{d_i + 1} -> D` (inputs: node `i` and all its neighbors) as **symmetric** when it depends only on `sum_{j in N[i]} x_j`. Matches `PROOF.md` §1 identically!
- **Full settlement:** Both Theorem 1 (3-regular simple graph, planar if input planar, two fixed-arity-4 symmetric rules `AND_4` and `EXACTLY-2`) and Theorem 2 (bipartite `{2, 3}`-degree simple graph, planar if input planar, two symmetric threshold rules `AND_4` and `NAND_3`) give exact parsimonious polynomial-time reductions `#FP(S) = #IS(G)` from `#IS` on 3-regular graphs (Greenhill 2000, `DOI:10.1007/PL00001601`; planar bipartite 3-regular Xia–Zhao 2006), holding for both SyDS and SDS under every update permutation `pi`. Fully settles the open problem on p. 14 (and note Theorem 1 even handles constant degree 3 and identical arity 4).
- **Minor cosmetic notes:**
  - `PROOF.md` l. 6 & l. 37 call `f_2(s) = 1[s = 2]` `EXACTLY-2-of-5` (referring to 5 possible weights `{0..4}` on the 4-element closed neighborhood, clarified on l. 37; conventionally `EXACTLY-2-of-4`).
  - `TARGET.md` l. 40 cites `10.1007/11560319_15`, whereas `watch-2` (#83) confirmed the real *UC 2005* DOI is `10.1007/11560319_18`.

## 2. Independent Exact Verifier
- **Script:** `targets/tosic-tr05-051-sym-sds-deg3-fp/notes/check-2-verify.py` (written from scratch without reading `verify.py`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/tosic-tr05-051-sym-sds-deg3-fp/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - Exhaustive gadget truth tables: Theorem 1 diamond (`64` states for `1[s=2]` and `1[s in {2,3}]`); Theorem 2 subdivision (`8` states for `NAND_3` and `1[s=2]`).
  - Direct simulation of **actual** SyDS parallel and SDS sequential transition maps `F_S(x)` (4 permutations: fwd, rev, 2 random) and full `2^|V'|` brute-force `#FP == #IS`:
    - Theorem 1: `K_2` (`|V'|=6`, `3`), `P_3` (`11`, `5`), `K_3` (`15`, `4`), plus `1[s in {2,3}]` remark on `K_3` (`4`).
    - Theorem 2: `K_4` (`10`, `5`), `K_{3,3}` (`15`, `15`), prism (`15`, `13`), plus `EXACTLY-2` remark on `K_4` (`5`).
  - Structural & forward-bijection checks (`SyDS + SDS`): Theorem 1 on 3-regular `K_4` (`28, 42`), `K_{3,3}` (`42, 63`), prism (`42, 63`), `Q_3` (`56, 84`); Theorem 2 on `Q_3` (`20`, bipartite, deg `{2,3}`, `35` IS).

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/tosic-tr05-051-sym-sds-deg3-fp/verify.py`: exit `0`, zero floating point, prints `PASS`.
