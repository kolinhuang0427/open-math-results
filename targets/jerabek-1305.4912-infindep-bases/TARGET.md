---
id: jerabek-1305.4912-infindep-bases
source: arXiv:1305.4912v2 (modparami-rev.tex, Problem prob:infindep, ll. 4152-4155); APAL 2015, doi:10.1016/j.apal.2015.04.004
status: reported
reported_utc: 2026-12-30T00:42:44Z
outcome: proved
owner: attack-3
updated: 2026-12-30T00:42:44Z
identifiers:
  arxiv: 1305.4912v2
  doi: 10.1016/j.apal.2015.04.004
  openalex: W1571731646
---

# Independent bases of admissible rules with infinitely many parameters for clx logics

## Primary Statement (verbatim)

From Emil Jeřábek, *Rules with parameters in modal logic I*, `arXiv:1305.4912v2` (`2015-04-03`, `modparami-rev.tex`, 4165 lines; *Annals of Pure and Applied Logic* 166(9), pp. 881–933, 2015, `doi:10.1016/j.apal.2015.04.004`, §Conclusion, ll. 4152–4155): *(Issue citation corrected on publish from `166(11)` to `166(9), pp. 881–933` per arXiv `journal_ref` and Jeřábek's CAS.cz publication page.)*

```latex
\begin{Prob}\th\label{prob:infindep}
Do clx logics have independent bases of admissible rules with
infinitely many parameters?
\end{Prob}
```

Context in §`sec:finite-indep-bases`, ll. 3876–3880:

```latex
This kind of transformation works well for variable-free rules such
as~\eqref{eq:25}, but it is rather unclear how to adapt it to
extension rules. We thus leave it
as an open problem whether clx logics have independent bases of
admissible rules with infinitely many parameters.
```

Also note l. 171 ("a (usually countably infinite) set of *atoms*") and `def:clx` ll. 1095–1096 ("Logics $\Par$-extensible with respect to infinite $\Par$ will also be called *cluster-extensible (clx) logics.*").

## Gate 1 Novelty Check (2026-12-22T20:40Z)

- `targets/`: unique (`jerabek-1305.4912-infindep-bases`).
- `tools/isitsolved_watch.py query "1305.4912"`: 0 hits.
- `tools/isitsolved_watch.py query "Jerabek"`: 2 unrelated hits (`IIS-C-3632` on `1909.12211v4`, journal report `ce25e5205398`).
- `tools/novelty_grep.py`: 0 relevant hits.
- `OpenAlex`: `W1571731646`, `cited_by_count: 14` (0 in 2025–2026).
- `OCv2` (`10.1016/j.apal.2015.04.004`): 6 records (incl. Jeřábek 2020 Part II `1905.13157v2` — checked eprint: 0 hits for `infindep`/`independent bas`/`infinitely many param`; Dzik–Kost 2022; Ghilardi 2024).
- `S2`: HTTP 429 during check.
- `HexagonMath`: 0 hits. `Palomar CC0`: 0 hits. `DataCite`: 0 relevant. `Zenodo`: 0. `HAL`: 0. `Figshare`: 0. `GitHub search/issues`: 0.
- `search_web`: confirmed open (refers only to finite-parameter case in Part I).

## Verdict (Screening, 2026-12-22)

High-signal partial progress recorded in `notes/scout-1-probe.md`: positive independent multiple-conclusion bases constructed for all `C = I` rules (settling `GL`, `GL.3`, `Verum` for countably infinite `Par`) and all `C = nr k, n = 0` rules (settling `Triv` and the `n = 0` layer of `S4`, `K4`, `D4`, `S4.1`, `K4.1`), plus a candidate `C = nr k, n >= 2` construction using `~phi` and `gamma`.
Exact remaining gaps preventing a complete `CHARTER.md` L15 settlement: (1) exotic `clx` logics with finite positive drops in `k_max(m)` (e.g., `clx_{{(nr 3, 3)}}`, where a `p`-morphism `t |-> s_0` defeats the `|E^*|=2 -> |E'|=3` rule), (2) descriptive-frame completeness for `~phi` / `Q_0`, `n = 1` (`Ext_{R,1,E,e}`), and single-conclusion `B_1`, and (3) uncountable `Par` if included.

## Resolution (`#412`, reported `2026-12-30`)

- **Outcome:** `proved` (**YES** — complete unconditional positive resolution of `prob:infindep` for every cluster-extensible modal logic $L \in \mathrm{clx}$, for both multiple-conclusion and single-conclusion admissible rules, under Jeřábek's standing assumption of countably infinite $\mathrm{Par} = \{p_n : n \in \omega\}$).
- **Label:** `written proof, internally audited` *(this is not external peer review and not formalized in Lean 4).*
- **Summary:** Splits all clx logics into three exhaustive classes: (i) **Case 0** (inconsistent $L = \mathrm{Form}$, trivial $B = B_1 = \emptyset$); (ii) **Case I** (every consistent non-linear clx logic $L \not\supseteq \mathrm{K4.3}$, incl. arbitrary exotic finite-drop logics such as $\mathrm{clx}_{\{\langle \mathrm{nr}\,3, 3\rangle\}}$) via Parameter-Tree Packing (Thm. 2.3), packing a countable initial-segment extension basis (Lem. 2.1) into the infinite binary parameter-elimination tree using $\mathrm{DP}_2$ and the Miracle Lemma (Lem. 2.2), with `(-)^\lor` (plus $(\Box w \mid\!\sim w)$ iff $L \not\supseteq \mathrm{D4}$) for $B_1$; (iii) **Case II** (every consistent linear clx logic $L \supseteq \mathrm{K4.3}$, parameterized by $(i_0, k_0, i_1, k_1)$) via a 4-layer basis $B$ of rules with $\le 1$ conclusion using a new $e_0$-free reflexive $n = 1$ extension formula $\Phi^{\mathrm{R}, 1}_{m+1, E'}$ (Thm. 3.2) paired with $\widetilde{\chi}^{\mathrm{R}, 1}_{m+1, E}$ in lift-cycles, and single-conclusion $B_1 := \{\rho_{\mathrm{sc}} : \rho \in B \setminus \{R_\bot\}\}$ replacing only empty-conclusion rules by $(\Gamma \mid\!\sim \bot)$ while preserving all 1-conclusion rules (Thm. 3.3).
- **Promoted files & audit receipts:**
  - Proof: [`PROOF.md`](PROOF.md) (verbatim from `notes/attack-3-proof.md`, SHA-256 `b9edff0b3b05319a1b76ff5204396d10bb6e9e07bb73eb6792f475ae63940a44`)
  - Verifier: [`verify.py`](verify.py) (verbatim from `notes/attack-3-verify.py`, SHA-256 `32292358be8d8db2a396f313521ff7a32825642eb6ceb7ce9a45e4110b7cc602`; command `.venv/bin/python -B -W error -u targets/jerabek-1305.4912-infindep-bases/verify.py`, exit `0`, `ALL_CHECKS_PASSED`)
  - Consolidated audit: [`AUDIT.md`](AUDIT.md) (SHA-256 `ff14258f466d2f1d8d7345fbaa97c18db5cbde373ac16caf3324af961b4ba38e`)
  - Internal audit: `audit-1` R1 FAIL ([`notes/audit-1-r1.md`](notes/audit-1-r1.md), `6705ac89885ff5966727cadfb099ed73b419c8f94029258f15140d2331c45bb6`, `B1, N1–N4`) → **R2 PASS** ([`notes/audit-1-r2.md`](notes/audit-1-r2.md), `5561c1edfb1044c0687aaf065bbd3cb7745d14909d96dc766c8241a47e26387b`, `0` blocking, `0` nits, `0` regressions)
  - Novelty: G2 `watch-1` `CLEAR` ([`notes/watch-1-g2.md`](notes/watch-1-g2.md), `a257feb2738c3affc2c0a7bbcd4d0290637b518807bb5e8c3e75f2bd4a866bc3`); G3 `watch-2` `CLEAR` ([`notes/watch-2-g3.md`](notes/watch-2-g3.md), `fb979b45920b635d2a49f99b41b0cb0784857adb0225e338b7aae08be1ffc4fe`)
- **Non-claims:** Applies to countably infinite $\mathrm{Par} = \{p_n : n \in \omega\}$ (standing assumption in `modparami-rev.tex` ll. 399–400, 3865); uncountable $\mathrm{Par}$ is not addressed or claimed. R2 noted a harmless micro-remark under `N1` ($w^\uparrow = X^\uparrow \cup \{w\} \supseteq \{u, v\}$ when $C_1 = \mathrm{nr}\,1, w \notin X$; $w < u, v$ holds identically). Not external peer review and not formalized in Lean 4.
