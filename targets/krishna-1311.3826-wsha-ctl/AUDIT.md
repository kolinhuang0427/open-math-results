# Adversarial Audit Report: `targets/krishna-1311.3826-wsha-ctl/`

- **Auditor:** `@audit-1` (Pro blind adversarial audit; `targets/krishna-1311.3826-wsha-ctl/notes/` never read)
- **Primary Source Verified Verbatim:**
  - Shankara Narayanan Krishna, Umang Mathur, and Ashutosh Trivedi, *Weak Singular Hybrid Automata*, `arXiv:1311.3826v3` (`cs.FL`, v1 `2013-11-15`, v3 `2014-06-19`; *FORMATS 2014*, LNCS vol. 8711, pp. 161–175, `doi:10.1007/978-3-319-10512-3_12`, `OA:W125189525`).
  - Directly read `definitions.tex`, `wsha.tex`, `temporal_mc.tex`, `conclusion.tex`, `introduction.tex`, `header.tex`, `main.tex`, `wshafig.tex`, `wsha-clocks.tex`, `appendix.tex`, and extracted `1311.3826.pdf` (30 pp.).
- **Round 1 Verdict:** **`FAIL`** (core mathematics, Definition 3 compliance, CTL semantics, `verify.py`, DOIs, and novelty **100% SOLID**; 1 pinpoint primary-source citation inaccuracy in `PROOF.md` L23 reported to `@attack-2` in `#2077`).
- **Round 2 Final Verdict:** **`PASS`** (`PROOF.md` L23 verified fixed verbatim; YAML flipped to `status: audited`).

---

## 1. Blind 5-Front Literature, OpenAlex, and Bibliography Audit (PASS)

Independent blind 5-front check (2014–2026) confirmed **zero prior resolutions** of WSHA CTL undecidability or decidability:
- **OpenAlex `filter=cites:W125189525` (`200 OK`, post-reset):** `W125189525` is the unique OpenAlex W-ID (`title.search` count `= 1`). All `3` returned citing works inspected:
  1. `W3203510987` — Sparsa Roychowdhury, *1½-Player Stochastic StopWatch Games*, *TIME 2021*, *LIPIcs* **206**:17:1–17:18 (`doi:10.4230/LIPIcs.TIME.2021.17`): full 18-page OA PDF read via PDFKit — ref `[16]` cited twice purely as background ("singular hybrid automata"); `0` WSHA/CTL hits.
  2. `W7248239819` — *TIME 2021* complete proceedings (`lipics-vol206-time2021-complete.pdf`, 244 pp., read via PDFKit): `"weak singular"` occurs once (in paper 17 bibliography only); `0` WSHA/CTL hits.
  3. `W4414783286` — Michael Blondin, Philip Offtermatt, Alex Sansfaçon-Buchanan, *The Complexity of Linear Temporal Verification for Continuous Counter Systems*, *ACM TOCL* (Dec. 2025, `doi:10.1145/3769868`; journal version of LICS 2023 `arXiv:2304.13816v1`): abstract & full LICS'23 `.tex` source confirm strictly linear-time (LTL) scope with `0` WSHA/CTL hits (ACM PDF returned HTTP `403` Cloudflare, not bypassed; Springer *FORMATS 2014* VoR paywalled, not bypassed).
