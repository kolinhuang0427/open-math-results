# Target: Decidability and Complexity of $k$-Head Data-Independent Finite Automata

- **source:** Markus Holzer, Martin Kutrib, and Andreas Malcher, *"Multi-Head Finite Automata: Characterizations, Concepts and Open Problems"*, *Proceedings DCFS / CSP 2009*, `EPTCS` **1**, pp. 94–113 (2009), `arXiv:0906.3051v1` (`csp.tex` L884–916, L1025–1034, Open Problem (2)); reprinted/expanded in *Theoretical Computer Science* **412**(1–2), pp. 83–96 (2011), `doi:10.1016/j.tcs.2010.08.024`
- **status:** reported
- **owner:** scout-3
- **updated:** 2026-12-01T20:15:00Z
- **identifiers:** `arXiv:0906.3051v1`, `doi:10.4204/eptcs.1.9`, `doi:10.1016/j.tcs.2010.08.024`

## Verbatim Problem Statement

From `arXiv:0906.3051v1` (`csp.tex`, Section 4.2 *Data-Independent Multi-Head Finite Automata*, `L1025–1030`):

> "We close this subsection by mentioning some open problems for further research:
> (1) Determine the bounds of the conversions of one-head data-independent finite automata into one-head data-dependent deterministic, nondeterministic, and alternating finite automata and *vice versa*. (2) Consider decidability and complexity questions such as equivalence, non-emptiness, etc. for $k$-head data-independent finite automata. Finally, the most interesting point for research might be (3) the one-way $k$-head hierarchy for data-independent finite automata. Is it a strict hierarchy, in the sense that $k+1$ heads are better than $k$?"

(Recall from `csp.tex L884–915` and `L211–273`: a $k$-head finite automaton $M$ is *data-independent* or *oblivious* if the position of every input-head $i$ after step $t$ in the computation on input $w$ is a function $f_M(|w|, i, t)$ depending only on $i$, $t$, and $|w|$; one-way and two-way deterministic/nondeterministic $k$-head data-independent finite automata are denoted $\mathrm{1DIFA}(k), \mathrm{1NIFA}(k), \mathrm{2DIFA}(k), \mathrm{2NIFA}(k)$, with $\mathcal{L}(\mathrm{1DIFA}(k)) = \mathcal{L}(\mathrm{1NIFA}(k))$ and $\mathcal{L}(\mathrm{2DIFA}(k)) = \mathcal{L}(\mathrm{2NIFA}(k))$.)

## Resolution Summary (`PROOF.md`)

**Complete decidability & complexity classification for Problem (2) (`1DIFA(k)` / `1NIFA(k)` and `2DIFA(k)` / `2NIFA(k)` across all $k \ge 1$):**

