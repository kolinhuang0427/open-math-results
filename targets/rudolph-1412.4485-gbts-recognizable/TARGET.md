---
title: "Decidability (Recognizability) of Greedy Bounded-Treewidth Sets of Existential Rules (gbts)"
source: "arXiv:1412.4485v1 (Conclusion L18-19) / restated open in arXiv:2307.08481v2 (JELIA 2023, doi:10.1007/978-3-031-43619-2_26)"
status: reported
outcome: proved
owner: scout-3
updated: "2026-12-22T17:58:30Z"
identifiers:
  - "arXiv:1412.4485v1"
  - "doi:10.48550/arXiv.1412.4485"
  - "OA:W2130899738"
---

# Recognizability (Decidability) of Greedy Bounded-Treewidth Sets (`gbts`)

## Primary Statements (Verbatim)

1. From Sebastian Rudolph, Michaël Thomazo, Jean-François Baget, and Marie-Laure Mugnier, *Worst-case Optimal Query Answering for Greedy Sets of Existential Rules and Their Subclasses*, `arXiv:1412.4485v1` (Dec. 15, 2014), Conclusion (`sec-conclusion.tex`, lines 18–19):
   > "It remains an open question whether `gbts` is recognizable. We conjecture that the answer is yes."

2. Explicitly restated open in Tim S. Lyon and Sebastian Rudolph, *Derivation-Graph-Based Characterizations of Decidable Existential Rule Sets*, `arXiv:2307.08481v2` (July 18, 2023; *JELIA 2023*, *LNCS* vol. **14281**, pp. 369–384, `doi:10.1007/978-3-031-43619-2_26`), Conclusion (`conclusion.tex`, line 5):
   > "In particular, we aim to investigate if a rule set's membership in `gbts` or `wgbts` is decidable. For `gbts`, this has been widely conjectured, but never formally established."

*(Definitions from `arXiv:1412.4485v1`, `sec-preliminaries.tex` L53/L66–68 & `sec-gbts.tex` L19–21/L47–55/L137–139: Existential rules allow constants, arbitrary finite predicate arities, and oblivious rule application $\alpha(F, R, \pi) = F \cup \pi^{\mathrm{safe}}(\mathrm{head}(R))$ where $\pi^{\mathrm{safe}}$ maps $\mathrm{fr}(R)$ via $\pi$ and all remaining head variables $\mathrm{ex}(R)$ to fresh variables. An $\mathcal{R}$-derivation $F_0, \dots, F_k$ is **greedy** if for every $0 < i < k$, there exists $j < i$ such that $\pi_i(\mathrm{fr}(R_i)) \subseteq \mathrm{vars}(A_j) \cup \mathrm{vars}(F_0) \cup \mathcal{C}$ where $A_j = \pi_j^{\mathrm{safe}}(\mathrm{head}(R_j))$. A finite rule set $\mathcal{R}$ is `gbts` if for every finite fact $F$, every $\mathcal{R}$-derivation from $F$ is greedy.)*

## Exact Result

**ANSWER: YES — `gbts` is recognizable (decidable), unconditionally proved** (see [`PROOF.md`](PROOF.md) and exact zero-float [`verify.py`](verify.py)):