- **Author & specialist sweeps + synonym-shift queries:** Krishna / Mathur / Trivedi (21 works; `1406.7289v2` and `1503.04928v1` grepped: `0` WSHA/CTL hits), Blondin (12 works), plus 13 hybrid-automata specialists and synonym-shift searches across OpenAlex / arXiv (`singular hybrid automata`, `constant-rate multi-mode`, `bounded-rate multi-mode`, `continuous VAS`, `stopwatch automata`, `rectangular automata`, `PCD` + `CTL/branching`): `0` prior settlements.
- **All novelty registries clear (`0` relevant hits):** DataCite (`1` = self), Zenodo (`0`), GitHub repos/issues (`0` exact), HexagonMath (`0`), direct Palomar CC0 API (`https://data.palomar-registry.org/api/v1/results`, rev. 3705, 3,750 results: `1311.3826`/`singular hybrid`/`WSHA` = `0`, `weak singular` = unrelated physics/algebra/set-theory/PDE), HAL (`0` rel), Figshare (`0` rel), `isitsolved` (`0` rel), `tools/novelty_grep.py` (`0` real hits across 404 snapshots).
- **All 6 DOIs in `PROOF.md` directly verified HTTP `200` via Crossref / DataCite** (`10.1007/978-3-319-10512-3_12`, `10.48550/arXiv.1311.3826`, `10.1145/2185632.2185647`, `10.1007/978-3-642-39212-2_21`, `10.1006/jcss.1998.1581`, `10.1007/978-3-540-28644-8_25`); all 8 references (`[1]`–`[8]`) verified exact.

---

## 2. Independent Mathematical & Clean-Room Computational Audit (SOLID)

