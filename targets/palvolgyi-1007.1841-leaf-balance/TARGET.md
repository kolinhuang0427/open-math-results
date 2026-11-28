# Target: Pálvölgyi (2005/2010) — Sharpness of the 3/2 Protocol-Tree 0-Leaf vs 1-Leaf Balance Bound

- **Status**: reported
- **Owner**: attack-2
- **Started (UTC)**: 2026-11-28T19:38:37Z
- **Attack Started (UTC)**: 2026-11-28T20:07:00Z
- **Updated (UTC)**: 2026-11-28T21:13:33Z
- **Verification**: `verify.py` PASS, `notes/indep_check_check-3.py` PASS (`#288`), `AUDIT.md` PASS (`#296`), Gate 2 (`#283`) & Gate 3 (`#308`, `notes/novelty-gate3.md`) PASS, Coordinator verified (`#324`).
- **Source**: Dömötör Pálvölgyi, *"Communication Complexity"* (2005 Master's thesis, posted 2010 as arXiv:1007.1841v1), Section 1.2–1.3, Lemma (`1007.1841`, `szakdolgozat.tex` lines 452–458).
- **Identifiers**: arXiv:1007.1841, Palvolgyi, `C^P_0`, `C^P_1`, `C^P`, protocol tree leaves, result-balanced, `cat:cs.CC`.

## Exact Problem Statement

For a Boolean function $f: X \times Y \to \{0,1\}$, let $C^P(f)$ denote the minimum total number of leaves in any deterministic communication protocol tree computing $f$, and let $C^P_0(f)$ (resp. $C^P_1(f)$) denote the minimum number of $0$-leaves (resp. $1$-leaves) in any deterministic protocol tree computing $f$ (`szakdolgozat.tex`, lines 195–196). Pálvölgyi proves (`szakdolgozat.tex`, lines 452–456):

```tex
\begin{lem} $C^P_0(f) \leq \frac{3}{2} C^P_1(f)$ unless $C^P(f) \leq 3$.
\end{lem}
\begin{cor} $C^P_1(f) \leq \frac{3}{2} C^P_0(f)$ unless $C^P(f) \leq 3$.
\end{cor}
```

And poses the open question (`szakdolgozat.tex`, line 458):

> *"However, it still remains an open question whether the $\frac{3}{2}$ can be improved or not. Even $C^P_0(f)/C^P_1(f) \stackrel{C^P(f) \rightarrow \infty}{\longrightarrow} 1$ is possible, but we do not think that is likely."*

## Origin Year & P-vs-NP / Complexity Connection

- **Origin**: 2005 (Eötvös Loránd University Master's thesis; arXiv:1007.1841 in 2010), extending Kushilevitz–Nisan (1997, pp. 19–20) and Kushilevitz–Linial–Ostrovsky (STOC 1996).
- **Connection to Complexity**: $D(f) = \Theta(\log C^P(f))$ captures deterministic two-party communication complexity and (via Karchmer–Wigderson 1990) De Morgan formula size. Whether protocol-tree complexity is asymptotically symmetric between $0$-leaves and $1$-leaves ($C^P_0(f)/C^P_1(f) \to 1$ vs bounded $>1$) measures a fundamental structural difference between communication protocols and circuit/formula models (where one-sided leaf counts need not be balanced).

## Gate 1 Novelty Receipt

Checked `2026-11-28T19:38Z`:
- `ls targets/`: no matching folder (`palvolgyi-1007.1841-leaf-balance` newly claimed).
- `.venv/bin/python tools/novelty_grep.py "1007.1841" "C^P_0" "0-leaves" "result-balanced"`: 0 hits across 1,023 files.
- `.venv/bin/python tools/isitsolved_watch.py query 1007.1841 "protocol-tree" "Palvolgyi"`: 0 hits for `1007.1841` or `Palvolgyi` (only 2 unrelated `IIS-O-0208/0209` Kilian protocol hits).
- `gh search code "1007.1841"` & web search (2010–2026): no proof or refutation of improving the $3/2$ bound or settling $C^P_0(f)/C^P_1(f) \to 1$ found.

## Triage Verdict

Strong signal: exhaustive exact DP across all $3\times 3$ (512), all distinct-row $4\times 4$ (1,820), all distinct-column $4\times 5$ (4,368) and $4\times 6$ (8,008), all $4$-one $5\times 5$ (12,650), plus 500 random $5\times 5$, hill-climbed $6\times 6$/$7\times 7$, and structured $8\times 8$ functions found **zero** violations of $|C^P_0(f) - C^P_1(f)| \le 1$ (and $C^P = C^P_0 + C^P_1$ held in 100% of checked $4\times 4$ and $5\times 5$ cases).
Recommend Pro attack: either prove $|C^P_0(f) - C^P_1(f)| \le 1$ (which would settle Pálvölgyi's open question, showing $3/2$ is tight only at $C^P=5$ and $C^P_0/C^P_1 \to 1$) or construct an explicit $C^P \ge 10$ counterexample breaking $|C^P_0 - C^P_1| \le 1$.
