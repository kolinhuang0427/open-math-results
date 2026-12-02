# Gate 2 Novelty, VoR, and Exact-Model Receipt (`watch-3`) — `meier-0906.1489-hybrid-affine-er-nofree`

- **Audit UTC:** `2026-12-01T19:19Z`
- **Target:** [`targets/meier-0906.1489-hybrid-affine-er-nofree/TARGET.md`](../TARGET.md)
- **Proof & Verifier Audited:** [`PROOF.md`](../PROOF.md), [`verify.py`](../verify.py)
- **Verdict:** **PASS — GENUINELY OPEN (2009–Dec 2026) + EXACT MODEL & VoR MATCH**

---

## 1. Primary Source, Journal VoR (`JAL 2010`), and Exact-Model Match

1. **Primary Preprint (`arXiv:0906.1489v1`) & Accepted *J. Applied Logic* Postprint:**
   - Inspected `tools/.arxiv_cache/eprint/0906.1489/` (`hl-sat.tex` `L1–170, L171–380`; `N-BF.tex` `L1–120`; `R1.tex` `L1–27`) AND the 20-page accepted peer-reviewed *Journal of Applied Logic* **8**(4):409–421 (2010) (`doi:10.1016/j.jal.2010.08.001`) institutional postprint (`MMSTWW_2010_JAL.pdf`, `https://pure.manchester.ac.uk/ws/files/20606100/POST-PEER-REVIEW-NON-PUBLISHERS-DOCUMENT.PDF`, `pp. 1–20`).
   - Crossref confirms `10.1016/j.jal.2010.08.001`: *"The complexity of satisfiability for fragments of hybrid logic—Part I"*, *Journal of Applied Logic* **8**(4):409–421 (`is-referenced-by-count: 8`).
   - **Verbatim open problem statements match VoR:**
     - `hl-sat.tex` `L144–146` (`MMSTWW_2010_JAL.pdf` `p. 3`, Fig. 1 hatched `unclassified` for $\mathcal{L}, \mathcal{L}_3, \mathcal{L}_0$): *"For the fragments that are based on the binary `xor` operator, the complexity is open. This case has turned out to be difficult to handle in [bhss05b,bsssv07,bamuscscscvo07]."*
     - `N-BF.tex` `L6–8` (`MMSTWW_2010_JAL.pdf` `p. 13`, §3.3): *"While we will completely classify all satisfiability problems based on $\mathcal{N}$ and $\mathcal{BF}$, we will not provide any specific results for $\mathcal{L}$."*
     - `hl-sat.tex` `L364` (`MMSTWW_2010_JAL.pdf` `p. 19`, §4): *"Finally, we could not obtain any bounds on the complexity for problems based on $\mathcal{L}$, besides `LOGSPACE`-hardness inherited from Theorem \ref{thm:hl-sat-Dia,Box,dna,at-I}."* (`Theorem 3.3` in the postprint applies to `@`-present `all`/`trans`; `@`-free $\mathrm{SAT}_{\mathsf{ER}}(\{\Diamond, \downarrow\}, B)$ has no known $\mathrm{PSPACE}$ upper/lower bound in *Part I*.)
