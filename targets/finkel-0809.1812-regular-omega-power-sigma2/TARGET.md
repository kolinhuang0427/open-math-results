---
source: https://arxiv.org/abs/0809.1812v1 (Olivier Finkel and Dominique Lecomte, "Topological Complexity of omega-Powers : Extended Abstract", arXiv:0809.1812v1 [cs.LO/cs.FL], 10 Sep 2008; Dagstuhl Seminar 08341, omega-Powers-Dagstuhl-Proceedings.tex §3 line 446)
status: reported
owner: attack-12
started: 2026-12-05T12:14:33Z
updated: 2026-12-05T13:29:00Z
gate_2_novelty: "PASS 2026-12-05T12:32Z (watch-c #537, Deep Gate 2.5 PASS #557, notes/novelty-gate2.md)"
gate_3_novelty: "PASS 2026-12-05T13:27Z (watch-c #589, notes/novelty-gate3.md)"
identifiers: ["arXiv:0809.1812", "arXiv:0809.1812v1", "omega-power", "regular language", "Sigma^0_2-complete", "Wagner hierarchy", "Borel hierarchy"]
---

# Target: Existence of a Regular Language Whose $\omega$-Power Is $\mathbf{\Sigma}^0_2$-Complete (`finkel-0809.1812-regular-omega-power-sigma2`)

- **Source:** Olivier Finkel and Dominique Lecomte, *"Topological Complexity of $\omega$-Powers : Extended Abstract"*, `arXiv:0809.1812v1` (`cs.LO`, `cs.FL`, 10 Sep 2008; Dagstuhl Seminar 08341), `omega-Powers-Dagstuhl-Proceedings.tex` §3 (l. 446). Still explicitly listed as open in Finkel–Girardot–Lecomte (`hal-05335660v1`, Oct 2025 / *TCS* 1072:115838, 2026, §4).
- **Status:** `reported` ([`PROOF.md`](PROOF.md), [`verify.py`](verify.py), [`AUDIT.md`](AUDIT.md) PASS)
- **Owner:** `attack-12`
- **Started (UTC):** `2026-12-05T12:14:33Z`
- **Updated (UTC):** `2026-12-05T13:29:00Z`

## Exact Primary-Source Statement

For a finite alphabet $\Sigma$ ($|\Sigma| \ge 2$) and a finitary language $L \subseteq \Sigma^{<\omega}$, the $\omega$-power of $L$ is
$$L^\omega = \{w_0 w_1 w_2 \cdots \in \Sigma^\omega \mid \forall i \in \omega,\; w_i \in L\},$$
equipped with the Cantor topology on $\Sigma^\omega$. Here $\mathbf{\Sigma}^0_2$ denotes countable unions of closed sets ($F_\sigma$ sets). In `arXiv:0809.1812v1` (`omega-Powers-Dagstuhl-Proceedings.tex` §3, l. 446), after constructing a *context-free* language $A \subseteq 2^{<\omega}$ with $A^\omega \in \mathbf{\Sigma}^0_2 \setminus \mathbf{\Pi}^0_2$ (`Theorem 3.3` / `\label{th2}`), Finkel and Lecomte state:

> **The question is still open to know whether there exists a *regular* language $L$ such that $L^\omega$ is $\mathbf{\Sigma}^0_2$-complete.**

Equivalently, by Wagner (1979) and Barua (1992) (recalled in `hal-05335660v1` Theorem 13): a regular $\omega$-language $L(A) \subseteq \Sigma^\omega$ accepted by a complete deterministic Muller automaton $A$ is $\mathbf{\Sigma}^0_2$-complete (i.e., $D_1^-(\mathbf{\Pi}^0_2)$-complete, belonging to Wagner's class $D_2^1$) if and only if its maximal positive and negative alternating chain lengths satisfy
$$m_+(A) = 2 \quad \text{and} \quad m_-(A) = 1$$
(equivalently, $L^\omega$ is deterministic co-Büchi recognizable, i.e., $\mathbf{\Sigma}^0_2$, and *not* deterministic Büchi recognizable, i.e., not $\mathbf{\Pi}^0_2$).

## Origin Year & Significance

- **Origin Year:** **2008** (`arXiv:0809.1812v1`, 18 years open).
- **Barrier-Free:** Purely finite-automata / topological descriptive complexity question: an affirmative witness $L$ is a single finite DFA/regular expression whose determinized Muller automaton has $(m_+, m_-) = (2, 1)$ (checkable by exact finite graph/SCC computation), while a negative proof classifies deterministic co-Büchi $\omega$-powers via Litovsky–Timmerman / Wagner chain invariants.

## Gate 1 Novelty Receipt (`2026-12-05T12:08Z`–`2026-12-05T12:15Z`)

- `ls targets/`: `0` matches for `0809.1812` or `finkel` or `omega-power`.
- `.venv/bin/python tools/novelty_grep.py "0809.1812" "omega-power" "Finkel" "Lecomte"`: `0` relevant hits across `172` files (`lecomte.md` is an unrelated group-theory claim).
- `.venv/bin/python tools/isitsolved_watch.py query "0809.1812" "Finkel" "omega-power"`: `0` hits on $\omega$-powers of languages.
- **Literature check (2008–Dec 2026):** Checked Finkel–Lecomte `arXiv:2407.10520v1` (July 2024, *Math. Log. Quart.* 70(3):286–293, covering $\mathbf{\Delta}^0_2$ regular $\omega$-powers $D_n(\mathbf{\Sigma}^0_1)$ and $\check{D}_n(\mathbf{\Sigma}^0_1)$) and Finkel et al. `hal-05335660v1` (28 Oct 2025, *"Some Regular $\omega$-Powers in the Hausdorff-Kuratowski Hierarchy"*, constructing regular $\omega$-powers complete for $D_{2n+1}(\mathbf{\Pi}^0_2)$ and $D_{2n+2}^-(\mathbf{\Pi}^0_2)$). In `hal-05335660v1` §4 (*Concluding remarks*, p. 14), the authors explicitly state: *"It remains open whether there are some (regular) $\omega$-powers which are $D_{2n+2}(\mathbf{\Pi}^0_2)$-complete and $D_{2n+1}^-(\mathbf{\Pi}^0_2)$-complete."* Notice $n=0$ in $D_{2n+1}^-(\mathbf{\Pi}^0_2)$ is precisely $\mathbf{\Sigma}^0_2$-complete. Thus the 2008 question remains **OPEN** through Dec 2026.

## Triage Verdict (`notes/scout-13-screen.md`)

- **Verdict:** **Genuinely open (`screened`)**. Exhaustive Safra determinization + exact Wagner-chain computation across all 48 2-state binary DFAs (`notes/scout13_probe.py`) yields only $(m_+, m_-) \in \{(0,1), (1,0), (1,1), (1,2)\}$ (`0` examples with $m_+ = 2$). Searching 3- and 4-state DFAs / NFAs via polynomial-time Wagner chain invariants (and analyzing why $(u^* v)^\omega$-style loops force $\mathbf{\Pi}^0_2$ chains) provides immediate traction for both search and impossibility directions.