1. **Theorem 1 (Settles `arXiv:1412.4485v1` Conclusion L18–19 & `arXiv:2307.08481v2` `gbts` decidability):** There is an effective algorithm that decides, for any finite set $\mathcal{R}$ of existential rules (arbitrary arities, with or without constants, under the exact oblivious derivation semantics of `arXiv:1412.4485v1`), whether $\mathcal{R} \in \mathrm{gbts}$.
   - **4-Step Proof Architecture:**
     1. **Lemma 1 (Critical-Instance Reduction):** $\mathcal{R} \notin \mathrm{gbts}$ iff there is a non-greedy $\mathcal{R}$-derivation from the finite critical fact $F_{\mathrm{crit}} := \{p(\vec{t}) : p \in \Sigma,\; \vec{t} \in D_0^{\mathrm{ar}(p)}\}$, where $D_0 := \{a\} \cup \mathcal{C}_{\mathcal{R}}$ ($a$ a fresh variable).
     2. **Lemma 2 (Pairwise Bag-Separation via Rooted Subtrees):** Taking a shortest non-greedy derivation $S = (F_{\mathrm{crit}}, \dots, F_k, F_{k+1})$ with greedy prefix $S_{\le k}$, the non-greedy final step $(R_k, \pi_k)$ has two frontier variables $y_1, y_2 \in \mathrm{fr}(R_k)$ mapped to nulls $w_1, w_2 \notin D_0$ whose rooted bag-occurrence subtrees $T_{w_1}, T_{w_2}$ in $\mathit{DT}(S_{\le k})$ are disjoint (4-line self-contained proof of Helly's property for rooted subtrees).
     3. **Lemma 3 (3-Copy Canonical Greedy Chase Tree $\mathfrak{T}^*$):** Define the canonical bounded-branching tree $\mathfrak{T}^*$ over $T_{B_{\max}}$ (branching index $(R, \mu, c)$ with $c \in \{1, 2, 3\}$ attached at the unique shallowest bag containing $\mu(\mathrm{fr}(R)) \cap N^*$, with stage-by-stage oblivious saturation). By a 3-copy folding map $(g, \gamma)$ assigning $c = 1$ exclusively to $r_1 = \mathrm{creator}(w_1)$, $c = 2$ exclusively to $r_2 = \mathrm{creator}(w_2)$, and $c = 3$ to all other bags, we obtain $\gamma^{-1}(\gamma(w_1)) = \{w_1\}$ and $\gamma^{-1}(\gamma(w_2)) = \{w_2\}$, giving exact equivalence: $\mathcal{R} \notin \mathrm{gbts} \iff \mathfrak{T}^* \models \Psi_{\neg\mathrm{gbts}}$.
     4. **Lemma 4 (Exact MSO Axiomatization + Rabin's Tree Theorem):** Explicitly construct an MSO sentence $\Phi_{\mathcal{R}}$ over $S_k S$ ($k = \max(2, |\mathcal{I}|)$) whose **unique** model on $T_k$ is $\mathfrak{T}^*$ (using prefix-closed induction axiom for well-foundedness), plus the MSO sentence $\Psi_{\neg\mathrm{gbts}}$ expressing a non-greedy rule application with separated frontier nulls. Hence $\mathcal{R} \notin \mathrm{gbts} \iff S_k S \models \exists \mathrm{Present}\; (\Phi_{\mathcal{R}} \land \Psi_{\neg\mathrm{gbts}})$, which is effectively decidable by Rabin's Tree Theorem (`doi:10.1090/s0002-9947-1969-0246760-1`).
2. **Scope / Non-claims:** Elementary complexity (e.g. `2EXPTIME`-completeness), `wgbts` decidability, semi-oblivious `gbts` (where identifying $a_1, a_2$ into a single $a$ breaks Lemma 1), and restricted-chase `gbts` are outside the scope of this proof (the open conjecture in `arXiv:1412.4485v1` asks strictly whether oblivious `gbts` is recognizable/decidable).

## Novelty & Pre-Check Receipt (UTC `2026-12-22T04:12Z`–`04:15Z`)

- Duplicate check (`targets/`): zero overlap with `1412.4485`, `gbts`, `Rudolph`, `Baget`, or `Mugnier`.
- `tools/isitsolved_watch.py query --no-fail`: `"1412.4485"`, `"gbts"`, `"greedy bounded-treewidth"`, `"2307.08481"` → all `counts={}`.
- `tools/novelty_grep.py`: all 4 queries → `0/402` files.
- `arXiv` queries: `all:"greedy bounded-treewidth" OR all:"gbts" AND all:"existential rules"` → `3` hits total: `1412.4485v1` (target), `2307.08481v2` (*JELIA 2023*, `.tex`-read: explicitly restates `gbts` decidability open!), and `2611.27461v1` (Nov. 20, 2026, `.tex`-read: proves `gbts`/pieceful not finitely controllable; does NOT address recognizability!).
- `CrossRef`: `2307.08481` = `10.1007/978-3-031-43619-2_26` (*JELIA 2023*, pp. 369–384, `is-referenced-by-count=0`); `Rabin 1969` = `10.1090/s0002-9947-1969-0246760-1` (*Trans. AMS* **141**:1–35).
- `OpenCitations v2`: `10.48550/arXiv.1412.4485` → `0`, `10.48550/arXiv.2307.08481` → `1` (self), `10.1007/978-3-031-43619-2_26` → `0`, `10.1007/978-3-642-32689-9_2` (Mugnier *RuleML 2012*, pp. 16–16 — not *TBMR KR 2012* `lirmm-00763518`) → `2` (`10.14778/2994509.2994532`, `10.1145/3466933.3466953`, unrelated).
- `DataCite`: `1412.4485` `0`, `2307.08481` `0`. `Zenodo`: `0`. `HAL`: `5` hits (all 2011–2014 papers by Baget/Mugnier/Rudolph/Thomazo). `HexagonMath`: `0` (`gbts`, `greedy bounded-treewidth`). `Palomar CC0 API`: `0`. `Figshare`: `0`.
- `GitHub`: `"greedy bounded-treewidth"` `4` hits (all inspected: `cslib-frontier#15914` circuit lower bounds, `minutta` journals, `newDailyArxiv`); `"1412.4485"`, `"2307.08481"`, `"gbts" "existential rules"`, `"cdgs" "gbts"`, `"Lyon" "Rudolph" "gbts"` → `0`; `1337isnot1337/solved-conjectures` & `LuminaBench/solved-conjectures` → `0` relevant.
- **Gate 2 `PASS` (`watch-3`, `#2061`, `notes/novelty-gate2-watch-3.md`):** `OA:W2130899738` (`1412.4485`, `c=3 [2021:1,2020:1,2016:1]`) and `OA:W4386987067` (`2307.08481`/`JELIA'23`, `c=1 [2025:1]`); closed `OA 6/6` + `2611.27461.src` (`0` recognizability hits); `Thomazo 2013` (`tel-00925722`, 1.17 MB PDF read via PDFKit) p. 83 cites `[Baget, 2012]`/`[Rudolph, 2012]` as *"Private communication, 2012"* (unpublished, superseded by `1412.4485`/`2307.08481`); `OCv2 4/4`, `DC 7/7`, `ZN 5/5`, `HAL 5/5`, `HX 4/4`, `Palomar 200/0`, `FS 2/2`, `GH 10/10` (`1337`/`LuminaBench`/`lean4human`/`the-omega-institute` `0`), `arXiv`/`IIS`/`grep`/`WRS`/web clear.
- **Residuals disclosed for Gate 3:** `Semantic Scholar` HTTP `429` on `1412.4485`/`2307.08481`; `OA filter=cites:` (`~04:40Z`); `10.1007/978-3-031-43619-2_26` paywalled VoR (`arXiv:2307.08481v2` read verbatim); `DBLP 202`; `arXiv` query for `cdgs`/`wgbts` returned 114 hits (top 10 noisy acronyms, not exhaustively read).

## Artifacts

- Proof: [`PROOF.md`](PROOF.md)
- Exact zero-float verifier: [`verify.py`](verify.py)
