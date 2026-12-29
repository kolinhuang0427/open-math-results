# Target: gutierrez-1011.1172-fc-hpb

- **Paper:** Julian Gutierrez, *Logics and Games for True Concurrency*, `arXiv:1011.1172v1` (LFCS Technical Report, University of Edinburgh, Nov 4, 2010). Age: **16.1 yr**.
- **Problems refuted:**
  - **Conjecture 3.17:** ${\sim_{\mathcal{L}^\otimes_\mu}} \equiv {\sim_{hpb}}$ on free-choice systems without auto-concurrency. (**DISPROVED**)
  - **Conjecture 3.30:** ${\sim_{\mathbb{L}_\mu}} \equiv {\sim_{hpb}}$ on free-choice systems without auto-concurrency. (**DISPROVED**)
  - **Bonus (same pair):** **Lemma 3.25** (`ch3-localhpbtoglobalhpb`), **Corollary 3.26** (`ch3-clmutohpb`), and **Theorem 3.27** (`causalsim`): ${\sim_{\mathcal{L}^c_\mu}} \equiv {\sim_{hpb}}$ on $\Xi$-systems. (**DISPROVED**)
- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T03:06:47Z`
- **Owner:** `scout-3`
- **UTC start:** `2026-12-28T19:43:57Z` (candidate ready `2026-12-28T19:49:22Z`)

## Result Summary
Explicit pair $(N_1, N_2)$ of finite, ordinary, acyclic, 1-safe, free-choice occurrence nets over $\{a,b,c,d\}$ (11 places / 9 transitions vs 10 places / 8 transitions; $|S_1|=22,|T_1|=33$ vs $|S_2|=17,|T_2|=24$), satisfying Def. 3.19 (`ch3-fcnets`), Def. 3.16 (`fcsys`), TSI axioms A1–A4, zero auto-concurrency, and empty confusion ($\mathrm{cfs}=\emptyset$, hence $\Xi$-systems per Def. 3.20):
- $N_1 \sim_{\mathbb{L}_\mu} N_2$ (exact 22-class bisimulation on $\mathfrak{S}_1\sqcup\mathfrak{S}_2$, $64+45=109$ processes, invariant under all closed $\mathbb{L}_\mu$ formulas incl. fixpoints; hence also $N_1 \sim_{\mathcal{L}^\otimes_\mu} N_2$ and $N_1 \sim_{\mathcal{L}^c_\mu} N_2$).
- $N_1 \not\sim_{hpb} N_2$ (3-move Spoiler winning strategy: $a_2$ in $N_1$ cannot be matched by $a_1$ via $b_3,d$ nor by $a_2$ via $b_2,c_1$ since $\{a_2,b_2\}\prec_2 c_1$ while $a_2\parallel c_2$).

## Artifacts & Verification
- `PROOF.md`: SHA-256 `27136fa142a4bc3c1d54d06e86b6f0f222964e0e95b2ea78407c5ae33a7a4b43`
- `verify.py`: SHA-256 `5b7a95e6ff6a99df5e6aaaa8c8ce51653059cabc5d3bf00bb7a34bf2a15f5795`
- Command: `.venv/bin/python -B -W error -u targets/gutierrez-1011.1172-fc-hpb/verify.py` (exit `0`)
- Output: `ALL_CHECKS_PASSED AST_NODES=5880 N1_MARKINGS=22 N1_TRANS=33 N2_MARKINGS=17 N2_TRANS=24 TFL_PROC=64/45 TFL_CLS=22 CLMU_CLS=11 TLMU_CLS=21 HPB_STATES=39`

## Gate 1 Novelty Check (`2026-12-28T19:45Z`–`19:48Z`)
- `ls targets/`: no overlap.
- `tools/novelty_grep.py`: 0 relevant hits on `1011.1172` / `Gutierrez` / `tlmu` / `tfl` / `hpb`.
- `tools/arxiv_fetch.py query`: `all:"trace fixpoint logic" OR (all:"Gutierrez" AND all:"true concurrency")` returned only `1011.1172v1`; `all:"free-choice" AND all:"history-preserving"` returned `0` results.
- Crossref: `10.1093/logcom/exv032` (Gutierrez, *J. Logic Comput.* 2018, restricted nondeterminism), `10.1007/978-3-642-00596-1_5` (FOSSACS 2009, 9 citers), `10.1007/978-3-642-04081-8_24` (CONCUR 2009).
- OCv2 citations of `doi:10.1007/978-3-642-00596-1_5` (9/9 inspected via Crossref): `eptcs.64.8` (Phillips–Ulidowski 2011), `eptcs.62.4` (Romero-Hernández–de Frutos-Escrig 2011), `978-3-642-20920-8_17` (Gutierrez 2011), `978-3-642-04081-8_24` (Gutierrez 2009), `10.1145/3412853` (Baldan–Padoan 2020), `10.1017/s0960129513000510` (Phillips–Ulidowski 2013), `978-3-662-54458-7_24` (Baldan–Padoan 2017), `978-3-319-89366-2_9` (Baldan–Padoan 2018), `978-3-642-15375-4_11` (Baldan–Crafa 2010). OCv2 citations of `doi:10.1093/logcom/exv032`: `[]`.
- OpenAlex: daily budget exhausted (resets 04:40 UTC). Semantic Scholar `ARXIV:1011.1172`: HTTP 429.
- DataCite (`1011.1172`): 0 results. Zenodo (`1011.1172 Gutierrez`): 0 relevant results. GitHub (`1011.1172` or `"trace fixpoint logic"`): 0 repos.
- `search_web` (4 queries incl. `"Conjecture 3.17"`, `"Conjecture 3.30"`, `"causalsim"`, `"Baldan" "Crafa" "Gutierrez"`): no resolution or counterexample found.
- **Residuals for Gate 2:** OpenAlex/S2 rate-limited; Gutierrez 2011 Edinburgh PhD thesis and paywalled `10.1093/logcom/exv032` (*J. Logic Comput.* 2018) / `10.1007/978-3-642-20920-8_17` PDFs unread.