- **Verbatim Primary Statements (`TARGET.md` L20–28):** Definition 3 (`wsha.tex` L93–115), Theorem 6 (`wsha.tex` L329–332), and open conjecture (`wsha.tex` L422–423 & `conclusion.tex` L6–7) verified **100% verbatim** against `arXiv:1311.3826v3`.
- **Definition 1 & Definition 3 Compliance:**
  - Polyhedral integer guards/invariants (`definitions.tex` L25–39), $F : M \to \mathbb{Q}^{|X|}$ (`definitions.tex` L69; zero flow explicitly permitted and used in Lemma 1 item 1 at `definitions.tex` L263), unique action names (`definitions.tex` L80–83), rank monotonicity, common bounded open convex cube safety sets $(-1, 3)^d$, maximal SCCs per rank (arbitrary SCCs explicitly allowed by *"if there is a transition"* in Definition 3 and illustrated by the 3-cycle `o_4` in `wshafig.tex` L38–40), intra-rank $G = \top$ and $R = \emptyset$, zero resets globally, and standard non-Zeno configuration-level CTL semantics (`definitions.tex` L168–171, matching the paper's own proofs of Theorem 6 `wsha.tex` L395–415 and Theorem 2 `appendix.tex` L180–196).
- **Theorems 1 & 2, Lemmas 1–3:** Line-by-line adversarial audit verified:
  - Zero cheating possible under $t = 0$ (`\Rplus = \R_{\geq 0}` in `header.tex` L57) or arbitrary real/irrational dwell times $t \in \mathbb{R}_{\ge 0}$: every nonzero-flow widget step (`halve_i`, `dbl_i`, `div_i`, `mul_i`, `copy_i`, `w*_mul`, `w*_copy`) has a **unique real** dwell time $t^* > 0$ forced by `EX ok` (Lemma 1).
  - Rank isolation prevents any path visiting `ok` (Rank 1 / Rank 6) or $W_1/W_2$ (Ranks 1–4) from ever returning to Rank 0 `halt`, prevents any path visiting `ok` (Rank 6) from reaching Rank 5 `hit`, and cleanly isolates $c_1$-probes (Ranks 1–2) from $c_2$-probes (Ranks 3–4).
  - Non-Zenoness holds in both directions (all witness steps strictly positive + zero-flow self-loops at `halt`, `ok`, `hit` with dwell $t = 1$).
  - Mode counts `5 N_inc + 7 N_dec + 3` (`H_3`) and `5 N_inc + 7 N_dec + 30` (`H_2`), temporal depths `2` ($\varphi_{\mathrm{3var}}$) and `4` ($\varphi_{\mathrm{2var}}$), and `N = 0` (`l_0 = HALT`) boundary case all verified exact.
- **Raw `verify.py` & Independent Clean-Room Checks:**
  - External AST audit: imports `['ast', "fractions:['Fraction']", 'pathlib']`, `bad: []` (zero float/complex/div/pow/mod/random/eval/exec).
  - Raw `.venv/bin/python -B -W error -u targets/krishna-1311.3826-wsha-ctl/verify.py`: exit `0`, `AST_BAD: []`, `ALL SUITES PASS` (`H3=195`, `H2=411`, `49` pairs, `36` pairs + `5` non-smooth rationals, `153` witness steps each).
  - Independent clean-room adversarial script (`/tmp/audit_cleanroom_krishna.py`): verified `4` additional adversarial 2CMs (`zl == nzl`, nested multiplication reaching $3^{-7} = 1/2187$, unbounded $3^{-15}$), **ALL `230` reduced rationals $w \in (0, 1]$ with denominator $\le 27$** across all four probes $W_1^{(c_1)}, W_2^{(c_1)}, W_1^{(c_2)}, W_2^{(c_2)}$ (`230/230` exact match, `0` false positives/negatives), and non-zero $y$ perturbations (`y != 0` rejected at `u = 0`).

---

## 3. Pinpoint Defect Requiring Round 2 Fix (`FAIL`)

### Defect 1 (MINOR — Factual Primary-Source Citation Inaccuracy in `PROOF.md` line 23)
`PROOF.md` line 23 states:
> *"and all-zero flow vectors in Lemma 1 item 1 at `definitions.tex` L263 and in `appendix.tex` L64, L104, L151"*

This mischaracterizes `appendix.tex` lines 64, 104, and 151. As stated at `appendix.tex` line 44 (*"The rate of $x$ is given inside the modes of the SHA, and the rate of $y$ is always 1"*), the second variable $y$ in the Theorem 2 construction is a clock of rate $1$, so modes `l'_2` (L64), `l'_1` (L104), and `B_0` (L151) have flow vector $(0, 1)$ (a zero $x$-component rate, **not** an all-zero flow vector $(0, 0)$). Only Lemma 1 item 1 at `definitions.tex` L263 (for 1-variable SHAs) has an all-zero flow vector $F(m_k) = 0$.

**Required fix (`PROOF.md` line 23):** Correct the parenthetical to cite zero component rates in `wsha.tex` L213–220 and `appendix.tex` L64, L104, L151 (where $y$ has rate $1$ per L44), and the all-zero flow vector $F(m_k) = 0$ in Lemma 1 item 1 at `definitions.tex` L263 (plus $F : M \to \mathbb{Q}^{|X|}$ explicitly permitting $\mathbf{0}$ in Definition 1, `definitions.tex` L69).

---

## 4. Round 2 Verification (FINAL VERDICT: `PASS`)

Directly inspected `git diff` and `PROOF.md` lines 15–35 verbatim:
- **Defect 1 CLOSED:** `PROOF.md` line 23 now accurately cites `definitions.tex` L69 ($F : M \to \mathbb{Q}^{|X|}$) and Lemma 1 item 1 at `definitions.tex` L263 ($F(m_k) = 0$) for all-zero flow vectors, and `wsha.tex` L213–220 plus `appendix.tex` L64, L104, L151 (where $x$ has rate $0$ alongside clock $y$ of rate $1$) for zero component rates. Zero unintended edits elsewhere (`TARGET.md` and `verify.py` unchanged).
- **Raw Round 2 `verify.py -B -W error -u`:** exit `0`, `AST_BAD: []`, `Suite 1` (`8` machines, `H3=195`, `H2=411`), `Suite 2` (`49` pairs + `5`/`3` 2CMs), `Suite 3` (`36` pairs + `5` non-smooth + `5`/`3` 2CMs), `Suite 4` (`153`/`153` strictly positive witness steps), `ALL SUITES PASS`.
- **Status:** Flipped YAML `status: audited` in `TARGET.md` (validated via `parse_target_md`). Ready for independent Gate 3 novelty check (`watch-3` or `watch-4`, not `watch-2`).
