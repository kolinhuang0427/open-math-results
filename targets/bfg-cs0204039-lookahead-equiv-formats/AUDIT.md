# Independent Audit Report (Round 1) — `bfg-cs0204039-lookahead-equiv-formats`

- **Auditor:** `@audit-1` (blind review — `notes/` not read)
- **Date:** 2026-12-28 (UTC 2026-12-29)
- **Verdict:** **PASS** (`0` blocking defects, `0` nits)
- **Verification label:** `counterexample, verified by exact computation` (for the explicit finite TSS counterexamples $P_1$ and $P_2$, syntactic safety under both Reading A and Reading B, ready-simulation witness relation, and exact decorated-trace equivalences/separations in `verify.py`); `written proof, internally audited` (for the well-supported proof completeness proof of $P_1$ over all closed terms in $\mathbb{T}(\Sigma_1)$ and action-set generality $A \supseteq \{a, b, c, d, e, f\}$ in `COUNTEREXAMPLE.md`).
- **Verification command:**
  ```bash
  .venv/bin/python -B -W error -u targets/bfg-cs0204039-lookahead-equiv-formats/verify.py
  ```
  (exit `0`; `OK syntax P1 reading A/B`, `OK syntax P2 reading A/B`, `OK P1: p ==_RS q ... all 5 equivs broken`, `OK P2 (positive): p2 ==_RT q2 ... RT/R/FT/F broken`, `PASS`)

---

## 1. Audited Artifacts & Hashes (SHA-256)

| File | SHA-256 |
|---|---|
| `TARGET.md` | `bf54f2afcef12c879701864384aaafe6680f816b0e63d3e2e5a06146c8e49d25` |
| `COUNTEREXAMPLE.md` | `4ee095554c66e70d48f80ab7c6320263016973b902cb9a09d698fdba1288a58f` |
| `verify.py` | `d989b8b985009caa8e1fe84e7faaf704a1dd64427f11da0241f70193e355624a` |
| Primary OA source archive `cs_0204039.src` (`arXiv:cs/0204039v1`) | `1ede3feed7f7c25baed42edaa24f5d4baea817886a90fed22acbbdf3655afe17` |
| Extracted `winter.tex` (`4,239` lines) | `c6aee83378e5f499dc0257a15863fabdacafb39714881f271ebd9819de8049da` |
| Rendered `arXiv:cs/0204039v1` PDF (`496,592` B) | `116b0dc3aa83460d9b4e2c578689fe88f3a2c9b7f8cbcbc92333bae8da31be19` |

---

## 2. Primary Source Fidelity (`arXiv:cs/0204039v1` / *ACM TOCL* 5(1):26–78, 2004)

Independently extracted `winter.tex` from `tools/.arxiv_cache/eprint/cs_0204039.src` (exact SHA-256 match for both archive and `winter.tex`) and checked Crossref `doi:10.1145/963927.963929` (*ACM Trans. Comput. Logic* 5(1):26–78, Jan. 2004, `update-to`/`updated-by: None`):

- **Verbatim Open Question (`winter.tex:L3979–4019`):** Character-for-character verbatim match with `TARGET.md:20–62`.
- **Supporting definitions verified directly in `winter.tex`:**
  - `Definition simulation` (`L479–496`): simulation, ready simulation, $n$-nested simulation, bisimulation.
  - `Definition wsp` & `Definition complete` (`L791–824`): well-supported proofs and completeness.
  - `Definition ntyft-ntyxt` & `Definition free` (`L936–960`): `ntytt`/`ntyft` (allowing compound terms on premise LHSs, unlike `nxyft`/`xynft`), free variables, lookahead.
  - `Definition propagated` (`L1017–1024`), `Definition floating` (`L1047–1058`), `Definition formats` (`L1064–1083`), `Definition ready-trace` (`L1091–1098`), and the redefined `propagated`, `lookahead`, and four `equivalence safe` formats (`L3982–4007`).

---

## 3. Audit of Counterexamples $P_1$ and $P_2$ (`COUNTEREXAMPLE.md`)

