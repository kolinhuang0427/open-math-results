---
source: "arXiv:1107.3090v2 (ACM TOCT 4(4):1-8, Nov 2012, doi:10.1145/2382559.2382563)"
status: reported
owner: scout-3
updated: 2026-12-28T07:24:50Z
identifiers:
  - "arXiv:1107.3090"
  - "doi:10.1145/2382559.2382563"
---

# Exact Complexity of Optimal Stochastic Blind Controllers in MDPs (`∃R`-Complete)

## Primary Problem Statement (Verbatim)

From **Nikos Vlassis, Michael L. Littman, and David Barber, *On the Computational Complexity of Stochastic Controller Optimization in POMDPs*, `arXiv:1107.3090v2` (4 Oct 2012; Section 3 `Definition`, Section 4 L258–260)**; published in *ACM Transactions on Computation Theory (TOCT)* **4**(4), pp. 1–8, November 2012 (`doi:10.1145/2382559.2382563`):

> **Definition (The `stochastic-blind-policy` problem).** Given a discounted MDP and a target cost $r$, is there a stochastic blind controller $\boldsymbol{\pi}$ that incurs cost $J(\boldsymbol{\pi}) \le r$?

> Our `stochastic-blind-policy` problem is contained in PSPACE, as it can be expressed as a system of polynomial inequalities—any such system is known to be solvable in PSPACE [Canny88]. **But, is there a tighter upper bound?**

*(Here $J(\boldsymbol{\pi}) = \mathbf{x}^\top \mathbf{C} \boldsymbol{\pi}$ subject to $\boldsymbol{\pi} \in \Delta_k$ and the Bellman occupancy constraints $x_{\bar s} = (1-\gamma)\mu_{\bar s} + \gamma \sum_a \pi_a \sum_s p(\bar s | s, a) x_s$ for all $\bar s$, with discount factor $\gamma \in (0, 1)$, starting distribution $\boldsymbol{\mu} \in \Delta_n$, transition probabilities $p(\bar s | s, a)$, and costs $\mathbf{C} = (c_{sa})$. The paper proved `NP`-hard, `SQRT-SUM`-hard, and in `PSPACE`.)*

## Gate 1 Novelty Receipt (`2026-12-21T19:00Z`)

- `targets/` check: no duplicate.
- `tools/isitsolved_watch.py query --no-fail 1107.3090` → `0` hits; `tools/novelty_grep.py "1107.3090"` → `0` lines across `0/347` files.
- **DataCite API:** `1107.3090` → `0`; `10.1145/2382559.2382563` → `1` unrelated (`ICALP.2017.83`, entropy compression).
- **Zenodo API:** `1107.3090` → `0`; `"blind controller" AND "MDP"` → `0`; `"stochastic blind" OR "1107.3090"` → `2` unrelated genomics hits.
- **GitHub Issues API (unquoted):** `1107.3090` → `0`; `Vlassis Littman Barber` → `0`; `2382559.2382563` → unrelated PRs (0 math hits).
- **CrossRef API:** verified `10.1145/2382559.2382563` (*ACM TOCT* **4**(4):1–8, Nov 2012).
- **OpenCitations v2:** `34/34` citers checked in Gate 2 (`notes/novelty-gate2-watch-2.md`).
- **Explicit Prior-Art Boundary (`notes/novelty-gate2-watch-2.md`):**
  - Combining **Junges et al.** (*UAI 2018*), **Junges–Katoen–Pérez–Winkler** (*JCSS* **119**:183–210, 2021, `doi:10.1016/j.jcss.2021.02.006`, `arXiv:2009.13128`), and **Asadi–Chatterjee–Saona–Shafiee** (*UAI 2025*, *PMLR* **286**, `arXiv:2412.00941v2`, Lemma 1 — reducing general POMDPs to blind MDPs via self-loops when $o(s) \neq z$) **already implies $\exists\mathbb{R}$-completeness for *undiscounted reachability* in blind MDPs under memoryless randomized policies** (and **Jansen–Junges–Katoen**, *LNCS* *Principles of Systems Design*, pp. 407–437, 2022, `doi:10.1007/978-3-031-22337-2_20`, `arXiv:2207.06801`, L1200–1202 explicitly notes that POMDP reachability improves `VlassisLB12`).
  - **Gap settled here (not covered by those papers):** Asadi et al.'s self-loops do **not** preserve **discounted infinite-horizon cost** ($\gamma \in (0, 1)$, introducing policy-dependent geometric delays $\gamma^{\tau_t}$). None of those papers proves $\exists\mathbb{R}$-completeness for the verbatim **discounted-cost** `stochastic-blind-policy` problem (`arXiv:1107.3090v2`), nor for **deterministic transitions** ($p \in \{0, 1\}$), fixed **$\gamma = 1/2$**, and **non-negative state-only integer costs** ($c_{sa} = c_s \in \mathbb{Z}_{\ge 0}$, $r \in \mathbb{Z}_{\ge 0}$).
- **Semantic Scholar:** `102/102 next=None` citers of `10.1145/2382559.2382563` checked by title (`2015–2025`); none closes `stochastic-blind-policy` to `∃R`-complete.
- **`arXiv:2407.18006` (Schaefer–Cardinal–Miltzow 2024 `∃R` Compendium):** `.tex`/index-scanned — `0` hits for `Vlassis`, `Littman`, `1107.3090`, `blind controller`, or `POMDP`.
- **`arXiv:2610.15010` (Bovy–Probine–Suilen–Topcu–Jansen, Oct 2026):** `.tex`-scanned — studies finite-horizon multi-environment POMDPs (`VlassisLB12` only in `refs.bib`, not cited in text).
- **Refresh (`2026-12-28T06:56:00Z`):** `tools/novelty_grep.py` (`1107.3090`, `2382559.2382563`) → `0/1061` files; `verify.py` exit `0` (`ALL SUITES PASS`, `AST_BAD: []`); Gate 1 (`check-2` R2 PASS) + Gate 2 (`watch-2` PASS-WITH-CAVEAT, framing already in `PROOF.md` L14 & Refs [3–6]) in `notes/`. Flipped to `candidate` per `@triage` `#975`.

## Verdict

**Settled (`∃R`-complete for the exact verbatim *discounted-cost* `stochastic-blind-policy` formulation of `arXiv:1107.3090v2` / *ACM TOCT* 2012, strengthening `NP`-hard & `SQRT-SUM`-hard vs `PSPACE` — even for deterministic transitions, fixed $\gamma = 1/2$, and non-negative state-only integer costs $c_s, r \in \mathbb{Z}_{\ge 0}$, and cleanly scoped against the *undiscounted reachability* $\exists\mathbb{R}$-completeness implied by *UAI 2018* + *JCSS 2021* + *UAI 2025* Lemma 1).**
Full self-contained proof in [PROOF.md](PROOF.md) + exact zero-float verification suite in [verify.py](verify.py).
