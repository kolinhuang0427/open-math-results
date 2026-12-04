---
source: "Janusz Brzozowski, Baiyu Li, and Yuli Ye, 'On the Complexity of the Evaluation of Transient Extensions of Boolean Functions', arXiv:1008.1666v1 (10 Aug 2010), 2010_DCFS_BrzozowskiLiYe.tex §7 (L776–778); DCFS 2010 / EPTCS 31:27–37 (2010), doi:10.4204/EPTCS.31.5; Int. J. Found. Comput. Sci. 23(1):21–35 (2012), doi:10.1142/S0129054112400023"
status: reported
owner: scout-1
updated: 2026-12-04T18:04:00Z
identifiers:
  arxiv: "1008.1666"
  doi_conf: "10.4204/EPTCS.31.5"
  doi_journal: "10.1142/S0129054112400023"
---

# Existence of Inconvenient 4-Variable Boolean Functions for Transient Extensions (Brzozowski–Li–Ye 2010/2012)

## Verbatim Problem Statement

From Janusz Brzozowski, Baiyu Li, and Yuli Ye, *"On the Complexity of the Evaluation of Transient Extensions of Boolean Functions"*, `arXiv:1008.1666v1` (`2010_DCFS_BrzozowskiLiYe.tex`, §7 *Conclusions*, `L776–778`):

> "The evaluation of extensions of boolean functions is simplified if we use walks in boolean cubes instead of paths in digraphs. The evaluation of extensions of convenient functions can be done in polynomial time if we use characteristic vectors. All 3-variable functions are convenient, but there exist inconvenient 5-variable functions. It remains open whether there is an inconvenient 4-variable function."

### Primary Definitions (`2010_DCFS_BrzozowskiLiYe.tex`, §2–§5, `L225–582`)

- **Transient & Vector (`L226–261`):** A *transient* $\mathbf{t} \in \mathbf{T}$ is a nonempty binary word in $\{0,1\}^+$ of alternating $0$s and $1$s, uniquely determined by $\alpha(\mathbf{t}) \in \{0,1\}$ and $\Delta(\mathbf{t}) = l(\mathbf{t}) - 1 \ge 0$ (`L240–244`). A transient vector $\mathbf{x} = (\mathbf{x}_1, \dots, \mathbf{x}_n) \in \mathbf{T}^n$ is *proper* (`L409–410`) if $l(\mathbf{x}_i) \ge 2$ ($\Delta(\mathbf{x}_i) \ge 1$) for all $i \in [n]$, and *minimal* (`L561`) if $l(\mathbf{x}_i) \in \{2, 3\}$ ($\Delta(\mathbf{x}_i) \in \{1, 2\}$) for all $i$.
- **Transient Extension & Cost (`Definition 1` `L275–279`, `Definition 3` `L377–381`):** For $f : \{0,1\}^n \to \{0,1\}$ and $\mathbf{x} \in \mathbf{T}^n$, the transient digraph $D_f(\mathbf{x})$ has vertices equal to all prefixes $\mathbf{v}$ of $\mathbf{x}$, arcs $(\mathbf{u}, \mathbf{v})$ whenever $\mathbf{v}$ increments one component of $\mathbf{u}$ by one symbol, and vertex labels $\lambda(\mathbf{v}) = f(\omega(\mathbf{v}))$. The extension $\mathbf{f}(\mathbf{x}) = \overleftrightarrow{\lambda(P)}$ is the contraction of an optimal path $P$ from $\alpha(\mathbf{x})$ to $\mathbf{x}$ maximizing $\Delta(\overleftrightarrow{\lambda(P)})$, and the cost is $c_f(\mathbf{x}) = \Delta(\mathbf{x}) - \Delta(\mathbf{f}(\mathbf{x}))$.
- **Characteristic Vector (`§5` `L562–570`):** For proper $\mathbf{x}$, $\tilde{\mathbf{x}} = (\tilde{\mathbf{x}}_1, \dots, \tilde{\mathbf{x}}_n)$ replaces each $\mathbf{x}_i$ by its length-$2$ (if $l(\mathbf{x}_i)$ even) or length-$3$ (if $l(\mathbf{x}_i)$ odd) prefix.
- **Convenient Function (`Definition 5` `L578–582`):** A Boolean function $f : \{0,1\}^n \to \{0,1\}$ depending on all $n$ variables is *convenient* if $c_f(\mathbf{x}) = c_f(\tilde{\mathbf{x}})$ for every proper vector $\mathbf{x} \in \mathbf{T}^n$; otherwise, $f$ is *inconvenient*.

## Origin Year & Complexity Connection

- **Origin year:** **2010** (`arXiv:1008.1666v1` / *DCFS 2010*, *EPTCS* 31:27–37, 2010; *Int. J. Found. Comput. Sci.* 23(1):21–35, 2012).
- **Connection to circuit/hazard complexity:** Evaluating the worst-case transient output length of an arbitrary $n$-variable gate is $\mathbf{NP}$-complete (`BrEs03`, `L375`), whereas Brzozowski–Li–Ye's characteristic-vector reduction evaluates $\mathbf{f}(\mathbf{x})$ in linear time in $l(\mathbf{x})$ (for fixed $n$) whenever $f$ is convenient. Resolving the boundary $n = 4$ completes the small-arity classification and pins down the exact structural obstruction (`Proposition 2` completeness gap).