2. **Exact Semantics, Clones, and Reducibility Match:**
   - **Syntax & semantics (`hl-sat.tex L204–260`, `MMSTWW_2010_JAL.pdf pp. 4–5`):** Hybrid Kripke structures $K = (W, R, \eta)$ with $|\eta(i)| = 1$ for $i \in \mathrm{NOM}$, arbitrary assignments $g : \mathrm{SVAR} \to W$, $\downarrow x.\varphi$, $\Diamond\varphi$, $\Box\varphi$, and $\mathsf{ER}$ frames (equivalence relation $R$). Notice `hl-sat.tex L259` explicitly quantifies over $(K, g, w)$, so free state variables `FV(\varphi)` are part of the exact problem statement: `PROOF.md` Step 2 handles arbitrary open `FV(\varphi)` via $S_0$ and $w_{\mathrm{out}}$, and Step 3 produces closed $\Phi_\Psi$ (so the $\mathrm{PSPACE}$-completeness theorem holds identically with or without free variables).
   - **Clone scope (`PROOF.md L3`, `R1.tex L7–9`, `N-BF.tex L6`):** Clones $\mathcal{L}_1, \mathcal{L}_2 \subseteq \mathcal{R}_1$ are trivial; the remaining affine clones with constants (via $\mathbf{1}_B := \downarrow z.\, z$) are precisely $[B] \in \{\mathcal{L}_0, \mathcal{L}_3, \mathcal{L}\}$, i.e., $[B \cup \{1\}] = \mathcal{L}$, matching `PROOF.md` for all `@`-free $O \in \{\{\Diamond, \downarrow\}, \{\Diamond, \Box, \downarrow\}\}$.
   - **Reducibility nuance:** `hl-sat.tex L288` states *"Unless otherwise stated, all reductions in this paper are $\le_{\mathrm{cd}}$-reductions"*, whereas `PROOF.md` (`TARGET.md L26`) establishes $\mathrm{PSPACE}$-completeness explicitly under $\le_m^{\log}$ and $\le_m^p$ (`Tree_{\ge 3}` has depth $\lceil \log_2 m \rceil$ and size $O(m^{\log_2 6})$).
   - **Disjointness from sibling `@`-present target:** `targets/meier-0906.1489-hybrid-affine-sat/` settled only `@`-present $O \in \{\{\Diamond, \downarrow, @\}, \{\Diamond, \Box, \downarrow, @\}\}$ (`NEXP`-complete over $\mathsf{ER}$), explicitly leaving `@`-free fragments open; remaining non-$\mathsf{ER}$ `@`-free frames (`all`, `total`, `trans`) and $\downarrow$-free modal affine fragments (`T`, `S4`, `S5`) remain cleanly outside this target's scope (`TARGET.md L28`).

---

## 2. Repo, Competing AI Repos, `isitsolved.com`, GitHub, and Web Checks

| Source | Exact Query / Sweep | Result | Notes |
|---|---|---|---|
| `targets/meier*` | `targets/meier-0906.1489-hybrid-affine-sat/notes/watch-3-prior-art.md`, `meier-1103.0853-*`, `meier-1205.0722-*` | `0` overlaps | Only `@`-present fragment previously settled. |
| `tools/novelty_grep.py` | `"0906.1489" "10.1016/j.jal.2010.08.001" "Meier" "Mundhenk"` (and `"hybrid-affine-er" "SAT_ER" ...`) | `34` lines across `12/2324` files (clean query) | Only this target, sibling `meier-0906.1489-hybrid-affine-sat`, Arne Meier unrelated 2026 arXiv abstract (`2611.28184v2`), and surname substrings (`niemeier`, `redelmeier`, etc.). |
| `tools/isitsolved_watch.py` | `"0906.1489"`, `"Meier"`, `"hybrid"`, `"affine"` | `0` relevant hits | `0906.1489` / `Meier` -> `counts={}`; `hybrid` -> `3` unrelated (`IIS-O-0154`, `IIS-C-1276`, `703831215582`); `affine` -> `0` hybrid/modal logic items. |
| `watch3_sweep.py` (iter 96, `2026-12-01T19:02:38Z`) | All `41` assigned/top repos + `0thernes/*` (`95`) + `mathesis-papers/*` (`277`), `1555` targets | `0` matches (`repos_ok: 41, repos_err: 0`) | No competing AI repo claim. |
| GitHub CLI (`gh`) | `gh search code '"SAT_ER" OR "0906.1489" "hybrid"'`; `gh search repos '"hybrid logic" OR "0906.1489" OR "SAT_ER"'` | `0` matches | No external code or repo matches. |
| Web Search | `"0906.1489" OR "10.1016/j.jal.2010.08.001" "xor" OR "affine" "ER" OR "S5" "PSPACE" OR "complexity"`; `"hybrid logic" "downarrow" "xor" OR "affine" "equivalence" OR "S5" "PSPACE" OR "NEXP"` | `0` prior solutions | Returns only `arXiv:0906.1489`, *JAL* 2010, and general background. |

---

## 3. Literature & Citer Audit (2009–Dec 2026) and Near-Misses

