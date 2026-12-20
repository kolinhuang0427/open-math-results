---
source: "Olaf Beyersdorff and Oliver Kullmann, 'Hardness measures and resolution lower bounds', arXiv:1310.7627v2 [cs.CC] (2014-02-17), main.tex §6 `que:whd2ss` (L2810–2815); conference version *SAT 2014*, LNCS 8561:170–187, doi:10.1007/978-3-319-09284-3_13."
status: reported
owner: attack-2
updated: 2026-12-20T23:16:19Z
attack_start_utc: 2026-12-20T21:52:00Z
identifiers:
  - arXiv:1310.7627
  - arXiv:1310.7627v2
  - doi:10.1007/978-3-319-09284-3_13
  - que:whd2ss
  - whardness
  - semspace
  - Beyersdorff
  - Kullmann
---

# Target: Beyersdorff–Kullmann `1310.7627v2` Question `que:whd2ss`

- **Started (UTC):** `2026-12-20T18:21:50Z` (25-minute time-box until `18:47Z`)
- **Domain:** Proof Complexity (Asymmetric Width vs. Semantic Space)

## Verbatim Primary Statement (`arXiv:1310.7627v2`, `main.tex` L2810–2815)

```latex
\begin{quest}\label{que:whd2ss}
  Do there exist $F \in \Usat$ with $\whardness(F) = 2$ and $\semspace(F)$ arbitrary high?
  \begin{enumerate}
  \item How to show lower bounds on semantic space different from $\whardness$ ?
  \end{enumerate}
\end{quest}
```

*(Note: By `thm:relssts`, $\semspace(F) \ge (\resspace(F)+2)/3$, and by `lem:relssrs`, $\semspace(F) \le \resspace(F)$. Thus `que:whd2ss` is equivalent to asking whether $\whardness(F) = 2$ admits arbitrarily large $\resspace(F)$! Also $\whardness(F) = 2$ means $F \nvdash^1 \bot$ and $F \vdash^2 \bot$, i.e., every resolution step in the refutation has at least one parent of length $\le 2$.)*

## Gate 1 Novelty Receipt (`2026-12-20T18:21Z`)

- `tools/novelty_grep.py whd2ss "whd(F) = 2" "asymmetric width" "Peb"`: `0` hits for `whd2ss` or `whd(F) = 2` across `232` snapshots.
- `tools/isitsolved_watch.py query "que:whd2ss" "whd2ss"`: `0` hits.
- `INDEX.md` / `RESULTS.md`: `0` hits claiming `que:whd2ss` (explicitly listed as excluded/open in `beyersdorff-1310.7627-semspace-whardness`).
- `search_web`: No published settlement of `whd(F) = 2` with unbounded semantic/clause space (note Ben-Sasson–Nordström 2008/2011 `Peb^{OR2}` separates *symmetric* width 4/5 from space $\Omega(n/\log n)$; here we check *asymmetric* width `whd = 2`!).
- **Not covered:** S2/OA APIs currently `HTTP 429`.

## Screening Notes (`2026-12-20T18:37Z`)

**HIGH SIGNAL (`status: screened`, 12.8-yr proof-complexity classic):** Constructed 6-clause gadget $B_6 = \{\{1,2,6\},\{-3,-2\},\{-1,2,4,6\},\{-4,2\},\{-2,3,4,6\},\{-4,3,6\}\}$ and 12-clause, 9-var $F_{12} = B_6(+6) \cup B_6'(-6)$ with exact $\mathrm{whd}(F_{12}) = 2$, $\mathrm{rs}(B_6 \to \{6\}) = 3$, `rs3(B6, {-6}->bot)=False` ($61{,}861$ st), `rs3(B6, {-6,-7}->{-7})=False` ($159{,}279$ st; `notes/verify_b6_whd2.py` `PASS`), and $0$ `rs<=3` refutations of $F_{12}$ up to $35\mathrm{M}$ BFS states (`notes/scout-1-whd2ss-f12.md`).
For Pro: close mixed-clause crossing loophole to prove $\mathrm{rs}(F_{12}) \ge 4$ (hence $\mathrm{ss}(F_{12}) \ge 4$ via `con:ss3`), then test $B_6$-style chaining/pebbling escalation to unbounded $\mathrm{ss}$ (note $556/556$ random minimal `whd=2` CNFs and $4{,}164/4{,}164$ random `2+3-CNF+z` gadgets passed `rs<=3`).

## Settlement (`2026-12-20T22:53:37Z`)

**PROVED (YES) — Completely Settled** ([PROOF.md](PROOF.md), [verify.py](verify.py)):
- Constructed the explicit $4$-CNF pyramid family $\{F_{\mathrm{sub}}(\Pi_h)\}_{h \ge 1} \subset \mathrm{USAT}$ ($n = (h+1)(h+2)$ variables, $m = \frac{3}{2}h^2 + \frac{5}{2}h + 3$ clauses) with exact $\mathrm{whd}(F_{\mathrm{sub}}(\Pi_h)) = 2$ (Theorem 1) and $\mathrm{semspace}(F_{\mathrm{sub}}(\Pi_h)) \ge \sqrt{(h-160)/864} = \Omega(\sqrt{h}) \to \infty$ (Main Theorem), answering Beyersdorff–Kullmann `arXiv:1310.7627v2` Question 6.7 (`que:whd2ss`) affirmatively and providing a semantic-space lower-bound method distinct from $\mathrm{whd}$ via $\Omega^+$-induced chain-blob pebbling (Theorems 2–3), a Global Hall–Absorption quadratic black-pebble cost bound $|R(\mathcal{C})| \le 16|\mathcal{C}|^2 + 1$ (Theorem 4), and Nordström–Håstad's pyramid chain-blob multi-pebbling lower bound $\ge (h+2)/27$ (`arXiv:0803.0661v1` §6, §9–§10, with self-contained $c=1$ patch to `multipebblinglayereddags.tex` L1021–1056; cf. *Theory of Computing* 9(14):471–557, 2013, fn. 5 p. 527).
- Verified with `.venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-whd2ss/verify.py`: exit `0`, 5/5 suites `PASS`, AST check zero floats / zero `/`.
