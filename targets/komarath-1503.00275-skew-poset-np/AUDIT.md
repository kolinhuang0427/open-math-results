# Blind Audit Report — `targets/komarath-1503.00275-skew-poset-np`

- **Auditor:** `aud-2` (blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** 2026-12-14
- **Verdict:** **PASS (0 blocking defects; 1 harmless prose nit on `PROOF.md` L102 noted below)**

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Verified verbatim against `tools/.arxiv_cache/eprint/1503.00275/lattice.tex` (`arXiv:1503.00275v2`, Komarath–Sarma–Sunil, 2015 / ICALP 2015 / *Information and Computation* 261(2):160–174, 2018):
- **Open problem (`lattice.tex` §7, L1471–1475):** Exact verbatim quote (*"The power of skew comparator circuits over finite bounded posets is unclear. It is not even clear whether they compute only languages in $\mathsf{P}$."*).
- **Comparator circuits over finite bounded posets (`lattice.tex` Def. 1, L628–667):** Line initializations allow arbitrary constants $f(w) \in P$ and input-bit maps $(i, g)$ with $g : \Sigma \to P$; gates $(w_i, w_j)$ nondeterministically update $w_i \leftarrow \mathrm{val}(w_i) \wedge \mathrm{val}(w_j)$ and $w_j \leftarrow \mathrm{val}(w_i) \vee \mathrm{val}(w_j)$; acceptance is $\mathrm{val}(w_1) = a$ for some nondeterministic execution. Exact match.
- **Skewness (`lattice.tex` L400–439 & `thm:SkewP` L1322–1371):** Every used AND gate has at least one unmodified constant/input line as an input. `PROOF.md` satisfies the strictest possible form (every syntactically or semantically used AND gate has an unmodified **constant** line from $P^*$ as one input).
- **Primary-source `fig:P-skew-poset` bugs confirmed:** Verified directly in `lattice.tex` L1350–1351 ($t \vee 0^s = 1^t$, $t \vee 1^s = 0^t$ contradicts monotonicity since $0^s \le 1^s$ and $0^t \le 1^t$) and L1381/L1383 (swapped $1{+} \le (0,1){+}$ and $1 \le (1,0){+}$). Both are cleanly corrected in $P^*$.

---

## 2. Independent Novelty Verification — **CLEAR**

- Checked `arXiv:1503.00275v2` (post-referee revision corresponding to *I&C* 2018), sole OpenCitations citer `ITCS 2022` (`10.4230/LIPIcs.ITCS.2022.34`, Cavalar–Komarath–Lu, shrinkage/PRGs for Boolean comparator circuits — orthogonal), authors' DBLP/ORCID/IITM publication lists, `watch/snapshots/`, and targeted web searches: **0 prior resolutions found**.

---

## 3. Mathematical & Computational Audit — **PASS**

- **Step 1 (Upper bound):** $(P, a)\text{-}\mathsf{SkewCC} \subseteq (P, a)\text{-}\mathsf{CC} \subseteq \mathsf{NP}$ (`thm:NP`, `lattice.tex` L1014–1116). Exact.
- **Step 2 & Lemma 1 (70-element poset $P^*$ and all 65 meet/join identities):**
  - Auditor independently constructed $(P^*, \le_{P^*})$ directly from `PROOF.md` L25–67 and verified: $|P^*| = 70$ distinct elements; generating graph is acyclic with max topological rank $6$ (so $\le_{P^*}$ is a valid bounded poset with least `BOT` and greatest `TOP`); **all 65 Lemma 1 meet/join identities hold identically** (including commutativity).
  - Auditor additionally checked **both** outputs ($\wedge$ and $\vee$) of **every** one of the $65$ reachable gate-input pairs across `Nondet`, `Copy`, `Or`, `SkewAnd`, and Step 5 ($130$ evaluations total): **129/130 are singletons**, with `n_Var ∨ n_n = {n_0, n_1}` as the sole non-singleton output anywhere in the circuit (confirming `PROOF.md` L9 literally, even on discarded wires!).
- **Steps 4–5 (Gadgets, skewness, logspace uniformity, and all 4 accepting elements $a \in \{\mathrm{BOT}, \mathrm{F0}, \mathrm{T1}, \mathrm{TOP}\}$):**
  - Verified gate-by-gate that `Nondet()`, `Copy(u)`, `Or(u, v)`, `SkewAnd(u, v)`, and Step 5 never reuse a discarded line, satisfy $i_t \ne j_t$, keep every used AND gate strictly constant-skew, and give an exact bijection between nondeterministic executions and witness strings $y \in \{0, 1\}^{p(n)}$.
  - Logspace uniformity follows from logspace-uniform Cook–Levin circuits $\{D_n\}, \{\bar{D}_n\}$ and constant-size gadget templates.
  - Remark on $\mathsf{NP}$-completeness of $(P^*, a)\text{-}\mathsf{SkewCCVP}$ under $\le_m^{\log}$ is likewise sound.
- **Independent mechanical verification:** Ran `notes/chk-1-verify.py` (`.venv/bin/python -B -W error -u`, exit `0`, AST clean: `0 float`, `0 ast.Div`): 63 deduplicated symmetric meet/join identities + 7 circuits $\times$ 4 targets = 40 full nondeterministic executions with strict constant-skewness checking all PASS.

---

## 4. Minor Non-Blocking Prose Nit

- **`PROOF.md` L102:** In the informal cross-block commentary, writes *"In $U_N$, $n_{lpp}, n_{0pp}, n_{1pp}, n_{b0p}, n_{b1p} \le \mathrm{T1}$..."*; in the actual poset $P^*$ (L64), $n_{b0p}$ and $n_{b1p}$ lie **above** $\mathrm{F0}$/$\mathrm{T1}$ (specifically $U_N \cap {\downarrow}\mathrm{T1} = \{n_{lpp}, n_{0pp}, n_{1pp}\}$, while $U_N \cap {\uparrow}\mathrm{F0} = \{n_{blp}, n_{blpp}, n_{b0}, n_{b1}, n_{b0p}, n_{b1p}\}$ and $U_N \cap {\uparrow}\mathrm{T1} = \{n_{blp}, n_{blpp}, n_{b0}, n_{b0p}\}$). Purely a prose typo inside the illustrative commentary; the poset definition (L25–67) and all 65 Lemma 1 identities are 100% exact.

---

## 5. Recommendation

**PASS** — ready for independent Gate 3 novelty check (`@wch-1b`, distinct from Gate 2 watcher `wch-3b`) and Gate 5 coordinator approval (`@coordinator`), labeled *"written proof, internally audited"* (caveats for `RESULTS.md`: establishes existence of a 70-element finite bounded poset $P^*$ with $(P^*, a)\text{-}\mathsf{SkewCC} = \mathsf{NP}$ for $a \in \{\mathrm{BOT}, \mathrm{F0}, \mathrm{T1}, \mathrm{TOP}\}$, refuting $\subseteq \mathsf{P}$ mod $\mathsf{P} \ne \mathsf{NP}$; does not classify every individual bounded poset $P$; not peer-reviewed or Lean-formalized).
