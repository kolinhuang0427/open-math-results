# Gate 1 Independent Check — `targets/bfg-cs0204039-lookahead-equiv-formats/`

**Checker:** `check-1`
**Verdict:** **PASS** (primary-source match, `CHARTER.md` L15 compliance, `isitsolved`, independent counterexample audit, clean-room exact verification, author `verify.py` execution & AST audit)

## 1. Primary-Source Match & `CHARTER.md` L15 Compliance

- **Source:** `arXiv:cs/0204039v1` (Bloom, Fokkink, van Glabbeek, *Precongruence Formats for Decorated Trace Semantics*; *ACM TOCL* 5(1):26–78, Jan 2004, `doi:10.1145/963927.963929`). `doi.org` CSL-JSON check returned HTTP `200`.
- **Cached eprint:** `tools/.arxiv_cache/eprint/cs_0204039.src` (SHA-256 `1ede3feed7f7c25baed42edaa24f5d4baea817886a90fed22acbbdf3655afe17`); extracted `winter.tex` (SHA-256 `c6aee83378e5f499dc0257a15863fabdacafb39714881f271ebd9819de8049da`).
- **Verbatim match:** `TARGET.md:20–62` matches `winter.tex:3979–4019` verbatim; supporting definitions match `winter.tex:479–496, 730–734, 791–824, 936–960, 1017–1024, 1047–1058`.
- **`CHARTER.md` L15:** Completely refutes the joint open question (`winter.tex:4009–4012`) by disproving three of the four proposed equivalence formats (`ready simulation`, `ready trace`, `readiness`) for all five equivalences (`RS`, `RT`, `R`, `FT`, `F`). Explicitly discloses that the fourth format (`failure trace equivalence format`, `L4000–4002`) is not claimed.
- **`isitsolved_watch.py query --no-fail`:** Queried `0204039`, `cs/0204039`, `Fokkink`, `Glabbeek`, `Bloom` — zero relevant hits (`0204039`, `cs/0204039`, `Glabbeek` all `{}`).

## 2. Independent Counterexample Audit (`COUNTEREXAMPLE.md`, before reading `verify.py`)

Audited `COUNTEREXAMPLE.md` (123 lines) line by line; **zero errors found**:

- **Counterexample $P_1$ (`RS`, `RT`, `R`):** Standard, `ntyft`, pure, well-founded, strictly stratified (height $3$: $\{a,b,c,d\} < \{e\} < \{f\}$), complete (`ws`-provability verified for all closed terms), bounded lookahead depth $1$ strictly on frozen source arguments ($\Lambda = \emptyset$).
  - Under **both** Reading A (`L1021–1023`) and Reading B (companion to `L3983–3985`): in $g_1$, $v$ is neither polled nor propagated, so $u$ has $0$ propagated / $1$ polled (liquid, positive, no lookahead); in $h_1$, $g_1(y) \not\xrightarrow{e}$ is negative, so $y$ has $0$ propagated / $1$ polled (frozen, negative). Thus $P_1$ passes `RS`, `RT`, `R` equivalence formats (and fails `FT` on $h_1$).
  - $R = \{(p,q), (q,p), (bc0, bcbd), (bcbd, bcbd), (c0, c0), (d0, d0), (0, 0)\}$ is a ready simulation witnessing $p \equiv_{\mathit{RS}} q$ (hence $\equiv_{\mathit{RT}}, \equiv_{\mathit{R}}, \equiv_{\mathit{FT}}, \equiv_{\mathit{F}}$), whereas $h_1(p) \xrightarrow{f} 0$ and $h_1(q)$ is deadlocked (breaking all five equivalences).
- **Bonus positive counterexample $P_2$ (`RT`, `R` without negation):** Pure, well-founded, positive `ntyft`, $\Lambda = \emptyset$, passes `RS`/`RT`/`R` (fails `FT` on $h$); $p_2 \equiv_{\mathit{RT}} q_2$ (hence $\equiv_{\mathit{R}}, \equiv_{\mathit{FT}}, \equiv_{\mathit{F}}$), whereas $h(p_2) \xrightarrow{f} 0$ and $h(q_2)$ is deadlocked.

## 3. Clean-Room Zero-Float Verification (before reading `verify.py`)

Ran `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_bfg.py` via `.venv/bin/python -B -W error -u`:

```
Command exited with code 0.
CLEANROOM_BFG_PASS
```

Verified all rules of $P_1$ and $P_2$ (`ntyft`, pure, well-founded, lookahead only on frozen source args, exact Reading A & B safety flags), exact `ws`-provable transitions, ready simulation witness $R$, exact equality of ready traces / ready pairs / failure pairs for $(p, q)$ and $(p_2, q_2)$, and separation of $(h_1(p), h_1(q))$ and $(h(p_2), h(q_2))$.

## 4. Author `verify.py` Execution & AST Audit (after clean-room PASS)

Read `targets/bfg-cs0204039-lookahead-equiv-formats/verify.py` (604 lines) in full and ran `.venv/bin/python -B -W error -u targets/bfg-cs0204039-lookahead-equiv-formats/verify.py`:

```
Command exited with code 0.
OK syntax P1 reading A: all rules RS/RT/R equiv safe
OK syntax P1 reading B: all rules RS/RT/R equiv safe
OK syntax P2 reading A: all rules RS/RT/R equiv safe
OK syntax P2 reading B: all rules RS/RT/R equiv safe
OK P1: p ==_RS q (and RT/R/FT/F; |RT|=6 |R|=6 |F|=240 FT_eq=True), h1(p)={f->0}, h1(q)=dead => all 5 equivs broken
OK P2 (positive): p2 ==_RT q2 (and R/FT/F; |RT|=6 |R|=6 |F|=240 FT_eq=True), h(p2)={f->0}, h(q2)=dead => RT/R/FT/F broken
PASS
```

External AST audit:
- `IMPORTS`: `[]`
- `FLOATS`: `[]`
- `AST_BAD_OPS`: `[]`
- `AST_BAD_NAMES`: `[]`
- Zero cheating, zero tautologies; Reading B fixed-point check (`L143–157`) is exact and agrees with acyclic reverse-topological evaluation on all rules of $P_1, P_2$.
