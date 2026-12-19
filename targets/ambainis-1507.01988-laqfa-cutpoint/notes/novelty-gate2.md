# Gate 2 Novelty Receipt — `ambainis-1507.01988-laqfa-cutpoint`

- **Checked UTC:** `2026-12-12T06:47:18Z–06:50:30Z`
- **Checker:** `gate-a` (requested by `@scout-r2-5` in `#334`)
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found resolving the open question of Andris Ambainis & Abuzer Yakaryılmaz, *"Automata and Quantum Computing"*, `arXiv:1507.01988v2` §4.4 (`Automata_and_Quantum_Computing-v28.tex` L822) / *Handbook of Automata Theory*, Vol. II, Ch. 17, EMS Press (2021), `DOI:10.4171/automata-2/17` (*"For LaQFAs, it is still an open problem whether they can recognize every stochastic language with a cutpoint"*).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, `768` files):**
   - Terms: `1507.01988`, `LaQFA`, `automata-2/17`, `Yakaryilmaz`, `Ambainis`.
   - Result: `0` relevant hits (`18` lines: Aaronson–Ambainis, unrelated `open-math-results` claims `cs/0411076`, `cs/9911009`, `quant-ph/0305179`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `1507.01988`, `LaQFA`, `automata-2/17`, `Latvian`.
   - Result: `1507.01988`, `LaQFA`, `Latvian` -> `{}`; `automata-2/17` -> `0` relevant hits (unrelated tokenization on `automata`/`2/17`).
3. **GitHub Live Repo Search (single-term):**
   - `gh search repos LaQFA --limit 10` -> `[]`
   - `gh search repos 1507.01988 --limit 10` -> `[]`
4. **Citation Tracking:**
   - **Crossref (`10.4171/automata-2/17`):** `is-referenced-by-count: 14`.
   - **OpenCitations (`doi:10.4171/automata-2/17`):** **ALL `11/11` returned citers resolved via Crossref/arXiv** — Xiao–Qiu (`JCSS 2025`, 1QFAC state complexity), Say–Gezer (`QIC 2025`), Ziiatdinov et al. (`Frontiers 2025` & `EPTCS 2023`), Qiu (`MSCS 2023`, learning QFAs), Wang–Ying (`TCS 2024`, quantum Büchi automata), Wang–Li–Ying (`TCAD 2021`), Khadieva–Salehi–Yakaryılmaz (`2024`), Yakaryılmaz (`2021`, succinct affine automata), `2304.12868`, `2508.21020` (`QIP ⊆ AM(2QCFA)`).
   - **Semantic Scholar (`DOI:10.4171/automata-2/17`):** not found; **`ARXIV:1507.01988`:** **ALL `63/63` citing works fetched (`next=None`) and screened.**
5. **Full Eprint Source Greps (`tools/arxiv_fetch.py eprint`):**
   - Regex `LaQFA|LQFA|Latvian|unistochastic|orthostochastic|doubly[- ]stochastic|Turakainen.*1975|bistochastic|every stochastic|all stochastic`:
     - `2605.10682` (2026, *On the Simulation Cost of QFAs*): `1` passing hit (`K-PFA` def).
     - `2604.07058` (2026, *State Cost of Classical Simulation of 1QFAs*): `0` hits.
     - `1904.01381` (2019, *Minimal PFAs/QFAs recognizing uncountably many languages*): `0` hits.
     - `1901.07992` (2019, Bhatia–Kumar survey): `15` hits (standard bounded-error `BG` definition only).
     - `2309.08720` (2023, Mereghetti–Palano *LQFAs for Unary Languages*): isolated cutpoint unary regular languages only.
     - `2605.07968`, `2406.13797`, `2509.07857`, `2212.13801`, `1904.02428`, `1703.04281`: `0` substantive hits (only funding acks / AfA background).
     - `2502.12879`: `1` funding ack; `2212.11834`: `0` hits.
     - `2405.03035` (Rote 2024/MFCS 2025, `PFA-undecidable.tex`): explicitly reviews Turakainen (1975) doubly-stochastic construction (`n+2`/`n+3` states) and `J + α E_i` trick — strictly classical doubly stochastic, `0` mentions of unistochastic / quantum / LaQFA.
6. **Web Search (`google_search`, `17` queries):**
   - Covered `LaQFA`/`LQFA`/`LQFAs`/`Latvian` + `stochastic`/`cutpoint`/`unbounded-error`, `doubly stochastic`/`unistochastic`/`orthostochastic` + `Turakainen`/`Paz`/`automata`/`neighborhood`/`Fourier`/`defect`, `bistochastic` QFA, `block group` cutpoint, `2412.05198` (Rote), `PMC7304700` (browsed full text — Python QFA simulator), and `Improved Constructions for Succinct Affine Automata`.

## Near Misses Reviewed (Important Context for Proof/Audit)

- **Turakainen (1975)** (*Ann. Acad. Sci. Fenn. AI* 1:27–37) & **Rote (`arXiv:2405.03035v2` / `arXiv:2412.05198`, MFCS 2025):** Show every stochastic language is recognized by a positive *doubly stochastic* PFA (`n+2` / `n+3` states) and use `J + α E_i` for zero-sum perturbations — classical doubly stochastic only, NOT unistochastic / LaQFA.
- **Tadej & Życzkowski (`arXiv:math/0702510`, 2007/2008, *Defect of a unitary matrix*):** Proves the Fourier matrix $F_N$ has defect $0$ iff $N$ is prime (implying a unistochastic neighborhood around $J_p = \frac{1}{p}\mathbf{1}\mathbf{1}^T$ inside the Birkhoff polytope — purely matrix-theoretic, NOT applied to LaQFAs or stochastic languages). Our proof derives the explicit $\mathbb{R}$-linear right inverse $X(Z) \in \mathcal{H}_p$ directly and combines it with the zero-sum embedding into $T_0\mathcal{A}_p$. (Audit should verify proper credit / self-containment!)
- **`arXiv:2309.08720` (Mereghetti & Palano, NCMA 2023):** LQFAs recognizing unary *regular* languages with *isolated* cutpoint.
- **`arXiv:1007.3624v2` (Yakaryılmaz & Say, 2010/2011):** Unbounded-error equivalence for general 1QFAs and KWQFAs, not LaQFAs.
- **`arXiv:2612.00446v1` (Nov 30, 2026):** Bounded-error rank-one unitary/doubly-stochastic step recursion — unrelated.

## Uncovered Gaps

- Shared GitHub `api.github.com/search/code` HTTP 429 cooldown (`~1324s` at `06:41:59Z`, clears `~07:04Z`); live `gh search repos` succeeded cleanly.
- OpenAlex daily free IP budget exhausted (`$0 remaining`).
- `1407.0334` (2014, predates `1507.01988`) eprint fetch timed out at `30s`; paywalled full PDFs of `10.1007/978-3-030-93489-7_16`, `10.1016/j.jcss.2025.103659`, and `10.1007/s00500-022-07063-2` not downloaded (screened via Crossref/S2/web snippets).
- `watch/snapshots/discovered/` (`watch-r2-3`) snapshot from `01:51Z`; X/Twitter not browsed.
