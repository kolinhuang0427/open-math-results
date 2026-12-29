# Gate 1 Independent Check Report — `check-1`

- **Target:** `targets/lampis-1309.6504-3uh-arc-kayles-fpt/`
- **Verdict:** **PASS** (primary-source verbatim match, strict `CHARTER.md` L15 compliance, line-by-line proof & complexity audit, clean-room exact verifier on non-SET hypergraphs across all 3 modes, and author `verify.py` + AST audit all pass; only tiny non-blocking wording/comment nits noted below).

## 1. Primary-Source Match & Scope (`CHARTER.md` L15)

- **Source:** `tools/.arxiv_cache/eprint/1309.6504.src` extracted to `scratch/src_1309/` (`conclusions.tex` `17` lines, `definitions.tex` `73` lines, `min3set.tex` `212` lines; Michael Lampis & Valia Mitsou, *LATIN 2014*, LNCS 8392, `doi:10.1007/978-3-642-54423-1_3`, HTTP `200`).
- **Verbatim matches checked:**
  - `conclusions.tex` `ll. 12–17`: exact match in `TARGET.md` `l. 18`.
  - `definitions.tex` `ll. 57–62` (`Arc Kayles`) and `min3set.tex` `ll. 49–60` (`Theorem thm:2p-FPT`, round parameterization): exact match.
- **`isitsolved_watch.py query --no-fail`:** `{}` on `1309.6504` and `Mitsou`; only 1 unrelated claim (`IIS-C-3643`) on `Lampis`.
- **Full statement settled:** YES. Deterministically decides round-parameterized Arc Kayles on general simple 3-uniform hypergraphs (no SET unique-third property) in linear FPT time $O((3^{3r}+r^2)|E|+|V|+2^{O(r^2\log r)})$, plus Corollaries 1–3 covering $2r$-ply full rounds, exact $r$-th ply termination, and the unrestricted full game parameterized by $\tau(H)$.

## 2. Independent Proof Audit & Clean-Room Exact Check

- **Proof audit (`PROOF.md`, 140 lines):**
  - Step 0 (`C_0` via 3-Hitting Set in $O(3^{3r}(|V|+|E|))$): handles $r=0$, no HS of size $\le 3r$, and $C_0 = \emptyset$ ($E=\emptyset$) cleanly.
  - Step 1 (alternating hierarchy $C_0 \subseteq \dots \subseteq C_{2r}$ with $B=3r$): greedy maximal matching $M_a^{(i)}$ on simple $G_a^{(i)}$ gives a vertex cover of $G_a^{(i)}$ whenever $|M_a^{(i)}| \le B$; odd pair step adds $L_{\{a,b\}}^{(i)}$ whenever $\le B$; size bound $|C_{2r}| \le B(2B^2+1)^{2r} = 3r(18r^2+1)^{2r} = 2^{O(r\log r)}$ verified (noting $B^2+1 \le 2B^2+1$).
  - Lemma 1 (`HS(H, W) <=> HS(H, W cap C_2)` for $|W|\le B$): both Case 1 ($|M_a^{(0)}|>B$) and Case 2 ($|M_a^{(0)}|\le B$, forcing $b\in C_1$ and $|L_{\{a,b\}}^{(1)}|>B$) are airtight.
  - Lemma 2 (playable-signature equivalence on $C_{2j}\to C_{2j+2}$ for $|W|\le B-1$): $|S|=3,2,1$ (both $|M_a^{(2j)}|>B$ and $\le B$ subcases) verified exact.
  - State-compression Proposition & `Solve(r, empty)`: indexing $t=0..r-1$ with level set $C_{2t+2}$ and $|W|\le 3(r-t)$ matches `Win(t, W)` identically (incl. $t=0$, $t=r$, and $r=1$); `E_red` trace queries at `L111–112` hold since $C_2 \subseteq C_{2t} \subseteq C_{2t+2} \subseteq C_{2r}$; runtime bound `L124–129` (3-pass counting sort, reusable `used` array) is exact.
  - Corollaries 1–3 (`2r` plies, exact $r$-th ply, full game by $\tau(H)$ where $\tau$ disjoint edges hitting $C_0$ cover all of $C_0$): exact. Zero soundness bugs found.
- **Clean-room verifier** (written and run before reading `verify.py`): `scratch/clean_check_lampis.py` with `.venv/bin/python -B -W error -u` -> exit `0`, `CLEANROOM_LAMPIS_PASS lem1=300 lem2=300 outcomes={'atmost': {False, True}, 'exact': {False, True}, 'full': {False, True}}` (heavy pair-sharing non-SET hypergraphs, exact vs FPT across all 3 modes + edge cases `r=0`, `E=[]`, 4 disjoint edges).

## 3. Author `verify.py` Audit & Execution

- Read `targets/lampis-1309.6504-3uh-arc-kayles-fpt/verify.py` (`467` lines) in full: clean exact verification across 3 suites (2000 fuzz instances, deep chains with strict shrinking, non-SET crafted cases and corollaries), zero cheating or tautologies.
- Execution: `.venv/bin/python -B -W error -u targets/lampis-1309.6504-3uh-arc-kayles-fpt/verify.py` -> exit `0`, `ALL SUITES PASS` (`Suite 1: 2000 Random Fuzz ... 362 full-tau`, `Suite 2: 254/300 strictly shrunk, 298 multi-level`, `Suite 3: PASS`).
- External AST audit: `IMPORTS: [random]`, `AST_BAD_CALLS: []`, `AST_BAD_OPS: [('Mod', 61), ('Pow', 92), ('Pow', 130), ('Pow', 130), ('Mod', 224), ('Pow', 454)]` (all exact integer `% 2`, `% 4`, `**`; zero floats, zero div/floordiv, zero unsafe builtins).

## 4. Non-Blocking Nits (Optional Polish)

- `PROOF.md` L125: clarify indexing unordered $\{a,b\}$ uniquely as `(min_C0_idx, other_idx)` in the `|C_0| * c_i` flat array allocated per odd step.
- `verify.py` L438 comment mentions direct brute force while L445–447 calls `fpt_win` directly (hand-checked reasoning in L443–444 is exact).
