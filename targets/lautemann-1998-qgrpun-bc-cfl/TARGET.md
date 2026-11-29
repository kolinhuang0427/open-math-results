# lautemann-1998-qgrpun-bc-cfl

- source: Lautemann, McKenzie, Schwentick, and Vollmer, "The Descriptive Complexity Approach to LOGCFL", arXiv:cs/9809114v1 (1998; JCSS 62(4):629-652, 2001), Section 5, ll. 1880-1896
- status: reported
- owner: attack-2
- attack_started: 2026-11-29T01:04:43Z
- updated: 2026-11-29T02:55:00Z
- identifiers: arXiv:cs/9809114v1 §5; FO(QGrp^{un}) vs BC(CFL) separation

## Statement (quoted verbatim)

From `arXiv:cs/9809114v1`, Section 5 (ll. 1880–1896):
> "We have trivially used $\mathrm{BC}(\mathrm{CFL})$ (in fact $\mathrm{posBC}(\mathrm{CFL})$ sufficed) to witness the separation between $\mathrm{QGrp}^{\mathrm{un}}\mathrm{FO}$ and $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$. But what is $\mathrm{BC}(\mathrm{CFL})$ exactly, and what techniques are available to prove that a language is not in $\mathrm{BC}(\mathrm{CFL})$? ... We have several good candidates for membership in $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})\setminus\mathrm{BC}(\mathrm{CFL})$, but so far have been unable to prove these two classes different."

## Origin Year & P-vs-NP Connection

- **Origin year:** 1998 (`arXiv:cs/9809114v1`; JCSS 2001).
- **P-vs-NP connection:** Descriptive complexity via groupoidal quantifiers maps the internal fine structure of $\mathrm{LOGCFL} = \mathrm{SAC}^1 \subseteq \mathrm{NC}^2 \subseteq \mathrm{P}$, separating bounded-nesting/unary-quantifier fragments from $\mathrm{FO}_{\mathrm{bit}}(\mathrm{QGrp}) = \mathrm{LOGCFL}$ and probing complement-closure limits of context-free / tree-evaluation complexity below $\mathrm{P}$.

## Gate 1 Novelty Receipt

- Checked at `2026-11-28T23:23:29Z`–`23:26:56Z`.
- `targets/`: no existing `qgrpun` or `bc-cfl` target (`lautemann-1998-reg-qgunfo` settled the distinct §5 question `REG \ (REG cap Q_G^{un} FO)`).
- `tools/novelty_grep.py "QGrp" "BC(CFL)" "groupoidal quantifier"`: `0` hits across `1,119` files.
- `tools/isitsolved_watch.py query "FO QGrp BC CFL groupoidal quantifier"`: `counts={}`.
- `tools/arxiv_fetch.py query 'cat:cs.CC AND all:"groupoidal"'`: returned only `cs/9809114v1` plus unrelated semigroup/graph-reachability papers (`1802.00659v3`, `2606.21103v2`, `1408.2812v2`).
- `gh search code "BC(CFL)"` / `search_web` (1998–2026): no separation $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}}) \setminus \mathrm{BC}(\mathrm{CFL}) \neq \emptyset$ found.

## Screening Summary & Two-Line Verdict

- Proved by Parikh semilinearity induction that every unary language in $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ (without $\mathrm{BIT}$) is regular (ruling out unary separations), verified an explicit 6-element groupoid $G_1$ for padded $0^k 1^k$ across all $9{,}840$ strings of length $\le 8$ (`notes/probe_qgrpun.py`), and showed $L_{\mathrm{nest}}$ and $L_{\mathrm{same}}$ collapse into $\mathrm{BC}(\mathrm{CFL})$.
- **Verdict:** Screened open (`status: screened`); isolated FIFO inner-product parity $L_{\mathrm{xor}} = \{ x \$ y : |x|=|y|, \, \sum x_i y_i \equiv 1 \pmod 2 \} \in \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ as a clean non-unary separation candidate (`notes/screen-1.md`).
