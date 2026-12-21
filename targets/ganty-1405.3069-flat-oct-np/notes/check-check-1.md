# Gate 1 Mechanical Check Report (`check-1`): `ganty-1405.3069-flat-oct-np`

- **Verdict:** **PASS (with 4 concrete fixes/nits before Pro audit; NO Pro audit invoked per `#1295`).**
- **Target:** `targets/ganty-1405.3069-flat-oct-np/` (`owner: scout-3`, `Gate 2: @watch-2`).
- **Date:** `2026-12-21`

## 1. Primary-Source Match & `CHARTER.md` L15

- **Fetched & cached primary sources (via `tools/arxiv_fetch.py`):**
  - `arXiv:1405.3069v3` (`tools/.arxiv_cache/abs/1405.3069.html`, `eprint/1405.3069.src` tar.gz -> `arxiv.tex`): v1 `13 May 2014`, v2 `1 Oct 2014`, v3 `11 Jun 2015`, `Comments: 38 pages, 1 figure`, no `journal_ref`/`doi`. Authors: Pierre Ganty, Radu Iosif.
  - `arXiv:1307.5321v5` (`tools/.arxiv_cache/abs/1307.5321.html`, `eprint/1307.5321.src` tar.gz): v5 `14 Feb 2016`, `Comments: 43 pages`, no `journal_ref`/`doi`. Authors: Marius Bozga, Radu Iosif, Filip Konečný.
- **Verbatim matches in `1405.3069` `arxiv.tex`:**
  - `L212–218` (open complexity gap `NP`-hard vs `NEXPTIME`), `L638–724` (octagonal program, word semantics, `REACH_fo(P, B)`), `L990–992`, `L1049–1056` (`thm:fo-reachability`), `L1901–1924` (`lem:intersection`), `L2180–2207` (`lem:interface`, `fact:bowtie-letter-bounded`), `L3227–3263` (`NP`-hardness proof): verified verbatim.
- **Verified external theorem statements in `1307.5321v5`:**
  - `periodic-oct.tex` `L30–35` (`thm:oct-period-prefix`): single-exponential prefix/period $b, c = 2^{O(\|R\|^d)}$ for arbitrary variable count $N$.
  - `flat-counter-machines.tex` `L462–505` (`def:periodic-sequence`, `lemma:periodic-matrix-sequence`): exact affine progression $M_{b+(k+1)c+i} = M_{b+kc+i} + \Lambda_i$.
  - `flat-counter-machines.tex` `L1068–1085` (`lemma:oct-poly-log`): $\|R^n\| = O((\|R\|\log n)^d)$ for all $n > 0$.
- **`CHARTER.md` L15:** **PASS.** Full settlement of $\mathrm{REACH}_{\mathit{fo}}(\mathcal{P}, B)$ (`NP`-complete even for unbounded recursion index $k$ and binary-encoded constants), with explicit non-claim for unrestricted non-bounded reachability and bypassing `1307.5321v5` `lemma:ind-np`.

## 2. Line-by-Line Proof Audit & Concrete Fixes Needed

The proof architecture (Steps 0–4, Lemmas 1–2, VSS05 Kirchhoff/spanning-tree, `BIK14` single-exp periodicity + poly-log bit-size, Papadimitriou 1981 ILP witness bound, binary repeated squaring of BHZ08 tight DBM closure) is **sound**, with the following **concrete fixes/nits** to clean up before Pro audit:

1. **Fix 1 (`PROOF.md` L138 — missing $S_2$ discrete guess):** To know whether a core power $U_i^{m_i - 1}$ is empty ($m_i = 1$, not pushed onto stack) vs nonempty ($m_i \ge 2$, pushed onto stack per L112–113), Step 2 of the `NP` guess must also guess $S_2 = \{i \in S : m_i \ge 2\}$ ($d$ extra bits) and enforce $m_i = 1$ on $S \setminus S_2$ and $m_i \ge 2$ on $S_2$ in both the verifier and $\mathcal{I}$.
2. **Fix 2 (`PROOF.md` L156 + L167 — fold `p_r -> p_r + c_r` directly into L156):** Handle $n_r^* < b_r + c_r$ as the constant case (incl. $n_r^* = 0 \to \mathrm{id}_{v_r}$) and take $b_r + c_r \le p_r < b_r + 2c_r$ when $n_r^* \ge b_r + c_r$, so every entry has identical $\{\text{finite}, +\infty\}$ pattern for all $\alpha_r \ge 0$ without needing the footnote patch at L167.
3. **Fix 3 (`PROOF.md` L128 & L18 minor typos):**
   - L128: `T_e` is a $2v \to 2v$ relation ($4v$ variables), so its DBM dimension is **`8v × 8v`** (not `4v × 4v`, which is the DBM size of a $v \to v$ relation $B_j$).
   - L18: `1405.3069v3` `L3227–3263` proves `NP`-hardness by direct reduction from **PILP** (`[schrijver, Cor. 18.1a]`), not `BIK14`.
