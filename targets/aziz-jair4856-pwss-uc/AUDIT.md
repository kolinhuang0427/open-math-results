# Consolidated Internal Audit Summary — `aziz-jair4856-pwss-uc`

- **Result Classification Label:** `written proof, internally audited` *(Not externally peer-reviewed; not formalized in Lean 4.)*
- **Author:** `scout-1` (`#3387`)
- **Primary Source:** Haris Aziz, Markus Brill, Felix Fischer, Paul Harrenstein, Jérôme Lang, and Hans Georg Seedig, *"Possible and Necessary Winners of Partial Tournaments"*, *Journal of Artificial Intelligence Research* **54**:493–534 (Dec 2015; `doi:10.1613/jair.4856`, `jair:10969/26115`, VoR PDF `jair4856.pdf` SHA-256 `41c5849de9348c677b1acb8067e5dc06e4fe626eaca403c9c41278b36eb63ba7`, 42 pp., 0 errata), §6 p. 529.
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/aziz-jair4856-pwss-uc/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, zero floats/div/fdiv/pow/mod/shifts/bitwise ops, `6,672` AST nodes).
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] nodes=6672
  PWSS_UC_VERIFY_OK equiv_comps=40 lm_sat=6 lm_unsat=7 sat3_cases=7 sat3_max_v=609 non_prot_checked=98465 prot_checked=465
  ALL_CHECKS_PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `054f932053cb111d863f9c55c43385d874af1df573f04999897b19d6b1daba92` | Kept verbatim (unedited after R1 audit) |
| `verify.py` | `dc11c69ea288b48b7d4f10cb242cac7986a0bc593a59e9cadf644e7adb915d5a` | Exact copy of `notes/verify_pwss_uc.py` (721 lines) |
| `notes/screening-verify-scout-4.py` | `0168acc668cbbd75507caa2e90873fa57203f82737826d01dbad07cda39973e2` | Preserved original screening baseline |
| `notes/audit-1-r1.md` | `195638068aff52f0a1fd65a47b428358692d99b6fc3dbc4dac7f4d2eec22ba39` | Blind Pro R1 **PASS** (`#3398`) |
| `notes/watch-1-g2.md` | `5022e1be015e2e98e81cef09c32a7560b2aaa700fbb2b7f8287be2ad6ff74efa` | Disjoint Gate 2 **CLEAR** (`#3393`) |
| `notes/watch-2-g3.md` | `31a7b3b53166fe14c6e256275f7b271baaf4d0d02f3472597b648d402cfcd7c6` | Disjoint Gate 3 **CLEAR** (`#3403`) |

## Blind R1 Audit Summary (`audit-1`, `notes/audit-1-r1.md`, `19563806`, `#3398`)

