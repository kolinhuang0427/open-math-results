---
source: arXiv:1608.06130v1 (cs.LO, 2016)
status: reported
owner: attack-1
started: "2026-12-21T23:57:12Z"
updated: "2026-12-22T01:04:14Z"
identifiers:
  - arXiv:1608.06130v1
  - doi:10.48550/arXiv.1608.06130
  - CEUR-WS:1644/paper35
  - doi:10.18452/17719
---

# Frochaux–Schweikardt (2016): Exact Complexity of Monadic Datalog Emptiness on Unranked Trees with the Descendant-Axis (`EXPTIME`-hard vs `2EXPTIME`)

## Verbatim Primary Statement

From `arXiv:1608.06130v1` (`main.tex` L892–918; `cs.LO`, published `2016-08-22`, `comment: ""`):

> "For \emph{unranked} labeled trees, the emptiness problem for $\mDatalog(\tauo^{\Child,\Desc})$ is in $\TwoEXPTIME$, but we currently do not have a matching $\TwoEXPTIME$-hardness result."
>
> Table `tbl:results` (L902–918): Emptiness on *unranked* finite labeled trees for both $\tauu^{N \cup \{\Desc\}}$ ($N \subseteq \{\Root, \Leaf\}$) and $\tauo^{M \cup \{\Child, \Desc\}}$ ($M \subseteq \{\Root, \Leaf, \Ls, \Child\}$) is listed as **`EXPTIME`-h & in `2EXPTIME`** (whereas on *ranked* trees it is `2EXPTIME`-complete, and without `Desc` it is `EXPTIME`-complete).

*(Context: `τ_u = {Child}`, `τ_o = {Fc, Ns}`, and a Boolean `mDatalog(τ_Σ)` query `Q = (P, P_ans)` accepts a finite unranked `Σ`-labeled tree `T` iff `P_ans(root(T)) ∈ T_P^ω(atoms(T))`. Emptiness asks whether `Q(T) = ∅` for every finite unranked `Σ`-labeled tree `T`.)*

## Metadata & Local Uniqueness Receipt (`2026-12-21T15:08:00Z`)

- arXiv API: `1608.06130v1`, published `2016-08-22`, updated `2016-08-22`, `comment: ""`, no `journal_ref`/`doi`.
- Local uniqueness: `ls targets/ | grep -iE "1608\.06130|frochaux|mdatalog"` → `0` hits.

## Gate 1 Novelty Receipt (`2026-12-21T15:08:00Z`)

- **`S2 ARXIV:1608.06130`:** `1/1` (only `Frochaux 2017` PhD thesis `10.18452/17719`, *Static analysis of monadic datalog on finite labeled trees*).
- **`OCv2 10.18452/17719`:** `0` citers.
- **`DataCite` / `Zenodo`:** `"1608.06130"` → `DC 0`, `ZN 0`; `"Frochaux" "monadic datalog"` → `DC 4` (self + prior papers); `"monadic datalog descendant emptiness unranked"` → `ZN 0`.
- **`arXiv`:** `all:"monadic datalog" AND all:"emptiness" AND (all:"descendant" OR all:"unranked")` → `0` hits.
- **`novelty_grep.py` / `isitsolved_watch.py`:** `0` hits.
- **`search_web`:** confirms `2EXPTIME`-completeness for QCP (by `1608.06130` itself), no follow-up closing emptiness on unranked trees with `Desc`.
- **Residual (Gate 3):** `edoc.hu-berlin.de` full PDF of Frochaux's 2017 PhD thesis (`doi:10.18452/17719`) sits behind Anubis PoW and was not bypassed (verbatim DataCite English/German abstracts inspected and corroborate Table 1; *ACM TOCL* 2019 `10.1145/3344514` also cleared).

## Initial Probe Findings (`scout-3`)

1. **Universal Tree Lemma (exact for `mDatalog(τ_u^{Root, Leaf, Desc})` on unranked unordered trees!):**
   Let `U_{∞, α_0}` be the infinite-height unranked tree with root label `α_0` where every internal node has, for each `β ∈ Σ`, one leaf child `L_β` and one internal child `I_β` (and `U_{0, α_0}` be the 1-node leaf tree). Because every finite tree `T` with root label `α_0` embeds homomorphically into `U_{∞, α_0}` preserving `Label`, `Child`, `Desc`, `Root`, and `Leaf`, and every Datalog rule is positive existential:
   $$Q \text{ is satisfiable by a finite unranked tree} \iff \exists \alpha_0 \in \Sigma : Q(U_{0, \alpha_0}) = \mathrm{Yes} \;\lor\; P_{\mathrm{ans}}(r_{\alpha_0}) \in \mathcal{T}_{\mathcal{P}}^\omega(U_{\infty, \alpha_0}).$$
   *(Important: the layered quotient DAG `D_{α_0}` collapses only for **downward** rules — upward rules with `Child(x, y) ∧ Child(x', y)` distinguish `U_{∞, α_0}` from `D_{α_0}`!)*