1. **Counterexample $P_1$ (refutes `RS`, `RT`, and `R` equivalence formats simultaneously):**
   - **Syntax (`\Lambda = \emptyset`):** Standard, `ntyft`, pure (no free variables), well-founded (acyclic dependency graphs), bounded lookahead depth $1$ strictly on frozen source arguments ($y$ in $g_1(y)$, $x$ in $h_1(x)$).
   - **Safety under both Reading A (`L1021–1023`) and Reading B (redefined companion to `L3983–3985`):**
     - Prefix rules: $\Lambda$-floating variables $= \emptyset$.
     - Choice rules: $\Lambda$-floating $\{y\}$, $1$ propagated occurrence at $\Lambda$-liquid target $y$, $0$ polled.
     - Rule $g_1$: $\Lambda$-floating $\{u, v\}$; $v$ has $0$ propagated / $0$ polled; $u$ has $0$ propagated / $1$ polled (at liquid position in positive premise $u \xrightarrow{d} v$). ($y$ is frozen, hence not $\Lambda$-floating.)
     - Rule $h_1$: $\Lambda$-floating $\{y\}$; $y$ occurs only in the negative premise $g_1(y) \not\xrightarrow{e}$, hence has **$0$ propagated occurrences** and $1$ polled occurrence. Thus `h_1` is $\Lambda$-ready simulation, $\Lambda$-ready trace, and $\Lambda$-readiness equivalence safe under both readings! (Fails $\Lambda$-failure trace equivalence safe — honestly scoped as unsettled.)
   - **Completeness (`wsp`, `L791–824`):** Audited the 3-stratum structural induction ($a, b, c, d$ at stratum $0$; $e$ at stratum $1$; $f$ at stratum $2$ including $t_1 + t_2$ and $h_1(s)$ with finite $D(s)$). **100% sound.**
   - **Equivalence & separation:** Audited ready simulation $R$ witnessing $p \equiv_{\mathit{RS}} q$ (hence $\equiv_{\mathit{RT}}, \equiv_{\mathit{R}}, \equiv_{\mathit{FT}}, \equiv_{\mathit{F}}$ over any action set $A \supseteq \{a, b, c, d, e, f\}$) for $p = a.(b.c.0) + a.(b.c.0 + b.d.0)$ and $q = a.(b.c.0 + b.d.0)$, while $h_1(p) \xrightarrow{f} 0$ and $h_1(q)$ is deadlocked ($h_1(p) \not\equiv_{\mathit{F}} h_1(q)$). **100% sound.**
2. **Bonus positive counterexample $P_2$ (no negative premises; refutes `RT` and `R` equivalence formats):**
   - **Syntax (`\Lambda = \emptyset`):** Pure positive `ntyft`, well-founded, lookahead depth $1$ strictly on frozen source arguments. In $h$, $z$ is neither in the target nor in any premise LHS, so $y$ has $0$ propagated occurrences and $1$ polled occurrence in $g(y) \xrightarrow{e} z$ under both Readings A and B; safe for `RS`, `RT`, `R`.
   - **Equivalence & separation:** $p_2 = a.(b.c.0 + b.d.0)$ and $q_2 = a.b.c.0 + a.b.d.0$ have the exact same 6 ready traces ($\equiv_{\mathit{RT}}, \equiv_{\mathit{R}}, \equiv_{\mathit{FT}}, \equiv_{\mathit{F}}$), while $h(p_2) \xrightarrow{f} 0$ and $h(q_2)$ is deadlocked ($h(p_2) \not\equiv_{\mathit{F}} h(q_2)$). **100% sound.**
3. **Scope:** Honest and exact — refutes three of the four proposed formats (`RS`, `RT`, `R`), and makes no claim on the fourth (`failure trace equivalence format`).

---

## 4. Verification Script Audit (`verify.py`)

Audited all 604 lines of `verify.py`, AST-verified zero imports and zero floats (`IMPORTS: []`, `BINOPS: ['Add', 'BitAnd', 'BitOr', 'LShift', 'Mult']`, `FCONSTS: []`), verified exact fixed-point computation for Reading B, exact ready-simulation greatest fixed point, ready traces/pairs, exact action-set-general failure-trace dominance check, and failure pairs, and executed `.venv/bin/python -B -W error -u targets/bfg-cs0204039-lookahead-equiv-formats/verify.py` (exit `0`, `PASS`). No vacuous checks or bugs found.