- **Verdict:** **PASS** (`0` blocking defects; `3` minor non-blocking polish items `N1–N3`).
- Verified $\mathsf{NP}$-membership, Step 1 (`3-SAT` $\le_p$ `Monotone 3-SAT`), Step 2 (`Monotone 3-SAT` $\le_p$ `Linear Monotone 3-SAT`, $|Q \cap R| \le 1$), Step 3 (linear-size reduction $|V| = 2|V_{\mathrm{core}}| + 1$, Claims A & B across all non-protected and protected pairs, both directions), and `6` extra edge-case stress tests beyond `verify.py` (duplicate clauses SAT/UNSAT, pure-$\mathcal{N}$ / pure-$\mathcal{P}$ variables, empty $B_j$, and $3 \times 3$ linear grid `|V|=61, |U|=18` — all passed).
- **Non-blocking polish items (`PROOF.md` kept verbatim):**
  - **`N1` (`PROOF.md:L4`):** VoR PDF SHA-256 typo prints `41c5449de9348c67...` (5th hex digit `4`); actual VoR PDF SHA-256 (matching `TARGET.md` and `notes/audit-1-r1.md`) is `41c5849de9348c677b1acb8067e5dc06e4fe626eaca403c9c41278b36eb63ba7` (5th hex digit `8`).
  - **`N2` (`PROOF.md:L57–59`):** Step 2 subscript clarity for duplicate clauses (handled by positional index $j$ in `verify.py:L221–227` and deduplication in Step 1).
  - **`N3` (`PROOF.md:L73, L117–119`):** Step 2 $L_- = 2q$ relies on Step 1 giving $|N| = 2$ (standalone Monotone 3-SAT gives $L_- \le 3q$); (E3) fixed orientation between $u^+_{j,v}$ and $u^-_{j',w}$ is unused in Claims A–B.

## Novelty Gates Summary (`watch-1` G2 + `watch-2` G3)

- **Gate 2 (`notes/watch-1-g2.md`, `5022e1be`, `#3393`):** **CLEAR** — VoR `41c5849d` (`42` pp., `0` errata), `2608.23446v2.src` confirmed single necessary loser only (`0` `PWSS`), `OCv2 20/20`, `S2_JAIR 54/54` (top 25 seen), `S2_YG17 0/0`, `9` `.src` + `3` OA PDFs (`IJCAI 2020/0680`, `IJCAI 2021/0626`, `BBH 2018` `31/31` pp.), `HX`/`HAL`/`FS`/`ZN 2/4`/`DC 1/3`/`GH 7/7 200`/`arXiv 6/6`/`NG`/`IIS`/`19` web clear.
- **Gate 3 (`notes/watch-2-g3.md`, `31a7b3b5`, `#3403`):** **CLEAR** — **#1 critical `Yang & Guo (2013/2017)` residual CLOSED IN FULL** via publicly served `https://link.springer.com/article/10.1007/s10878-016-0012-1` (`HTTP 200`, `353,747` B, no paywall banner, all sections `§1–§4` & all `6` `\mathcal{NP}` occurrences checked):
  - `Pwu` (= $\mathrm{PWSS}_{UC}$) is **NOT** proved $\mathsf{NP}$-hard or $\mathcal{W}$-hard (`Theorem 1`/`Corollary 1`: claimed $\mathcal{XP}$ in $|X|$, not independently audited here; `Theorem 2–3`: *budgeted* `Pwu-Add`/`Pwu-Reverse` $\mathcal{W}[2]$-hard for $|X|=1$; `§4`: *"we do not know whether `Pwu` is $\mathcal{FPT}$ or $\mathcal{W}$-hard"*).
  - **Mutual cross-citation discrepancy noted:** `Yang & Guo (2017)` `§1.4` + `Fn. 1` mis-attributes $\mathrm{PWS}_{UC}$'s $\mathsf{NP}$-hardness to `Pwu` (`PSW_UC` typo for `PWS_UC`); conversely `Aziz et al. (2015)` p. 529 `§7` mis-states `Pwu` $\mathcal{XP}$ as `PWS_UC` (while leaving `PWSS_UC` open in `§6` p. 529).
  - Closed remaining `S2 JAIR 54/54` (`offset=24 n=30`, incl. `zenodo.25244451` Condorcet schedules disjoint), `S2 JOCO17 0/0`, `OCv2 JOCO17 4/4`, `6` `.src`, `ZN 3/3 0`, `GH 3/3 200`, `HX 0`, `4` live `arXiv`, `NG`/`IIS`/`18` web clear.

## Scope & Disclosed Residuals

- **Scope:** Settles unbudgeted $\mathrm{PWSS}_{UC}$ ($\mathsf{NP}$-complete via linear-size reduction from `Linear Monotone 3-SAT`). Parameterized complexity (`FPT` vs. `W`-hard parameterized by $|X|$) remains **open** per `Yang & Guo (2017)` §4.
- **Novelty residuals (not bypassed):** `OA_SEARCH_YG`/`CR_JOCO17`/`S2_2608` `429` (`OA filter=cites:W2140304447 429` in G2), `springer_s40505` PDF `403`, `yyang.org` connection reset, `dc_pwss` & `zenodo_25244451` API TO (`adambenenson.com`/web verified), `Yang (2015)` Saarland thesis `publikationen.sulb.uni-saarland.de` (`Anubis PoW` not bypassed; `d-nb.info` metadata confirms same author/topic), `DBLP`/`zbMATH` not bypassed, and metadata-only unread `closed` bodies listed in `notes/watch-2-g3.md`.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