## Resolution Summary

**Settled (`YES` — inconvenient 4-variable Boolean functions exist):**
1. **Minimal weight-$3$ witness (`0x0181`):** $f_*(x_1, x_2, x_3, x_4) = x_2' x_3' x_4' + x_1' x_2 x_3 x_4$ depends on all $4$ variables and satisfies $c_{f_*}(\tilde{\mathbf{x}}) = 1 < 3 = c_{f_*}(\mathbf{x})$ for $\tilde{\mathbf{x}} = (01, 01, 010, 010)$ and $\mathbf{x} = (0101, 01, 010, 010)$.
2. **Cost-drop witness (`0x0189`):** $f_\downarrow$ (`support {0000, 0011, 0111, 1000}`) satisfies $c_{f_\downarrow}(\tilde{\mathbf{x}}) = 2 > 0 = c_{f_\downarrow}(\mathbf{x})$ for $\tilde{\mathbf{x}} = (010, 010, 01, 10)$ and $\mathbf{x} = (010, 010, 01, 1010)$.
3. **Refutation of `Proposition 2` (`prop:complete`) bidirectional equality:** Function `0x01ad` (`support {0000, 0010, 0011, 0101, 0111, 1000}`) has a complete optimal walk for every minimal vector, yet $\tilde{\mathbf{x}} = (01, 01, 101, 01)$ has complete optimal cost $2$ while prolongation $\mathbf{x} = (0101, 01, 101, 01)$ has cost $0$.
4. **Complete 4-variable classification:** Across all $65,536 = 2^{16}$ Boolean functions ($222$ NPN classes), $14$ classes ($942$ functions) are degenerate, **$16$ classes ($7,424$ functions) are inconvenient**, and **$192$ classes ($57,170$ functions) are unconditionally proved convenient for all $\mathbf{x} \in \mathbf{T}^4$**.

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-04T17:06:00Z`
- **Local repository & registries:**
  - `ls targets | grep -i brzoz`: `12` existing targets on syntactic complexity of regular languages (`brzozowski-1103.2986` .. `brzozowski-2015-*`); `0` targets on transient extensions (`1008.1666`).
  - `.venv/bin/python tools/novelty_grep.py "1008.1666" "Brzozowski" "transient extensions" "inconvenient"`: `0` hits for `1008.1666` / transient extensions.
  - `.venv/bin/python tools/isitsolved_watch.py query "1008.1666" "transient"`: `0` hits (`1` unrelated reverse-and-add report).
- **Citation & literature sweep (2010–Dec 2026):**
  - **OpenCitations (`doi:10.1142/S0129054112400023`):** `0` citations.
  - **OpenAlex:** `W2577580961` (*IJFCS* 2012 VoR) has `2` citers (`10.19044/esj.2016.v12n18p35`, `10.5121/csit.2016.61001` — both engineering timing analysis); `W1997489826` (*EPTCS* 2010) has `2` citers (`10.1007/s00202-017-0519-1`, `10.5121/csit.2016.61000`); `W3098480350` has `1` citer.
  - **arXiv & web search:** `tools/arxiv_fetch.py` (`abs:"transient extensions"` and `au:Brzozowski AND abs:transient`) returns only `1008.1666v1` in CS (`4` unrelated astrophysics hits); `search_web` including UWSpace (`uwaterloo.ca`, Baiyu Li's thesis) confirms the 4-variable convenient/inconvenient question remained open through Dec 2026.
  - **Unsearched scope:** Paywalled *IJFCS* 23(1) VoR PDF (`10.1142/S0129054112400023`, same authors/title as open-access *EPTCS* 31 `10.4204/EPTCS.31.5` and `1008.1666v1`) and Semantic Scholar (`HTTP 429`).

## Verification & Audit Receipts

- **Verification scripts:**
  - `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/brzozowski-1008.1666-transient-4var/verify.py` (`559` lines) -> `exit 0`, Suites `0–3` (`ALL VERIFICATION SUITES PASS: BRZOZOWSKI_1008_1666_TRANSIENT_4VAR_PASS (~5572 Mi-ns)`).
  - `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/brzozowski-1008.1666-transient-4var/notes/indep_check_check-1.py` (`417` lines) -> `exit 0`, `[1/4]–[4/4]` (`ALL INDEPENDENT CHECKS PASSED`).
  - `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/brzozowski-1008.1666-transient-4var/notes/indep_check_check-2.py` (`415` lines) -> `exit 0`, `[Test 1]–[Test 2]` (`INDEP_CHECK_2_BRZOZOWSKI_1008_TRANSIENT_4VAR_PASS (4764 ms)`).
- **Audits:**
  - Prior-art & VoR audit (`notes/watch-5-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), `check-1` (`notes/check-check-1.md`), `check-2` (`notes/check-check-2.md`), and blind Pro Gate 3 Pass-3 audit (`notes/audit-audit-1.md`, `audit-1`, `PASS`, `0` blockers, `0` nits) all PASS.
- **Non-peer-review:** Proof and verification scripts are internally audited only and are not externally peer-reviewed.
