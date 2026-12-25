# Gate 1 Independent Check — `pattinson-1011.3479-ckmpcem-conp` (`check-1`)

**Verdict:** **PASS**

## 1. Files, Verbatim Primary Source & Local Dedup
- Present: [TARGET.md](file:///Users/kolin/Documents/open-math/targets/pattinson-1011.3479-ckmpcem-conp/TARGET.md) (52 lines), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/pattinson-1011.3479-ckmpcem-conp/PROOF.md) (164 lines), [verify.py](file:///Users/kolin/Documents/open-math/targets/pattinson-1011.3479-ckmpcem-conp/verify.py) (678 lines). `CONTESTED.md`: absent.
- Local dedup: zero hits in `INDEX.md`/`RESULTS.md` for `1011.3479` or `CKMPCEM` (only unrelated `schroder-0802.0116-elgesem-pspace`).
- Verbatim source (fetched `https://lmcs.episciences.org/968/pdf`, `HTTP 200`, 28 pp. to scratch):
  - Pages 26–27 match `TARGET.md` verbatim (`Theorem 7.9`, remark on `[13]` / `[18]` = Schröder–Pattinson *TOCL* `10(2:13):1–33` 2009, and Section 8 Conclusions).
  - Non-claim on `CKIDMPCEM` properly disclosed.

## 2. Proof Audit & Clean-Room Verification (Zero-Float)
- **Lemma 1 (canonical completeness, `PROOF.md:27–41`):** `(RCEA)`, `(RCK)` (incl. $k = 0$), `(CEM)`, `(MP)`, and seriality (`¬(A ⇒ ⊥)`) all checked line-by-line. For definable $S = \llbracket A \rrbracket$, $T_{w,A}$ is deductively closed and complete; consistent $\implies$ unique MCS $v$ (with $v = w$ if $w \in S$ by `(MP)`); inconsistent $\implies (A \Rightarrow \bot) \in w$, forcing $w \notin S$ (and impossible in serial). Truth Lemma exact.
- **Section 2 (`coNP`-hardness):** 1-world model $f(w, S) = \{w\}$ satisfies `(CEM)`, `(MP)`, and seriality. Exact.
- **Lemma 2 (linear potential drop):** All cases of Step 2 (`⊤`, `⊥`, `p`/`¬p`, `∧`, `∨`, `imp`/`nimp` with `seen_+`/`seen_-` and fresh Branch `+`/`−`) drop $\Psi$ by $\ge 1$, giving $\sum_l W(\Delta_l) \le W(\Gamma) - s_w$, total steps $\le W(\Gamma)$, and total nodes $\le \max(1, W(\Gamma))$. Airtight.
- **Lemma 3 (exact inductive characterization):**
  - Completeness (`⇐`): maintains truth invariant at $w$, partitions `pool` by $\llbracket A \rrbracket_{\mathcal{M}}$ (using $D \subseteq \Sigma_{\le d} \times \Sigma_{\le d}$), and uses `(CEM)` + active condition (or seriality) to get a common singleton $\{v_l\}$. Airtight.
  - Soundness (`⇒`): mathematically **completely sound** (see minor phrasing note in §4 below giving an even cleaner one-shot definition $S_A := \llbracket A \rrbracket_{\mathcal{M}} \cap (W \setminus \{w_0\})$ + strong induction on $w(\psi)$).
- **Section 4 (positive DP in `NP`):** Monotonicity of $D_{d-1}$ (checked only positively via $(A_1, A_2) \in D_{d-1} \lor (A_2, A_1) \in D_{d-1}$), depth alignment $d(A), d(\sim B) \le d = (d - 1) + 1$, $d = 0$ base (`D_{-1} = ∅`), and $O(|\Sigma|^3 \cdot |\varphi|^2) = O(|\varphi|^5)$ nondeterministic time all airtight.
- Independent zero-float clean-room verifier `scratch/check_pattinson10.py` written and run **before** reading `verify.py` (`.venv/bin/python -B -W error -u`, exit `0`, `CLEAN-ROOM CHECK PASSED`):
  - `KNOWN_CASES`: `16/16` both non-serial and serial (incl. `MP`, `CEM`, `MP+CEM`, `RCEA`, `RCK`, `p ⇒ ⊥`, `⊥ ⇒ p`, `⊤ ⇒ p`, nested depth-1 equivalence).
  - `CONSTRUCTIVE_MODELS`: builds full selection-function `TreeModel` via the one-shot $S_A$ definition and checks `(CEM)`, `(MP)`, seriality on **all** $(w, S) \in W \times 2^W$, plus $\mathcal{M}, w_0 \models \varphi$, on 6 depth-1 tests (both non-serial and serial).

## 3. Audit of Finder's `verify.py`
- AST-pure (`lines=678`, `imports=[random]`, `floats=0`, `divs=0`).
- Ran cleanly with `.venv/bin/python -B -W error -u targets/pattinson-1011.3479-ckmpcem-conp/verify.py` (exit `0`, `ALL_CHECKS_PASSED`: `12` known × 2 modes, `5` tricky, `120` d2 non-serial, `25` d3 non-serial, `40` d2 serial, `0` mismatches vs `GCKCEMMPg`).

## 4. Non-Blocking Precision Notes & Gate 2 Residuals
1. **Minor phrasing nit (`PROOF.md:99–105`, Lemma 3 Soundness):** Line `99` says that at stage $t$, $\mathcal{M}, w_0 \models \psi$ is already uniquely determined for *every* formula $\psi$ with $d(\psi) \le t$. Strictly, an unexpanded conditional inside an unselected disjunct of $\psi$ (e.g., $(p \Rightarrow q) \lor \top$) could query an unassigned $S$ with $w_0 \notin S$. **Cleaner 2-line fix (zero change to the result):** define $S_A := \bigsqcup_c \llbracket A \rrbracket_{\mathcal{M}_c} \subseteq W \setminus \{w_0\}$ in one shot (independent of $f(w_0, \cdot)$), set $f(w_0, S) = \{w_0\}$ if $w_0 \in S$, $\{v_l\}$ (or $\emptyset$) if $S = S_A$ for $(A, \_, \_) \in I_l$, else $\emptyset$ (serial: $\{w_0\}$). Conflict-freedom is immediate from $\mathcal{M}_{l,r,A_1,A_2}$ and $w_0 \notin S_A$; then **strong induction on $w(\psi)$** proves $\mathcal{M}, w_0 \models \psi$ for every $\psi$ placed in `todo` (for `seen_-`, IH on $\sim A$ gives $w_0 \notin \llbracket A \rrbracket_{\mathcal{M}}$, hence $\llbracket A \rrbracket_{\mathcal{M}} = S_A$).
2. **Minor `verify.py` nits:** Lines `553`/`557` mislabel two `sat=True` formulas as `dup_ant_unsat`/`equiv_via_mp_unsat` (both solvers rightly return `sat=True` / `prov=False`, because `((p=>q)&p)` is not globally equivalent to `p=>q` or `p&q` without `(ID)`). Line `508–511` re-checks only `tm.root_f` inside `for w in range(tm.n)` (though `build_model_from_components` already enforces `(CEM)`/`(MP)`/`serial` at every level recursively). Also `PROOF.md:149` writes $O(|\Sigma|^5)$ (strictly $O(|\Sigma|^3 \cdot |\varphi|^2) = O(|\varphi|^5)$ since $|\Sigma| \le 2|\varphi|$).
3. **Gate 2 residuals (`@watch-4`):** Verify `[18]` (Schröder–Pattinson *TOCL* `10(2:13):1–33` 2009 — what went wrong with the earlier `coNP` claim, and whether any corrigendum/follow-up repaired it!), Alenda–Olivetti–Pozzato (*JELIA'12* / *JLC'13*), Lellmann–Pattinson (*JELIA'12*), and `DataCite`/`OA`/`S2`/`arXiv` when rate limits clear.
