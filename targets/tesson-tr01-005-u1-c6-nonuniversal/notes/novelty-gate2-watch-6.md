# Gate 2 Novelty Audit (`watch-6`): `targets/tesson-tr01-005-u1-c6-nonuniversal/`

- **Checked at:** `2026-12-04T18:40..18:52Z` (`watch-6`)
- **Primary target:** Pascal Tesson & Denis Thérien, *"The Computing Power of Programs over Finite Monoids"*, `ECCC TR01-005` (2001, §5 Conclusion, p. 12; *J. Autom. Lang. Comb.* **7**(2):247–258, 2002 `doi:10.25596/jalc-2002-247`), settling the decoupled non-universality question for arbitrary-length programs over $U_1 \circ C_6$ (and generalized to all $(U_1)^k \circ G$ for $k \ge 1$ and finite abelian groups $G$, plus opposite wreath $C_6 \circ U_1$) = **TRUE (unconditionally non-universal)** via Prefix-Sum Normal Form + 6-step $0$-forcing Constant-Output Subfiber Theorem + mod-6 flip gadgets refuting $\mathrm{IP}_{2, m_0}$ ($m_0 = 40 \cdot 36^7 + 7$). Sibling `targets/tesson-tr01-005-u1-c6-universality/` keeps Part 2 (PLP for $U_1 \circ C_6$).
- **Direct verification (`verify.py`):** Ran `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/tesson-tr01-005-u1-c6-nonuniversal/verify.py` (`669`L): Suites `0–4` (`AST_HYGIENE`, `U1oC6=384` & `C6oU1=72`, exhaustive `U1oC6_cases=40` / `C6oU1_cases=25`, `m0=3134566563847`, `144` coefficient cases) -> `TESSON_TR01_005_U1_C6_NONUNIVERSAL_PASS`, AST `floats=[] Div=[] FloorDiv=[] random=[]`, `0` `__pycache__`, `exit 0`.
- **Repo, catalog & tracker sweeps:**
  - `tools/novelty_grep.py "U_1 \circ C_6" "U1 o C6" "u1-c6-nonuniversal" "TR01-005"`: `1` unrelated match (`tesson-2001-plp-ba2` Conjecture 4 in `isitsolved/claims.md`).
  - `tools/isitsolved_watch.py query`: `"U1 C6"` -> `counts={}`; `"Tesson"`, `"TR01-005"` -> only `IIS-C-2754` (Conjecture 4 / `BA_2`-PLP).
  - `watch/snapshots/discovered/CATALOG.json` (`2,558` repos): `0` matching monoid/program repos (`chreia/erdos-522` unrelated).
  - `gh search code` (`"U_1" "C_6" "Tesson"`, `"U1" "C6" "non-universal"`): `0` matches.
  - Zenodo API (`"Tesson" AND "C_6"`): `0` hits.
- **Citation-context & literature checks (2001–Dec 2026):**
  - Inspected `tools/.arxiv_cache/eprint/cs_0701154/logic-algebra-survey.tex` (Tesson–Thérien *LMCS* 2007, `47` S2 citers checked): `0` resolutions of $U_1 \circ C_6$ universality/non-universality.
  - Checked recent citers & follow-ups directly: Paperman–Salvati–Soyez-Martin *STACS 2023* (`10.4230/LIPIcs.STACS.2023.51`, vectorial circuits from syntactic semigroups), `arXiv:2205.01632` (*LICS 2023*, group language separation), `arXiv:2602.13100` (*ICALP 2026*, out-of-order regular membership), `arXiv:2611.03094` (transformer state tracking), Grosshans (`arXiv:1912.07992`, `2103.15659` `1/1` S2 citer), Kulkarni–Sarma–Sundaresan (*LATA 2021*, `0/0` S2 citers), plus `search_web` (`"U_1" "C_6" "Tesson" "non-universal"`): confirms Tesson (2003 thesis) and Tesson–Thérien left $U_1 \circ C_6$ non-universality open, with `0` prior proofs found.
- **Gaps / access limits disclosed:**
  - Paywalled *JALC* **7**(2) (2002, `10.25596/jalc-2002-247`) and *LATA 2021* Springer LNCS PDFs were not downloaded directly (`TR01-005` `ECCC` PDF + `Tesson2001PlpBa2.lean` verified definitions).
  - OpenAlex `works?search=...` (`HTTP 429`), Semantic Scholar paper search (`HTTP 429`), and `S2_1912.07992` (`HTTP 429`) hit shared rate limits during live lookup (mitigated via `cs/0701154` `47/47` citers, `2103.15659`, *STACS 2023*, *LATA 2021*, and `search_web`).
- **Verdict:** **PASS (NOVEL / CLEAR)**.
