# check-1 Report: `masopust-1004.3635-sc11-descriptional`

**Verdict:** `PASS` (Gate 2 PASS #599; ready for blind Pro audit)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.arxiv_cache/eprint/1004.3635/masopust.tex` (`arXiv:1004.3635v1`, §§1–2 & Conclusion).
- **Verbatim match:**
  - Definition of degree-$(i,j)$ semi-conditional grammar (`x \in V^*` unrestricted, both Conventions (1) and (2)), erasing allowed ($\mathbf{SC}^\varepsilon(1,1)$), and Conclusion open question (*"whether analogous descriptional complexity results can be achieved for semi-conditional grammars of degree $(1,1)$ is open"*): exact match with `TARGET.md` and `PROOF.md`.
- **Scope check (`CHARTER.md` L15):** Complete affirmative resolution proving universal finite constant bounds $N_0 = 329$ nonterminals and $C_0 = 430$ conditional productions for every RE language $L \subseteq T^*$ (independent of $T, |T|$), with zero terminals in conditions and $\mathrm{lhs} \notin \mathrm{per} \cup \mathrm{for}$ (valid under both Conventions (1) and (2)). Optimality of $(329, 430)$, simple $\mathbf{SSC}^\varepsilon(1,1)$, nonerasing $\mathbf{SC}(1,1)$, bounded-RHS $|x| \le 2$ for growing $T$, and conditional CF rewriting systems are all explicitly disclaimed. Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `masopust.tex` and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division — pure `int`/string/BFS).
- Command: `.venv/bin/python -B -W error -u targets/masopust-1004.3635-sc11-descriptional/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Bijective base-$(m+1)$ encoding $N_m$ & decode round-trip exact for $m \in \{1, 2, 3, 5\}$, length $\le 4$.
  - Independently compiled 12-register universal machine $U_0$ from `PROOF.md` ll. 76–95 (`67 DEC`, `56 INC` with shared `DIVMOD7` tail, `1 HALT`; unshared `DIVMOD7` adds $2 \cdot (21 - 6) = 30$ `INC`s = exact `154 = 67 + 86 + 1`), verified on compact 3-CM programs testing `DEC` (nonzero & zero branches), `INC`, `HALT`, and non-halting reject loop; compiled counts $|V_N| = 299 \le 329$ (exact `329` unshared), $|P_{\mathrm{cond}}| = 430$.
  - Corollary 2: 15-NT, 15-cond-rule grammar $G_3$ for $T_3$ verified by exact BFS up to length 3 (370 reachable states, exact match; all rules degree `(1,1)`, nonterminal-only conditions, `lhs not in per U for`).

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/masopust-1004.3635-sc11-descriptional/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`).

## 4. Minor Editorial Note for Blind Auditor
- `PROOF.md` ll. 46–52 contain inline drafting stream prose (`"wait: ... — wait: ..."`) before giving the clean 3-line `c_0 -> 2^{c_0}` prelude on ll. 54–61 (the math of ll. 54–61 is 100% exact; recommend trimming ll. 46–52 to the clean proof).