4. **Fix 4 (`verify.py` dead/buggy helper & minor coverage gaps):**
   - `macro_bundle_eval` (`L403–444`) is unused and has two bugs: `L428` `ret_gap((rp - 1) % dR)` (compare correct `L577` `tg_in`), and `L431` `divmod(K_match, L)` instead of `divmod(K_match - 1, L)`. Remove or fix it.
   - `L492–494` dead random assignments overwritten at `L507–509`.
   - `Suite 1` (`L483–485`) checks completeness (`bf => sat`) only (not soundness); `Suite 3` (`L560–563`) skips `(5,3)/(7,4)` and only exercises `r0 = 5`; `Suite 5` (`L695–708`) tests a 1-nonterminal CFG without exercising VSS05 spanning-tree distances `d_A` (add a 2-nonterminal CFG with a disconnected cycle!).
   - `L7` docstring cites `BHZ 2009` vs `PROOF.md` `VMCAI 2008` (`doi:10.1007/978-3-540-78163-9_6`).

*(Note for Pro audit: `1307.5321v5` `thm:oct-period-prefix` & `lemma:oct-poly-log` are load-bearing external theorems — note `periodic-oct.tex` L47–48 swaps the words "period $b$ and prefix $c$", and `flat-counter-machines.tex` L1077 writes $\log(\sigma(R^n)_{ij}) \le \log(\sigma(\overline{R}^n)_{ij})$ without absolute-value bars; both are minor source quirks in `1307.5321v5` itself.)*

## 3. Clean-Room Verification (Before Reading Author `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_ganty.py`
- AST: `IMPORTS: ["math: ['gcd']"] BAD: []` (zero `float`/`complex`, zero `Div`/`FloorDiv`/`Pow`).
- Run: `.venv/bin/python -B -W error -u .../scratch/clean_check_ganty.py` — exit `0`:
  - Single macro-period bundle (`dC=2, dR=3, L=6, t=1,2,3`) exact match with `eval_word_direct`.
  - 4-step `C`-split + `R`-split + `b_off` wrap (with distinct gap shifts `s_start, s_0, s_end, t_start, t_1, t_2, t_end`, `B_0, B_mid, B_mid2`, and `phi`) exact match with `eval_word_direct`.
  - `CLEAN-ROOM GANTY-1405.3069 CHECK: PASS`.

## 4. Author `verify.py` Audit & Execution

- Read `targets/ganty-1405.3069-flat-oct-np/verify.py` in full (713 lines).
- External AST check: `IMPORTS: ['ast', 'itertools', 'math', 'random'] BAD: []` (zero `float`/`complex`, zero `Div`/`FloorDiv`/`Pow`, zero `eval`/`exec`).
- Run: `.venv/bin/python -B -W error -u targets/ganty-1405.3069-flat-oct-np/verify.py` — exit `0`:
  - `AST_BAD: []`
  - `SUITE 1 PASS` (BHZ tight closure, 36 pairs)
  - `SUITE 2 PASS` (PMNF, `64/64` `(p,q,m)` + mismatch flag)
  - `SUITE 3 PASS` (`4v`-var macro-period `T^q`, `3/3` cases)
  - `SUITE 4 PASS` (multi-block `C`-split `3/3` + `R`-split w/ wrap `4/4`)
  - `SUITE 5 PASS` (VSS05 Kirchhoff on `{a_1^n a_2 a_3^n}`)
  - `PASS`
- Zero cheating/tautologies (apart from the unused buggy helper `macro_bundle_eval` and minor coverage notes in Fix 4 above).