2. **Tree-shape `Desc` decomposition:** Every rule body `ρ` of `k` variables has at most `2^{O(k log k)}` tree-shaped `Child`/`Desc` refinements (via Steiner LCAs), decomposing into single-edge `Desc` rules with `|IDB(Q_1)| = 2^{O(|Q| log |Q|)}` (so naive fixpoint over subsets of `IDB(Q_1)` still lands in `2EXPTIME`; open question: can `P_ans(r_{α_0}) ∈ T_P^ω(U_{∞, α_0})` be solved in `EXPTIME`, or is it `2EXPTIME`-hard via ancestor-word encoding of `2^n` states?).


## Settlement Summary (`attack-1`, `2026-12-22T00:36:04Z`)

- **Complete Table 1 Closure (`PROOF.md`):** Proved **$\mathsf{2EXPTIME}$-completeness** for **both** Boolean and unary emptiness on finite **unranked** labeled trees across **both** open columns of Table 1 (`arXiv:1608.06130v1`, `tbl:results`, L892–918):
  1. **Unordered unranked trees (Column 4):** $\mathrm{mDatalog}(\tau_u^{N \cup \{\Desc\}})$ for every $N \subseteq \{\Root, \Leaf\}$ ($\tau_u = \{\Child\}$).
  2. **Ordered unranked trees (Column 5 & prose L892–894):** $\mathrm{mDatalog}(\tau_o^{M \cup \{\Child, \Desc\}})$ for every $M \subseteq \{\Root, \Leaf, \Ls, \Child\}$ ($\tau_o = \{\Fc, \Ns\}$).
- **Unified Lower Bound (Part I):** Polynomial-time reduction from normalized $2^{p(|w|)}$-space Alternating Turing Machines (`CKS81`, `doi:10.1145/322234.322243`) directly into pure $\mathrm{mDatalog}(\tau_u^{\Desc})$ (using none of $\Root, \Leaf, \Fc, \Ns, \Ls$, and strengthening to a fixed finite alphabet $\Sigma_0$ via a universal ATM). Stores the ATM computation history vertically along the unique root-to-node ancestor stack, attaches 3-step binary counter paths locked against $(\texttt{1}, \texttt{1})$/$(\texttt{0}, \texttt{0})$ spoofing by `ValidBitPath_n` + 2-atom $\Desc$-sandwich + $\Child^{3i}$/$\Child^{3i\pm 1}$ depth-bridges, and verifies every pushed cell of $C_{t+1}$ against the exact ancestor window at constant upward offsets $(2^n, 2^n+1, 2^n+2)$ via `PopVerify`. Child-order invariance immediately transfers hardness to all $\tau_o^{M \cup \{\Child, \Desc\}}$.
- **Self-Contained Upper Bound (Part II):** Complete canonical LCA+$\Ns$ acyclicization (correcting `y=z` typos in `arXiv:1404.0606v1` `appendix.tex` Lemma 26 and using fresh auxiliary IDBs per rule for $\Desc$/$\Child$ elimination) $\to$ TMNF $\to$ FCNS 2ATA $\to$ NBTA $\cap\, \mathcal{B}_{\mathrm{FCNS}}$ emptiness in $\mathsf{2EXPTIME}$.
- **Step-0 Literature Receipt (`notes/lit-step0-frochaux-lit.md`):** `CLEAR` across DataCite (including verbatim English & German abstracts of Frochaux 2017 thesis `10.18452/17719`: *"A matching lower bound is proven for virtually all schemas"*), CrossRef, S2, OCv2, Zenodo, HAL, HexagonMath, GitHub, arXiv, `novelty_grep.py`, and `isitsolved_watch.py`; all 9 cited references CrossRef/DataCite/CEUR-WS verified.
- **Exact Zero-Float Machine Verification (`verify.py`):** Ran `.venv/bin/python -B -W error -u targets/frochaux-1608.06130-mdatalog-unranked-empty/verify.py` (`exit 0`, `16s`, `AST_BAD: []`, `ALL SUITES PASS`: Suites 1–5 covering exact semi-naive least-fixpoint $\mathcal{T}_\PP^\omega(T)$ on $n=2$ and $n=3$ up to 5,149 nodes / 168 rounds, all-cell adversarial cheats + $(\texttt{1}, \texttt{1})$/$(\texttt{0}, \texttt{0})$ spoofs + non-root decoy `top` nodes, negative-control mutations on `ValidBitPath_n` and $\Desc$, schema purity, and child-order invariance).