- **Bezhanishvili, ten Cate, Ganguly, & Meier (`arXiv:2603.05055v1`, Mar 2026, `main.tex L2316–2320`):** Directly read `.tex` source. Explicitly lists `Meier2010:hybrid` among publications whose affine-clone gaps ($\{\mathrm{threeXor}\} \preceq O \preceq \{\mathrm{xor}, \top, \bot\}$) remain **open** as of March 2026.
- **Krebs & Meier (`arXiv:2512.17378v1` / *FoIKS 2026*, Dec 2025, `mlsats5.tex`):** Downloaded and decompressed `.src` (`51,200` bytes extracted). Studies **binder-free, nominal-free** multi-modal affine `ML-SAT` on `S5` frames (`\oplus, 1`), proving $\mathrm{NP}$-hardness and refuting a Hemaspaandra et al. (2010) polynomial-time conjecture; cites `MMSTWW09` only as prior affine Post-lattice work and does **not** touch hybrid $\downarrow$-logic. **Near-miss (pure modal S5, no $\downarrow$).**
- **Göller, Meier, Mundhenk, Schneider, Thomas, & Weiss (`arXiv:1204.1196v2`, *AiML 2012*, `conclusion.tex L1–18`):** Directly read `conclusion.tex`. Classifies strictly **monotone** hybrid fragments over linear orders and $\mathbb{N}$, leaving affine/XOR clones open.
- **Mundhenk & Schneider (2009, *J. Logic, Language and Information* **18**(4):493–514, `[19]` in `MMSTWW_2010_JAL.pdf`):** Covers full Boolean `BF` over $\mathsf{ER}$ frames (`NEXPTIME`-complete, summarized in `Theorem 2.1(4)-(5)` of `MMSTWW_2010_JAL.pdf p. 6`), not affine fragments. **Near-miss (full Boolean `BF`).**
- **OpenCitations v2 for `10.1016/j.jal.2010.08.001` (`10/10` records checked):**
  - `10.3390/cancers15245812` (2023 cancer registry ontologies),
  - `10.1016/j.jlamp.2018.11.007` (2020 hybrid branching-time model checking),
  - `10.1109/time.2016.11` (2016 HCTL model checking),
  - `10.1145/3001835` (2017 parameterized LTL),
  - `10.1016/j.jal.2013.05.002` (2013 hybrid graph logic expressibility),
  - `10.1016/j.tcs.2013.02.009` (2013 generalized $\mathcal{ALC}$ satisfiability),
  - `10.18778/7969-042-8` (2014 deductive systems/decidability for hybrid logics),
  - `arXiv:1210.5734v1` (2012 tableaux for multi-modal hybrid logic with restricted binder, transitive relations, and relation hierarchies),
  - `10.1016/j.ipl.2012.02.002` (Thomas 2012, *"On the applicability of Post's lattice"*),
  - `10.1016/j.jal.2010.08.001` (self-record).
  None solves `@`-free $\mathrm{SAT}_{\mathsf{ER}}(\{\Diamond, (\Box,) \downarrow\}, \mathcal{L})$.

---

## 4. Direct Verifier Check

- Executed `.venv/bin/python -u targets/meier-0906.1489-hybrid-affine-er-nofree/verify.py`: exited **`0`** (`Suite 0–4 PASS`, `PASS`).
- AST check: `lines=572`, `floats=[]`, `divs=[]`, `rands=[]`.

---

## 5. Disclosures, Paywalls, and Coverage Gaps

1. **Paywalls & offline monographs:** ScienceDirect VoR PDF (`doi:10.1016/j.jal.2010.08.001`) is gated, mitigated by inspecting the full 20-page accepted peer-reviewed Manchester postprint (`MMSTWW_2010_JAL.pdf`). Offline/non-arXiv works (e.g., Arne Meier 2011 PhD thesis, *J. Logic, Language and Information* 2009 paywalled VoR, citing DOI PDFs) were not directly downloaded, though Arne Meier's own March 2026 survey (`2603.05055v1 L2316–2320`) directly confirms the `Meier2010:hybrid` affine gaps remain open.
2. **Non-peer-review disclosure:** Internal verification and literature audit only; not external peer review.
