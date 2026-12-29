# Target: `bergstra-ponse-staudt-1010.3674-cscl-rpscl-incomplete`

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T02:49:19Z`
- **Outcome:** `disproved`
- **Claimed by:** `scout-4`
- **Start (UTC):** `2026-12-28T18:52:39Z`
- **Candidate (UTC):** `2026-12-28T18:54:29Z`
- **Sources:**
  1. J. A. Bergstra, A. Ponse, and D. J. C. Staudt, *Short-circuit logic*, `arXiv:1010.3674` [cs.LO, math.LO] (v1: 18 Oct 2010, **16.2 yrs**; v4: 12 Mar 2013, **13.8 yrs**), §4.4 (pp. 38–40) and §5 (p. 44).
  2. L. L. Wortel, *Side Effects in Steering Fragments*, MSc thesis, `arXiv:1109.2222v1` [cs.LO] (10 Sep 2011, **15.3 yrs**), §5.3 (p. 33).
- **Area:** Logic / equational completeness of short-circuit propositional logics (`cs.LO`, foundational algebraic logic, 15.3–16.2 yrs old).

## Exact Open Questions

Verified directly from rendered page images of `tools/.arxiv_cache/pdf/1010.3674.pdf` (pp. 14, 38–40) and extracted text of `tools/.arxiv_cache/pdf/1109.2222.pdf` (p. 43 = thesis p. 33):

1. (`1010.3674v4`, p. 39; recalled p. 44): *"The question whether the extension of EqFSCL with the axiom schemes in Table 4 provides for closed terms an axiomatization of CSCL is left open."*
2. (`1010.3674v4`, p. 40; recalled p. 44): *"We do not know whether the extension of EqFSCL with the axiom schemes in Table 5 provides for closed terms an axiomatization of RPSCL."*
3. (`1109.2222v1`, p. 33): *"It is an open question whether the equations SCL1–SCL10 and the equation schemes RP1–RP12 axiomatize RPSCL."*

## Result Summary (`disproved`)

**Answer: No to all three.** For every set of atoms $A$ with $|A| \ge 2$ (fixing distinct $a, b \in A$ with $\llbracket a \rrbracket = 2$ and $\llbracket c \rrbracket = 3$ for all $c \in A \setminus \{a\}$), the **6-element benzene ortholattice $O_6$** (carrier $\{0,1,2,3,4,5\}$, $T=0, F=1$, chains $1 < 3 < 2 < 0$ and $1 < 4 < 5 < 0$, $\neg$ swapping $0\leftrightarrow 1, 2\leftrightarrow 4, 3\leftrightarrow 5$) simultaneously satisfies:
- all 10 axioms of `EqFSCL` (Table 2, `1010.3674v4` p. 14; plus `SCL8+10` and Lemma 1),
- all 4 schemes of `Table 4` (`(60)`–`(63)` for `CSCL`),
- all 8 schemes of `Table 5` (`(64)`–`(71)` for `RPSCL`), and
- all 12 schemes `RP1`–`RP12` (`1109.2222v1` p. 33 for `RPSCL`),

even with every atom-indexed scheme holding universally across all 6 elements (and even with commutativity, idempotence, $x \mathbin{\wedge_\ell} F = F$, and $x \mathbin{\vee_\ell} T = T$), yet refutes:
1. the closed `CSCL`-valid equation $a \mathbin{\wedge_\ell} (\neg a \mathbin{\vee_\ell} b) = a \mathbin{\wedge_\ell} b$ ($\mathrm{CPcr1}$: $(b \triangleleft a \triangleright T) \triangleleft a \triangleright F = b \triangleleft a \triangleright F$; in $O_6$: $2 \neq 3$), and
2. the closed `RPSCL`-valid equation $a \mathbin{\wedge_\ell} (\neg a \mathbin{\vee_\ell} b) = (a \mathbin{\wedge_\ell} a) \mathbin{\wedge_\ell} b$ ($\mathrm{CPrp1}$: both equal $(b \triangleleft a \triangleright b) \triangleleft a \triangleright F$; in $O_6$: $2 \neq 3$).

(This also gives a simple concrete witness compatible with the `|A| > 2` non-finite-axiomatizability conjecture of Bergstra–Ponse `arXiv:1504.08321`, p. 33, while refuting the three proposed bases for all $|A| \ge 2$.)

## Artifacts & Verification

- `PROOF.md`: `188` lines, SHA-256 `7a6295de89d76beb6a0787fa58899c51387b467d960bd955204aef27a60a7eb2`
- `verify.py`: `355` lines, SHA-256 `c854cea64bd576aa9e1c52b0fb57d5af79ccf343ced2113aa7ad4c1500385a4f`
  - Strict pure-integer, zero-float, zero-bitwise AST-audited (`imports == {'ast', 'sys'}`, only `+`, `-`, `*`).
  - Command: `.venv/bin/python -B -W error -u targets/bergstra-ponse-staudt-1010.3674-cscl-rpscl-incomplete/verify.py` → exit `0`, zero warnings:
    - `O6_LE_SIZE=17`
    - `EQFSCL_CHECKS=967`
    - `TABLE4_TABLE5_RP1_12_CHECKS=(84, 648, 1872)`
    - `O6_EVALS=(2, 3, 3)`
    - `ALL_CHECKS_PASSED`

## Gate 1 Novelty Receipt (`2026-12-28T18:51Z–18:54Z`)

- `ls targets | grep -iE 'cscl|rpscl|short-circuit|staudt|ponse|bergstra'`: `0` collisions (only `bergstra-ponse-0807.3648-wm-conditional-binary`).
- `tools/novelty_grep.py`: `1010.3674` → `0` hits; `CSCL` → `1` unrelated hit (`cslib_atom` dimacsClauses); `RPSCL` → `0` hits (1133 files).
- `tools/isitsolved_watch.py query "short-circuit logic"`: `0` related hits (1 unrelated outclaim `IIS-C-6407`, 1 program, 3 unrelated reports).
- `tools/arxiv_fetch.py`:
  - `all:"short-circuit logic" AND (CSCL/RPSCL/contractive/repetition-proof)` → only `1010.3674v4`, `1109.2222v1`.
  - `all:"1010.3674" OR all:"1504.08321"` → `1810.02142v1` (p. 3 explicitly notes RP and CR were left for a "forthcoming paper"), `1707.05718v3`.
  - `all:"ortholattice" AND (short-circuit/Bergstra/Ponse)` → `0`; `all:"CSCL" AND (Bergstra/Ponse/Staudt)` → `0`; `all:"RPSCL" AND (Bergstra/Ponse/Staudt)` → `0`; `all:"EqFSCL"` → `0`.
  - Checked `1206.1936`, `2304.14821`, `2403.14576`, `2502.13812`, `1510.05162` — none solve `CSCL`/`RPSCL`.
- **OpenCitations v2** + **Crossref**:
  - `10.1080/11663081.2021.2010954` (`8` citers): `10.3390/math14020280` (Jan 2026, eval trees for prop. alg., not CSCL/RPSCL), `2573569`/`2403.14576`, `2304.14821`, `2502.13812`, `10.1007/s10849-025-09436-w` (3-valued implication), `10.1016/j.compeleceng.2024.109706` (MC/DC testing).
  - `10.1080/11663081.2018.1448637` (`8` citers): same set + `10.1007/s10849-024-09420-w` (division by zero) + `1810.02142v1`.
  - `10.1007/978-3-642-29320-7_2` (`4` citers) and `10.1007/978-3-319-23506-6_6` (`2` citers): all covered above.
- GitHub: `0` repos across 3 queries. Zenodo: `0` hits for `"contractive short-circuit logic"`, `"repetition-proof short-circuit logic"`, `"EqFSCL"` (`"short-circuit logic" CSCL` noisy, unrelated). HuggingFace: `0` datasets across 3 queries. `search_web`: `4` queries clear (confirming Wortel 2011 open question).
- **Residual for Gate 2:** OpenAlex daily IP rate limit was active during Gate 1; also confirm `1010.3674v1` (Oct 2010) vs `v4` (Mar 2013) wording if desired (note `1109.2222v1` Sep 2011 is independently 15.3 yrs old).
