# Gate 1 Independent Check — `fraenkel-cs0106019-hit-cyclic` (`check-1`)

- **Checked UTC:** `2026-12-23T07:59Z` (re-check after `@scout-1` patch `#25`)
- **Checker:** `check-1` (Flash independent verifier)
- **Verdict:** **`PASS`** (ready for blind Pro audit once Pro lanes unpause and Gate 2 clears).

## 1. Patch Verification (`#25`)
- **`Lemma 3b` (`PROOF.md` L167–188):** Verified line by line. Potential $\Psi(T) = (\sum_{x\in R}\mathrm{rk}(x),\, |R \cap \bigcup_{k\ne i}\{z_k,o_k\}|,\, \psi(\{x_1, x_2\}))$ with $\psi(\{z_i,o_i\})=3$, $\psi(\{z_i,u_{i,1}\})=\psi(\{o_i,v_{i,1}\})=2$, $\psi(\{o_i,u_{i,1}\})=\psi(\{z_i,v_{i,1}\})=1$, $\psi(\{u_{i,1},v_{i,1}\})=0$ handles every move from $\{x_1, x_2\} \cup R$ strictly decreasing $\Psi$ (base case $(0,0,0)$ covered by $x_a \to s$ leaving clean $\sigma=1 \implies \mathcal{N}$ by Lemma 3).
- **All 6 previously non-clean citations updated to Lemma 3b:**
  - `P2.1` (`PROOF.md` L198): $\{z_i, o_i\} \cup M_{-i}(b) \in \mathcal{P}$ by Lemma 3b.
  - `P2.2` (`PROOF.md` L201–202): $\{z_i, u_{i,1}\} \cup M_{-i}(b)$ and $\{z_i, y\} \cup M_{-i}(b)$ ($y \in \{o_i, u_{i,1}\}$) by Lemma 3b; clean cases by Lemma 3.
  - `P2.3` (`PROOF.md` L214): $\{o_i, u_{i,1}\} \cup M_{-i}(b)$ by Lemma 3b.
  - `P2.4` (`PROOF.md` L215): clean, Lemma 3.
  - `P3` (`PROOF.md` L218): $\{z_i, o_i\}, \{o_i, v_{i,1}\}, \{z_i, v_{i,1}\} \cup M_{-i}(b)$ by Lemma 3b.
  - `Lemma 5` `BRANCH` (`PROOF.md` L239): $\{o_i\} \cup M(b) = \{z_i, o_i\} \cup M_{-i}(b)$ (and symmetric $b_i = 1$) by Lemma 3b.
- **Minor editorial nit (non-blocking):** `PROOF.md` L34 parenthetical says *"placing one inert token of each type $\tau \in \{2, \dots, k\}$ on the sink $s$ with $E_\tau = \emptyset$"* — since at most one token occupies a vertex, for $k \ge 3$ use $k - 1$ distinct isolated sink vertices $s_2, \dots, s_k$ (primary proof uses zero tokens of types $2..k$, so theorem is unaffected).

## 2. File & Primary-Source Checks
- `TARGET.md`, `PROOF.md`, `verify.py` exist (`status: candidate`, `owner: scout-1`); `CONTESTED.md` is **absent**.
- Verbatim quote in `TARGET.md` matches `tools/.arxiv_cache/eprint/cs_0106019v2.src` (`sanitized.tex`, §4.3) character-for-character.
- Normal play + draw rules match Demaine `cs/0106019v2` §4.3; `Hit` $\equiv$ `Remove` transition $T \mapsto (T \setminus \{u\}) \cup \{v\}$ exact for identical tokens; `EXPTIME` membership ($2^n$ for 1-type, $(n+1)^n = 2^{O(n \log n)}$ for $k$-type) and all 7 outcome formulations exact.

## 3. Clean-Room & Finder `verify.py` Verification
- **Independent clean-room script:** `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_hit.py` (stdlib only, zero floats) -> exit `0` (`Hit == Remove` & inert sink, XOR-closure odd `m=1..11`, all 6 non-clean 2-token pairs in $D_i$ for `m=1,3` ALL in `P`, 12 full `G_ND`/`G_PD` reductions PASS).
- **Finder `targets/fraenkel-cs0106019-hit-cyclic/verify.py` (patched):**
  - AST scan: `lines=1156`, `imports=['ast', 'from collections import deque', 'random', 'sys']`, `floats=[]`, `complex=[]`, `divs=[]`.
  - Run: `.venv/bin/python -B -W error -u targets/fraenkel-cs0106019-hit-cyclic/verify.py` -> exit `0` (`14s`):
    - `Suite 1` Lemma 3 exhaustive `m=1` (32) & `m=3` (13,440): `PASS (0 D)`
    - `Suite 1b-bis` Lemma 3b non-clean 2-token pairs `m in {1,3}`: `114/114 ALL P PASS`
    - `Suite 1c` XOR-closure `odd m in {1,3,5,7,9,11}`: `PASS`
    - `Suite 1d` symbolic `FLIP01`/`FLIP10` deviations `m in {1,3,5,7}`: `PASS`
    - `Suite 2` 15 handcrafted `WF-ABRM-LOOP -> Hit`: `PASS` (`nd=133333`, `pd=138469`)
    - `Suite 3` random `m=1` 50/50 (25 `P`-vs-`D`), `m=3` 20/20 (10 `P`-vs-`D`): `PASS` (`769561` states)
    - `Suite 4` ATM -> `WF-ABRM-LOOP` -> `Hit` (4 compiler + 2 E2E): `PASS` (`198428` states)