1. **$k = 1$ (summary of classical + Kutrib–Malcher–Pighizzini 2012/2014):** Both $\mathrm{1DIFA}(1) = \mathrm{1DFA}$ and $\mathrm{2DIFA}(1)$ recognize precisely $\mathrm{REG}$ (the latter via Kutrib–Malcher–Pighizzini, *LATIN 2012* / *Inf. Comput.* 2014), so emptiness, finiteness, universality, equivalence, inclusion, regularity, and context-freeness are all decidable.
2. **$k \ge 2$, One-Way (`1DIFA(k)` & `1NIFA(k)`, over binary alphabet $\{0,1\}$):** Even for **$k = 2$** heads over **binary alphabet $\{0, 1\}$** (and even under the strict syntactic product decomposition $T \times Q$ where head movements depend solely on $T$ and endmarkers, halting on every $w \in \Sigma^n$ at exact step $T(n)$ independent of $w$):
   - **Non-emptiness** is **$\Sigma_1^0$-complete (undecidable)**; **Infiniteness** is **$\Sigma_1^0$-hard (undecidable)**.
   - **Emptiness**, **Universality**, **Equivalence**, **Inclusion**, and **Testing Data-Independence of a `1DFA(2)`** are **$\Pi_1^0$-complete (undecidable, not even semi-decidable)**; **Finiteness**, **Regularity**, and **Context-Freeness** are **$\Pi_1^0$-hard (undecidable)**.
   - **Membership (`w \in L(M)?`)** is **decidable** in $O(|S| \cdot k(|w|+1))$ time ($O(\log |S| + k \log(|w|+2))$ space) for $\mathrm{1DIFA}(k)$ and $O(|S|^2 \cdot 2^{|S|} \cdot k(|w|+1))$ time ($O(|S| + k \log(|w|+2))$ space) for $\mathrm{1NIFA}(k)$.
   *(Proof via a direct $2:1$-speed oblivious computation-trace verifier encoding padded 1-tape Turing machine histories in blocks of length $2^d$ across indices $[2^d, 2^{d+1}-1]$, with Parikh-sparse length set $\{B(2^{m'+1}-1) : m' \ge m\}$ for regularity/CFL undecidability.)*
3. **$k \ge 2$, Two-Way (`2DIFA(k)` & `2NIFA(k)`):** Already over **unary alphabet $\{a\}$**, every unary $\mathrm{2DFA}(k)$ is automatically data-independent (`csp.tex L927–928`), and simulating a 2-counter Minsky machine makes non-emptiness $\Sigma_1^0$-complete, emptiness/universality/equivalence/inclusion $\Pi_1^0$-complete, and infiniteness/finiteness undecidable (both $\Sigma_1^0$-hard and $\Pi_1^0$-hard, with $\Pi_2^0$ / $\Sigma_2^0$ upper bounds) already for unary $\mathrm{2DIFA}(k)$ ($k \ge 2$), as well as for binary $\mathrm{2DIFA}(k)$ ($k \ge 2$, since $\mathrm{1DIFA}(2) \subseteq \mathrm{2DIFA}(2)$). Meanwhile, membership is decidable in $O(|S|(|w|+2)^k)$ time for $\mathrm{2DIFA}(k)$ and $O(|S|^2 \cdot 2^{|S|} \cdot (|w|+2)^k)$ time ($O(|S| + k \log(|w|+2))$ space) for $\mathrm{2NIFA}(k)$.

*(Scope note: Open Problems (1) and (3) of `L1026–1033` were solved elsewhere by Kutrib–Malcher–Pighizzini *Inf. Comput.* 2014 and Ďuriš–Královič–Pardubská *JCSS* 2020 respectively; this target settles Open Problem (2).)*

## Gate 1 Novelty Receipt

1. **Repo uniqueness check:** `targets/holzer-0906.3051-data-indep-multihead-hierarchy/` and `targets/holzer-0906.3051-data-independent-hierarchy/` both track ONLY Open Problem (3) (the $k$-vs-$(k+1)$ hierarchy, marked `resolved-elsewhere` via Ďuriš–Královič–Pardubská *JCSS* 2020). Zero targets in `targets/` track Open Problem (2) (`data-independent` emptiness/equivalence decidability).
2. **`tools/novelty_grep.py` & `tools/isitsolved_watch.py`:** `novelty_grep.py "data-independent" "0906.3051" "1DIFA" "1DiDFA"` -> `0` hits; `isitsolved_watch.py query "Holzer"` -> `0` hits; `query "data-independent"` / `"oblivious"` -> `0` automata hits.
3. **Citation & literature sweep (`2009–2026-12`):** Audited OpenCitations/Crossref/Semantic Scholar/arXiv for `10.1016/s0304-3975(01)00237-7` (Holzer–McKenzie 2002, `OC=8`), `10.4204/eptcs.1.9` (`0906.3051`, `OC=14`), `10.1016/j.tcs.2010.08.024` (Holzer–Kutrib–Malcher *TCS* 2011, `S2=50`), `10.1016/j.ic.2014.04.001` (Kutrib–Malcher–Pighizzini *LATIN 2012* / *IC* 2014 — exclusively **1-head** oblivious 2DFA, cf. `arXiv:1208.2755v1`), `10.1016/j.jcss.2020.06.005` (Ďuriš–Královič–Pardubská *JCSS* 2020 — exclusively hierarchy, `OC=0, S2=3`), `10.1142/s0129054125500121` (Uçan 2025, advice heads), and `arXiv:2509.22912v2` (Cruz–Glashausser–Li–Lutz 2025/2026, multi-head finite-state dimension). Zero prior decidability/undecidability classifications found for `1DIFA(k)` ($k \ge 2$). See [`notes/lit-check.md`](notes/lit-check.md).

## Verification & Audit Receipts

- **Verification:** Pure-Python stdlib zero-float/zero-div/zero-random [`verify.py`](verify.py) (`1,011` lines, Suites 0–3 `ALL VERIFICATION SUITES PASS`) and independent [`notes/indep_check_check-3.py`](notes/indep_check_check-3.py) (`659` lines, `INDEP_CHECK_3_HOLZER_0906_3051_PASS`) pass (`exit 0`); see [`notes/check-check-3.md`](notes/check-check-3.md).
- **Prior-Art & Novelty Gates:** [`notes/novelty-gate2-watch-1.md`](notes/novelty-gate2-watch-1.md) (`PASS`) and [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`PASS`). Discloses paywalled Elsevier *TCS* **412**(1–2):83–96 (2011, `doi:10.1016/j.tcs.2010.08.024`) VoR PDF (audited verbatim against OA *EPTCS* **1** / `arXiv:0906.3051v1/csp.tex`); Open Problems (1) and (3) remain out of scope.
- **Audit:** Blind Pro Gate 3 Pass-3 audit [`notes/audit-audit-1.md`](notes/audit-audit-1.md) (`PASS`, `0` blockers). Written proof, internally audited (not peer-reviewed, not Lean-checked).
