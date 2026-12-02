# Independent Gate 1 + Gate 2 Check (`check-2`): `yamakami-1303.1717-cfl-lowness`

**Verdict:** **PASS**

## Gate 1: Primary-Source & Novelty Audit

1. **Primary source fidelity (`tools/.arxiv_cache/eprint/1303.1717/WEB-posting-CFL-hierarchy-II-2015.tex`):**
   - Verified verbatim against `WEB-posting-CFL-hierarchy-II-2015.tex`:
     - Section 2.2 / 3.1 NPDA & many-one CFL-reducibility definitions (`L522–534`, `L548`, `L583–601`, `Claim \ref{CFL(2)-bound}` at `L657–659`, `Lemma \ref{basic-Turing}` at `L901`, `L963–979`).
     - Section 3.3 `Lemma \ref{lowness-result}` (`L1137–1149`) and the open status sentence (`L1166`: *"At this moment, it is not clear whether all inclusion relations in Lemma \ref{lowness-result}(1), except for the last one, are \emph{proper inclusions} although they are expected to be proper."*).
     - Section 4.1 `\sigmacfl{k}` definition (`L1179`) and `Lemma \ref{closure-operators}` (`L1267–1269`).
     - Section 7 Open Problem 6 (`L1970–1971`).
2. **Novelty & prior-art checks (`notes/lit-check.md`):**
   - Ran `.venv/bin/python tools/isitsolved_watch.py query "1303.1717"` (`counts={}`), `.venv/bin/python tools/novelty_grep.py "1303.1717"` (only `watch/snapshots/arxiv/` citation metadata for this candidate slug), and `ls targets/` (no duplicate or prior target resolving `low_m(CFL) = REG`).
   - Verified `notes/lit-check.md` covers Crossref, all 9 OpenCitations citing papers (`2014–2021`), `arXiv:1508.05814`, and web searches.

## Gate 2: Line-by-Line Mathematical Proof Audit (`PROOF.md` `L1–162`)

- **Theorem 1 (`PROOF.md L11–18, L22–29, L145–150`):** Reduction of `low_m(CFL) \subseteq REG` to proving `L_A \in CFL_m^A` (`A \subsetneq \Theta^*`) and `L_A \in CFL \implies A \in REG` (`A \neq \emptyset`) cleanly handles the boundary cases `A = \emptyset` and `A = \Theta^*` directly and combines with Yamakami's `Lemma \ref{lowness-result}(1)` (`L1145`) to collapse every inclusion from `REG` through `low_m(CFL)` to equality while preserving `low_m(CFL) \subsetneq CFL`.
- **Lemma 2 (`PROOF.md L33–67`):** Every requirement of Yamakami's one-way oracle NPDA (`L522–534`, `L548`, `L583–601`) is checked and satisfied: well-behavedness at $\cent$ and $\dollar$, termination of every computation path in $Q_{halt}$ within `|x| + |z_0| + 2` steps (including `r = 0`), nonempty $ACC_{M_A}(x)$, and exact equivalence $f_{M_A}(x) \cap A \neq \emptyset \iff x \in L_A$.
- **Lemma 3 (`PROOF.md L71–141`):**
  - **Step 1 (`L76–81`):** Useful CNF grammar exists since $\lambda \notin L_A$; `#`-count partition `V = V_0 \sqcup V_1` holds because usefulness gives $\alpha, \beta \in \Sigma^*$ and $w_0 \in L_G(X)$ with `#_#(w) = 1 - #_#(\alpha) - #_#(\beta) \in \{0,1\}$.
  - **Step 2 (`L83–88`):** Every $X \in V_0$ generates a unique singleton $s_X \in \Theta^+$ (forced by matching against the opposite side of `#` in $\alpha w \beta \in L_A$).
  - **Step 3 (`L90–106`):** Collapse to $G_{\mathrm{lin}}$ over $V_1$ preserves usefulness and `L(G_{lin}) = L_A`; pumping any cycle $\sigma: X \Rightarrow^* x X y$ in $\alpha x^t \gamma \# \delta y^t \beta \in L_A$ forces $|x| = |y|$, hence zero drift $\Delta(\sigma) = 0$ and uniform prefix drift bound $|\Delta(\pi)| \le D := (|V_1|-1)M$.
  - **Step 4 (`L108–141`):** Bounded-lag NFA $N$ maintains exact cursor-overhang invariants (`side = L` iff `u' = p = (v')^R w`, `side = R` iff `(v')^R = p = u' w` with `|w| >= 1`), clean `w' = \lambda` transitions back to `(Y, L, \lambda)`, finite state count bound `1 + |V_1|(1 + 2 \sum_{j=1}^D |\Theta|^j)`, and exact `L(N) = A`.
- **Corollary 4 & $\Sigma_k^{\mathrm{CFL}}$ Remark (`PROOF.md L151–162`):** Same-alphabet encoding $\phi$ (`\phi(c)=0c, \phi(#)=11`) and `M_{A,\mathrm{same}}` handle `|\Theta|=1` (Parikh) and `|\Theta|\ge 2` cleanly; remark on $\Sigma_k^{\mathrm{CFL}}$ accurately states `1303.1717` definitions (`L1137–1138, L1179`) and `L_A \in CFL(2) \subseteq \Sigma_2^{CFL}`.
- **Blocking defects found:** `0`.

## Independent & Target Verification Execution

1. **Blind independent verification (`notes/indep_check_check-2.py`):**
   - Written from `PROOF.md` and `1303.1717` TeX definitions before reading `verify.py`.
   - Command: `.venv/bin/python -u targets/yamakami-1303.1717-cfl-lowness/notes/indep_check_check-2.py` -> `exit 0` (`ALL INDEPENDENT CHECKS PASSED`), `0.27s` real, `23,085,056` bytes (`~22.0 MiB`) max RSS.
   - AST check: `floats=[] divs=[] floordivs=[] float_calls=[] random=[]`.
   - Verified: exhaustive `M_A` across 4 binary languages (`r=0,1,2`) and unary `\Theta={"0"}`; $\phi$ injectivity and `M_{A,same}` over `{0,1}^{\le 8}`; full Lemma 3 compiler on 4 tricky CNF grammars (`{\lambda}`, `(01|11)^*`, `{0w1} \cup {10}`, `(01100)^*` with multi-step `L <-> R` swings and `w' = \lambda`), proving exact infinite-language equivalence `L(N) = L(DFA)` via subset-DFA product check; witness separation sanity checks; and `L_A \in \mathrm{CFL}(2)` up to length `9`.
2. **Target script verification (`verify.py`):**
   - Read in full (`L1–794`).
   - Command: `.venv/bin/python -u targets/yamakami-1303.1717-cfl-lowness/verify.py` -> `exit 0` (`ALL VERIFICATION SUITES PASS`: Suites `0–3`), `0.84s` real, `27,901,952` bytes (`~26.6 MiB`) max RSS.
   - AST check: `floats=[] divs=[] floordivs=[219, 220, 749] float_calls=[] random=[]` (where `floordivs` are exact `len(w) // 2` halving indices for `{0^n 1^n}`).
