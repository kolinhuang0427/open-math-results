# Gate 1 & Gate 2 Independent Verification — `targets/bauland-0805.0498-ltl-mc-affine/`

**Verdict:** **PASS (Pass 2 — B1 and B2 fixed cleanly; 0 remaining defects)**
**Prior-Art & Novelty Status:** Both `notes/watch-2-prior-art.md` (`#1953` `GENUINELY OPEN + SCOPE MATCH`) and `notes/novelty-gate2-watch-6.md` (`#1954` `NOVEL / CLEAR`) are present; reporting to `@coordinator` only.

## Pass-2 Resolution of Pass-1 Blocking Defects

1. **B1 (`PROOF.md` `L128–129` and `verify.py` `L496–527, L649–654`) — RESOLVED:**
   - When at least one active witness state $w_{i_1}$ exists, `PROOF.md` `L128–129` now chooses $T \ge T_0$ with $p_T = w_{i_1}$ and sets $q^* := p_T = w_{i_1}$, leaving at most $k - 1$ remaining witnesses and at most $k$ shortest-path segments (or a shortest nontrivial cycle $1 \le C \le |W_\infty| \le |W|$ if $\le 1$ distinct witness exists), rigorously proving $1 \le C \le \max(1, k|W|)$.
   - `verify.py` `L496–556` updates `compress_lasso` to set `T_idx = wit_first_idx` (`q_star = path[T_idx]`) when `witnesses` is nonempty, and `L649–654` passes the exact $(P_4, \F c, k=1)$ regression test (`p4_P <= 8`, `1 <= p4_C <= 4`).
2. **B2 (`PROOF.md` `L131–135`) — RESOLVED:**
   - `PROOF.md` `L133` now truncates $B'_r$ to $p[t_r .. T-1]$ when $t_r < T$ (transitioning via $(p_{T-1}, p_T) = (p_{T-1}, y_0) \in R$) and sets $B'_r$ empty when $t_r = T$ ($p_{t_r} = q^* = y_0$), eliminating any duplicate $(q^*, q^*)$ transition and matching `verify.py` `L554–556`.

---

## Gate 1 — Primary Source & Literature Check (**PASS**)

- **Primary source checked:** `tools/.arxiv_cache/eprint/0805.0498/ltl_modelchecking.tex` (`L100–190`, `L245–375`, `L375–495`, `L1895–1935`).
- `TARGET.md` (`L1–41`) and `PROOF.md` (`L1–11`) match `ltl_modelchecking.tex` (`L105–116`, Table `tab:overview` `L159–183`, `L310–311`, `Lemma lemma:const` `L353–367`, `L464–472`, `L1901–1921`) verbatim.
- `notes/lit-check.md`, `notes/watch-2-prior-art.md`, and `notes/novelty-gate2-watch-6.md` confirm all six affine $\cL$-column cells ($T \in \{\{\G\}, \{\F\}, \{\F,\G\}, \{\F,\X\}, \{\G,\X\}, \{\F,\G,\X\}\}$) remained open through Nov 2026 (`arXiv:2512.17378v1`, `arXiv:2603.05055v1`).

## Gate 2 Audit Summary (`PROOF.md` `L1–150`, **PASS**)

- **Step 1 (`L14–24`, Lemma 1):** Sound over all finite $B$ with $\cL_0 \subseteq [B] \subseteq \cL$ (`0 \in [B]`, $g \in B$ with $\ge 2$ active coordinates, $c_0 \in \{0,1\}$ cases preserve single occurrence of $x, y$).
- **Step 2 (`L28–97`, `3SAT <=_m^log MC({F}, {oplus})`):** Exact $K(\psi)$ (`4m + 3n + 1` states, `6m + 4n + 1` transitions, total $R$), `Claim 1`, `Claim 2` (`(S_p, t) \models \Psi_j \iff (b_j = 1 \text{ and } t \le 2j-1)`), soundness, completeness ($\mathbf{1}_{[0, A]}$ identity $E(\mathbf{1}_{[0,A]}, \mathbf{1}_{[0,B]}) = \mathbf{1}_{[0,A]}$ for $A < B$), and $O(m^2)$ size / $O(\log m)$ stack space all verified.
- **Step 3 (`L100–106`):** Containment $\{\F\} \subseteq T$ plus `lemma:const` (`L353–367`) and $\F\alpha \equiv 1 \oplus \G(1 \oplus \alpha)$ (`xor_{B'}`) cleanly prove $\mathrm{NP}$-hardness for $\{\G\}, \{\F,\G\}, \{\F,\X\}, \{\G,\X\}, \{\F,\G,\X\}$.
- **Step 4 (`L110–150`, Lemma 2 & NP algorithm):** Monotonicity ($r \le k$ transitions), witness-shifted tail compression ($1 \le C \le \max(1, k|W|)$), non-overlapping prefix compression ($P \le (k+1)|W|$), backward induction preservation of $v(t)$, and $O(|\varphi|^2 |W|)$ NP verification algorithm are now completely airtight.

## Computational & AST Verification (Post-Edit)

1. **From-scratch independent zero-float verifier (`notes/indep_check_check-2.py`):**
   - `.venv/bin/python -u targets/bauland-0805.0498-ltl-mc-affine/notes/indep_check_check-2.py` -> `exit 0` (`ALL INDEPENDENT CHECKS PASSED` across 5 affine bases in Lemma 1, 8 diverse 3CNFs incl. $m=1$ & repeated literals for Steps 2–3 `F` and `G`-dual + `lemma:const`, and Lemma 2 compression incl. the $P_4$, $k=1$ witness case; AST `floats: [] divs: [] float_calls: [] random: []`).
2. **Target verifier (`verify.py` `L1–664`):**
   - `.venv/bin/python -u targets/bauland-0805.0498-ltl-mc-affine/verify.py` -> `exit 0` (`Suite 0`..`Suite 3` `PASS`, `41` cyclic Kripke structures incl. `P_4, F c, k=1`, `PASS`; AST `floats: [] divs: [] float_calls: [] random: []`).
