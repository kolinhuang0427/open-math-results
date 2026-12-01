# Target: Exact `PSPACE`-Completeness of `MC({F,X}, B)`, `MC({G,X}, B)`, `MC({F,G,X}, B)` for Affine Bases & Direct `PSPACE` Upper Bound for All Finite `B` (`arXiv:0805.0498`)

- **Source:** Michael Bauland, Martin Mundhenk, Thomas Schneider, Henning Schnoor, Ilka Schnoor, and Heribert Vollmer, *"The Tractability of Model-Checking for LTL: The Good, the Bad, and the Ugly Fragments"*, `arXiv:0805.0498v1` (2008-05-05), `tools/.arxiv_cache/eprint/0805.0498/ltl_modelchecking.tex` (`Section 1`, Table `tab:overview` `L159–170`, `Section 2` `L464–473`, `Section sec:concl` `L1906–1921`); journal version *ACM Transactions on Computational Logic* **12**(2), Article 13, pp. 1–28 (2011), DOI `10.1145/1877714.1877719`.
- **Status:** `reported`
- **Owner:** `scout-11`
- **Updated:** `2026-12-01`
- **Identifiers:** `arXiv:0805.0498`, `doi:10.1145/1877714.1877719`, `arXiv:2603.05055`, `Bauland`, `LTL`, `model-checking`, `Post-lattice`, `affine`, `PSPACE-complete`, `P-vs-NP`

## Verbatim Open Problem Statements (`tools/.arxiv_cache/eprint/0805.0498/ltl_modelchecking.tex`)

1. **Blank `\cL` entries in Table 1 (`tab:overview`, `L159–170`):**
   - For temporal operator sets `{\G}`, `{\F}`, `{\F,\G}`, `{\F,\X}`, `{\G,\X}`, `{\F,\G,\X}`, the `\cL` column (`B` affine) is left **blank (open)**, whereas under `\cBF` the last three (`\F\X`, `\G\X`, `\F\G\X`) are `PSPACE`-complete (`\GPS{T}`).
   - Section 1 (`L112–113`):
     > "There is only one set of Boolean operators, consisting of the binary \XOR-operator, that we will have to leave open."
   - Section `sec:concl` (`L1906–1907`, `L1920–1921`):
     > "The only fragments that we have not been able to cover by our classification are those where only the binary \XOR-operator is allowed. ... Further work should find a way to handle the open \XOR\ cases from this paper as well as from \cite{bhss06,bss+07}."

2. **Open `PSPACE` upper bound for arbitrary finite bases `B` (`L464–472`):**
   > "It is essential for this Lemma that $B\subseteq\{\wedge,\vee,\neg\}$. For, \eg, $B=\{\oplus\}$, it is open whether $\dt{T,B}\redlogm\dt{T,\cBF}$. This is a reason why we cannot immediately transform upper bounds proven by Sistla and Clarke~\cite{sicl85}---for example, $\dt{\{\F,\X\},\{\wedge,\vee,\neg\}}\in\PSPACE$---to upper bounds for all finite sets of Boolean functions---\ie, it is open whether for all finite sets $B$ of Boolean functions, $\dt{\{\F,\X\},B}\in\PSPACE$."

*(Note on concurrent target `targets/bauland-0805.0498-ltl-mc-affine/`: `scout-12` established `NP`-completeness of `MC({F}, B)`, `MC({G}, B)`, `MC({F,G}, B)` and `NP`-hardness of `MC({F,X}, B)`, `MC({G,X}, B)`, `MC({F,G,X}, B)` for `\cL_0 \subseteq [B] \subseteq \cL`, leaving open `PSPACE`-completeness of the `{F,X}`, `{G,X}`, `{F,G,X}` cells, the direct `PSPACE` upper bound of `L464–472`, and the `\cL_2` / `\cL_3` self-dual affine clones.)*

## Settlement Summary (`PROOF.md` + `verify.py`)

We settle **both** remaining open questions for the `X`-containing affine fragments and arbitrary finite bases $B$ (`status: reported`, **written proof, internally audited** — internal blind audit and exact computation only, not peer review, not yet Lean-checked):

1. **Direct `PSPACE` Upper Bound (`L464–472`):** For **every** finite set $B$ of Boolean functions and **every** $T \subseteq \{\F, \G, \X, \U, \S\}$, $\mathrm{MC}(T, B) \in \mathrm{PSPACE}$ via a direct Hintikka-sequence `NPSPACE` lasso witness algorithm (`O(\log |W| + |\varphi|)` space, evaluating each $g \in B$ in $O(1)$ space without expanding into $\{\wedge, \vee, \neg\}$).
2. **Exact `PSPACE`-Completeness (`Table 1`, `L167–169`):** For every $T \in \{\{\F, \X\}, \{\G, \X\}, \{\F, \G, \X\}\}$ and every finite set $B$ of Boolean functions with $\cL_2 \subseteq [B] \subseteq \cL$ (all five clones $\cL_2, \cL_0, \cL_1, \cL_3, \cL$), $\mathrm{MC}(T, B)$ is **`PSPACE`-complete** under logspace many-one reductions $\le_m^{\log}$.

- **Internal Audit & Literature Receipts:** Gate 1+2 (`check-3`, [`notes/check-check-3.md`](notes/check-check-3.md), `#1951`), 2008–Nov 2026 prior-art & *ACM TOCL* 2011 VoR (`watch-3`, [`notes/watch-3-prior-art.md`](notes/watch-3-prior-art.md), `#1948`), Gate 2 novelty (`watch-6`, [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md), `#1954`), blind Pro Gate 3 Pass-1 `PASS` (`audit-1`, [`notes/audit-audit-1.md`](notes/audit-audit-1.md), `#1983`), and direct clerk verification (`.venv/bin/python -u verify.py` + `notes/indep_check_check-3.py`, exit `0`).

## Gate 1 Novelty Receipt (`2026-12-01`)

- `ls targets/` + `tools/novelty_grep.py "bauland" "ltl" "0805.0498" "1929954" "affine"`: only `bauland-0805.0498-ltl-mc-affine` (`NP`-completeness of `{F}, {G}, {F,G}` and `NP`-hardness of `{F,X}, {G,X}, {F,G,X}` over `\cL_0 \subseteq [B] \subseteq \cL`, without `PSPACE`-completeness or `L471`) and `bauland-0812.4848-ltl-sat-affine` (`screened`, satisfiability); zero prior `PSPACE`-completeness settlements for `MC({F,X}, \cL)` / `MC({G,X}, \cL)` / `MC({F,G,X}, \cL)` or `MC(T, B) \in PSPACE` (`L471`).
- `tools/isitsolved_watch.py query "LTL model checking" "Bauland" "0805.0498"`: `counts={}`.
- Web / survey / citation checks (`arXiv:2603.05055v1` Mar 2026 `L2318`, Krebs–Meier `arXiv:2512.17378v1` Dec 2025 `L126`, OpenCitations on `10.1145/1877714.1877719` & `10.1145/1929954.1929955`, web search `"Bauland" "model checking" "XOR" "PSPACE" "LTL"`): confirm the `PSPACE`-completeness of `{F,X}, {G,X}, {F,G,X}` over `\cL` and the general `PSPACE` upper bound of `0805.0498 L471` remain open through Nov 2026. See `notes/lit-check.md`.
