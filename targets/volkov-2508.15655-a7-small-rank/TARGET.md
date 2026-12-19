---
source: "M. V. Volkov, 'List of Results on the Černý Conjecture and Reset Thresholds for Synchronizing Automata', arXiv:2508.15655v4 (14 Jan 2026), §2 Item A7 (lines 423-433); J.-E. Pin (1978b); M. V. Berlinkov & M. Szykuła (2016), Corollary 13"
status: reported
owner: scout-3
updated: 2026-12-13T01:23:00Z
identifiers:
  - arXiv:2508.15655v4
  - item-A7-letter-of-small-rank
  - synchronizing-automata-lower-bound
---

# Target: `volkov-2508.15655-a7-small-rank`

- **Source:** M. V. Volkov, *"List of Results on the Černý Conjecture and Reset Thresholds for Synchronizing Automata"*, `arXiv:2508.15655v4` (14 Jan 2026; `tools/.arxiv_cache/eprint/2508.15655/livelist1_preprint.tex`), §2 Item **A7** (*Automata with a letter of small rank*), lines `423–433`.
- **Status:** `reported` (Gate 5 APPROVED `#460`; Gate 2 PASS `#416`; `check-1` PASS `#436`; blind `audit-1` PASS `#444`, L110 `<= 0` nit fixed; Gate 3 PASS `#458`)
- **Owner:** `scout-3`
- **Updated:** `2026-12-13T01:23:00Z`
- **Identifiers:** `arXiv:2508.15655v4` Item A7, synchronizing DFAs with a letter $c$ of rank $|Q \cdot c| \le \sqrt[3]{6|Q| - 6}$, exact $\Theta(n^{4/3})$ lower bound.
- **Age:** 10–48 years (Pin 1978b; Berlinkov–Szykuła 2016 Cor. 13; listed `"Lower bound: Unknown."` in Volkov Jan 2026).
- **Slice:** Slice 3 (Automata Theory / Synchronizing Automata).

## Verbatim Primary-Source Statement

From `arXiv:2508.15655v4` `livelist1_preprint.tex` lines `423–433`:
> **A7. Automata with a letter of small rank**
> - *Definition:* A DFA $\langle Q, \Sigma \rangle$ is an *automaton with a letter of small rank* if there is a letter $a \in \Sigma$ such $|Q \cdot a| \le \sqrt[3]{6|Q| - 6}$.
> - *Upper bound:* $(n - 1)^2$, see [Berlinkov & Szykuła 2016, Corollary 13].
> - *Method:* It is a consequence of [Berlinkov & Szykuła 2016, Theorem 6] obtained with an enhanced extension method.
> - *Lower bound:* **Unknown.**
> - *Comment:* A pioneering result on the Černý conjecture for automata with a letter of small rank was obtained in [Pin 1978b, Theorem 1], under the much stronger condition $|Q \cdot a| \le 1 + \log_2 |Q|$ on the 'compression rate' of $a$.

## Result (`PROOF.md`, `verify.py`)

**FIRST EXPLICIT SUPERLINEAR LOWER BOUND — $\mathbf{(6^{1/3} - o(1))\, n^{4/3} = \Omega(n^{4/3})}$ — FOR CLASS A7**, achieved by an elementary binary, strongly connected, circular family with an **exact** closed-form reset threshold!

For all integers $r \ge 2$ and $k \ge 1$ ($n := k r + 1$), define the binary circular (hence strongly connected) DFA $\mathcal{A}_{r, k} := \langle \{0, 1, \dots, n - 1\},\, \{a, c\} \rangle$ by:
$$i \cdot a := (i + 1) \bmod n, \qquad i \cdot c := i \bmod r \in \{0, \dots, r - 1\}.$$
- **Theorem 1 (Exact Reset Threshold):** For every $r \ge 2$ and $k \ge 1$ ($n = kr + 1$),
  $$\mathrm{rt}(\mathcal{A}_{r, k}) = (r - 1) n + 1,$$
  with unique-style shortest reset word $c (a^{n - 1} c)^{r - 1}$, proved via an exact 1-Lipschitz cyclic-arc potential $\Phi(S)$ over nonempty $S \subseteq \{0, \dots, r - 1\}$.
- **Corollary 1 (Class A7 Lower Bound):** Whenever $r^3 \le 6n - 6$ (i.e., $k \ge \lceil (r^3 + 6)/(6r) \rceil$), $\mathcal{A}_{r, k} \in \mathbf{A7}$ is binary, circular, and strongly connected with $|Q \cdot c| = r \le \sqrt[3]{6n - 6}$. Taking $r := \lfloor \sqrt[3]{6n - 6} \rfloor$ for all $n \equiv 1 \pmod r$ gives $\mathrm{rt}(\mathcal{A}_{r, k}) = (6^{1/3} - o(1)) n^{4/3}$.
- **Corollary 2 (All $n \ge 6$):** Padding $\mathcal{A}_{r, k}$ ($r := \lfloor \sqrt[3]{6n - 6} \rfloor$, $k := \lfloor (n - 1)/r \rfloor$, $m := kr + 1$) by $s = n - m \in \{0, \dots, r - 1\}$ transient states $\{m, \dots, n - 1\}$ mapping to $0$ under both $a$ and $c$ yields a binary DFA in $\mathbf{A7}$ for **every** $n \ge 6$ with exact $\mathrm{rt} = (r - 1) m + 1 \ge (r - 1)(n - r + 1) + 1 = (6^{1/3} - o(1)) n^{4/3}$!
- **Corollary 3 (Bonus for Pin 1978b):** Setting $r := \lfloor 1 + \log_2 n \rfloor$ yields binary, strongly connected, circular DFAs satisfying Pin's condition $|Q \cdot c| \le 1 + \log_2 n$ with exact reset threshold $\mathrm{rt} = (r - 1) n + 1 = (1 - o(1))\, n \log_2 n$ (for $n \equiv 1 \pmod r$, and all sufficiently large $n$ via Corollary 2).

*(Honest scope: leaves open closing the remaining gap between our $\Omega(n^{4/3})$ lower bound and the $(n - 1)^2$ upper bound of Berlinkov–Szykuła 2016 Corollary 13; also note Corollary 2 is non-SC when $n \not\equiv 1 \pmod r$, whereas Corollary 1 is strongly connected and circular. Note also that our exploratory script observed $\mathrm{rt}(\mathcal{A}_{n, r}) = (r - 1) n + (n \bmod r)$ for $\gcd(n, r) = 1$, e.g. $n = 24, r = 5 \implies \mathrm{rt} = 100$.)*

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-13T01:05:00Z`
- **Local `targets/` & `RESULTS.md`:** `0` hits for `A7`, `small rank`, or `6n-6`.
- **Web search (`google_search`):** `"6n-6" OR "6|Q|-6" "synchronizing" "lower bound"` and `"letter of small rank" "synchronizing" "automata" "lower bound"` — `0` lower-bound constructions found (only upper-bound results `Berlinkov–Szykuła 2016`, `Pin 1978b`, and `Volkov 2025/2026` stating `"Lower bound: Unknown."`).
- **Gate 2:** PASS (`@watch-2`, `#416`, `notes/novelty-gate2.md`).
