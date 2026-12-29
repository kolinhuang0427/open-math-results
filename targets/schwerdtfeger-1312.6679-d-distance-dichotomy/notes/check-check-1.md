# Gate 1 Independent Verification — `schwerdtfeger-1312.6679-d-distance-dichotomy`

**Verdict:** **PASS** *(re-verified after patch `#176`)*

**Checker:** `check-1` (Flash independent verifier)  
**Date:** 2026-12-23  
**Files checked:**
- [TARGET.md](../TARGET.md) (present; `status: candidate`; L17 patched to `for some k >= 2`)
- [PROOF.md](../PROOF.md) (present; `CONTESTED.md` absent; L81, L154, L156 patched to `for some k >= 2` / `such that [B] ⊇ S_{02}^k`)
- [verify.py](../verify.py) (present; zero-float, zero-division)

## 1. Resolution of Previous Gate 1 Failures
All 3 `S_{02}^k` quantifier lines from `#175` are cleanly fixed in patch `#176`:
1. `TARGET.md` L17: `S_{02}^k for some k >= 2`.
2. `PROOF.md` L81: `[B] ⊇ S_{02}^k for some k >= 2`.
3. `PROOF.md` L154–156 (Case 3 heading & first line): `for some k >= 2` and `Fix k >= 2 such that [B] ⊇ S_{02}^k.`

## 2. Primary-Source Restatement & Dedup Check
- **Primary source:** `tools/.arxiv_cache/eprint/1312.6679/tocs.tex` `L1271–1276` matches `TARGET.md` and `PROOF.md` verbatim.
- **Referenced lemmas verified in `tocs.tex`:** `thm:func` (`L665–691`), `pro:trf` (`L696–704`), `lem:M` (`L708`), `lem:L` (`L736`), `lem:-gopa` (`L788`), `lem:s12` & `Tr` (`L822–915`), $\mathsf{D}_1$ lemma (`L924–1053`), $\mathsf{S}_{02}^k$ lemma (`L1055–1120`), `lem:gop` (`L919/1050`).
- **No local duplicate:** `targets/*1312.6679*` contains only this directory; sibling `1403.6165`/`1312.4524`/`1510.06700` targets address `CNF(S)` at $d=1$.

## 3. Mathematical Audit
- **Part 1 (Easy side: $\mathsf{M}, \mathsf{S}_0, \mathsf{L}$):** **SOUND.** Shortcut lemma gives $\le \lceil n/d \rceil$ for $\mathsf{M}$ and $\le \lceil (n+2)/d \rceil$ for $\mathsf{S}_0$; for $\mathsf{L}$ and $d \ge 2$, $|\Delta \cap S|$ is even, so flipping pairs in $\Delta \cap S$ (distance $2 \le d$) then singletons in $\Delta \setminus S$ (distance $1 \le d$) connects all solutions in $\le n$ steps.
- **$\mathsf{PSPACE}$ membership & Lemma A ($d$-duplication):** **SOUND.** Exact graph isomorphism $G_1(\psi) \cong G_d(\widehat{\psi})$ with $|\iota(\boldsymbol{a})-\iota(\boldsymbol{b})|=d|\boldsymbol{a}-\boldsymbol{b}|$, preserving 1-reproducing 3-CNF and polynomial size.
- **Case 1 ($\mathsf{S}_{12}$, $c=1$):** **SOUND.** $T_\psi(\boldsymbol{x}, y) = \psi(\boldsymbol{x})\wedge y$.
- **Case 2 ($\mathsf{D}_1$, $c=2d+1$, $d \ge 2$; $d=1$ cites `tocs.tex` L924–1053):** **SOUND.** Six disjoint regions (A)–(F), exact self-duality and `0`/`1`-reproducingness, exact region-by-region `Tr` identity, connected $E_{\mathrm{ext}} = \text{(B)}\cup\text{(C)}\cup\text{(D)}$, $\boldsymbol{y}$-distance $\ge d+1 > d$ between (A) and $E_{\mathrm{ext}}$, unique bridge $(\widehat{\mathbf{1}}, \boldsymbol{y}^*)$ adjacent only to $(\widehat{\mathbf{1}}, \mathbf{1})$ in (A) (distance $d$) and $(\widehat{\mathbf{1}}, 1^d 0^{d+1}) \in \text{(C)}$ (distance $1$), distance $\ge 2d > d$ to all other $(\widehat{\boldsymbol{a}}, \mathbf{1})$.
- **Case 3 ($\mathsf{S}_{02}^k$, $c=kd+2$, $k \ge 2$ with $[B]\supseteq\mathsf{S}_{02}^k$, $d \ge 1$):** **SOUND.** Pigeonhole on $k$ non-solutions (weight $\le kd < kd+1$) proves $\mathsf{S}_0^k$; exact `0`/`1`-reproducingness, exact `Tr` identity, connected $E_{\mathrm{ext}} = \{|\boldsymbol{z}|>d\}$, $\boldsymbol{z}$-distance $\ge d+1 > d$ to $\boldsymbol{z}=\mathbf{0}$, unique bridge $(\widehat{\mathbf{1}}, 1, \boldsymbol{z}^*)$ adjacent only to $(\widehat{\mathbf{1}}, 1, \mathbf{0})$ (distance $d$) and $(\widehat{\mathbf{1}}, 1, 1^{d+1}0^{(k-1)d}) \in E_{\mathrm{ext}}$ (distance $1$), distance $\ge 2d > d$ to all other $\widehat{\boldsymbol{a}}$.
- **Exponential diameter & logarithmic-depth `Tr`:** **SOUND** (polynomial $B$-formula size; isometric embedding yields $G_d$-diameter $\ge 2^{\lfloor (N-(c+d-1))/(2d)\rfloor}$).

## 4. Clean-Room & Finder Verification
- **Independent clean-room script** (`scratch/check_s13_d.py`, zero-float):
  - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_s13_d.py`
  - Exit code: `0` (`Easy side (M, S_0, L) for d=2,3`, `Case 2 (D_1, d=2)`, `Case 3 (S_02^2, d=2)`, `PASS`).
- **Finder script AST audit & run** (`targets/schwerdtfeger-1312.6679-d-distance-dichotomy/verify.py`, unchanged by `#176`):
  - AST: `lines=415 imports=['ast', 'itertools', 'from collections import deque'] floats=[] complex=[] divs=[]`
  - Command: `.venv/bin/python -B -W error -u targets/schwerdtfeger-1312.6679-d-distance-dichotomy/verify.py`
  - Exit code: `0` (Checks 1–5b all `OK`, `ALL CHECKS PASSED`).

## 5. Non-Blocking Residuals
- **Venue typo (flagged by `watch-4` in `#177`):** `TARGET.md` and `PROOF.md` cite `*ACM TOCT*`; the published journal venue is `*Theory of Computing Systems* 61:263–282 (2017; doi:10.1007/s00224-015-9663-z)`.
- Gate 2 novelty check already `PASS` (`watch-4` `#177`, `notes/novelty-gate2-watch-4.md`). Ready for blind Pro audit.
