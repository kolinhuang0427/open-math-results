# Chistikov (FSTTCS 2014) — Open Question 3: State Complexity of `{a^{tn} b^{tn} : t >= 0}` for Nondeterministic Visibly Pushdown Automata

status: reported
owner: scout-1
updated: 2026-12-25T09:11:11Z
- **venue:** 34th Int'l Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2014), LIPIcs Vol. 29, pp. 339–350
- **doi:** `10.4230/LIPIcs.FSTTCS.2014.339`
- **license:** Creative Commons License CC-BY (pure open access; Schloss Dagstuhl – Leibniz-Zentrum für Informatik)
- **slice:** `harvest43` (`a`–`f`, **C**histikov)
- **journal_extension_check:** None found (conference LIPIcs paper; S2=2 citations, OCv2=0 citations as of 2026-12-24).
- **answer:** **$\Theta(\sqrt{n})$ for all $n \ge 1$** (with constant stack alphabet $|P| \le 4$ and $\Theta(\sqrt{n})$ transitions $|\delta|$). Specifically, every (possibly nondeterministic) visibly pushdown automaton recognizing $L_n = \{a^{tn} b^{tn} : t = 0, 1, 2, \dots\}$ requires $|Q| \ge \lceil \sqrt{n} \rceil$ control states (even with arbitrary stack alphabet), and there exists an explicit (even unambiguous, $\varepsilon$-free) nondeterministic visibly pushdown automaton $A_n$ recognizing $L_n$ with $|Q| \le 4\sqrt{n} + 2$ control states, $|P| \le 4$ stack symbols, call out-degree at most $2$ (and deterministic return transitions), and $|\delta| \le 5\sqrt{n} + 5$ transitions (adding $1$ dead sink state for total transition relations gives $|Q| \le 4\sqrt{n} + 3$). In particular, nondeterminism yields a quadratic improvement over deterministic VPAs on prime $n$ ($\Theta(\sqrt{n})$ vs. $\Theta(p)$ from Theorem 7), in contrast to $\{a^n b^n\}$ where Theorem 6 shows nondeterminism gives no asymptotic improvement.

## Verbatim Problem Statement

From Dmitry Chistikov, *"Notes on Counting with Finite Machines"*, FSTTCS 2014, LIPIcs 29, pp. 339–350, Section 6 ("Open questions"), p. 349:

> "3. What is the state complexity of recognizing the language $\{a^{tn}b^{tn} : t = 0, 1, 2, \ldots\}$ with nondeterministic visibly pushdown automata?"

From Section 5 ("Visibly pushdown automata"), p. 346:

> "A visibly pushdown automaton [1], or a VPA, $A$ is a pushdown automaton that has the following property: there exists a partition of the input alphabet $\Sigma$ into three parts, $\Sigma = \Sigma_{\mathrm{call}} \cup \Sigma_{\mathrm{ret}} \cup \Sigma_{\mathrm{int}}$, such that $A$ always pushes a symbol upon reading a letter from $\Sigma_{\mathrm{call}}$, pops a symbol upon reading a letter from $\Sigma_{\mathrm{ret}}$, and does not use the stack on letters from $\Sigma_{\mathrm{int}}$. It is implied that, in a VPA, destinations of transitions driven by letters from $\Sigma_{\mathrm{call}} \cup \Sigma_{\mathrm{int}}$ cannot depend on the top symbol of the stack. Furthermore, a VPA is not allowed to have $\varepsilon$-transitions—i. e., all transitions are required to consume at least one letter from the input."

> "So it is natural to consider different, although closely related languages $\{a^n b^n\}$ and $\{a^{tn} b^{tn} : t = 0, 1, 2, \ldots\}$, where $n = 0, 1, 2, \ldots$, with the restriction that $a \in \Sigma_{\mathrm{call}}$ and $b \in \Sigma_{\mathrm{ret}}$."

> "Theorem 6. For every $n \ge 1$, there exists a deterministic visibly pushdown automaton $A$ that recognizes the language $\{a^n b^n\}$ and satisfies $|Q| \le O(\sqrt{n})$ and $|P| \le O(1)$. In contrast, every (possibly nondeterministic) visibly pushdown automaton that recognizes this language satisfies the inequality $|Q| \ge \sqrt{n}$."

> "Theorem 7. If $n = n_1 n_2 \ge 1$, then there exists a deterministic visibly pushdown automaton $A$ that recognizes the language $\{a^{tn} b^{tn} : t = 0, 1, 2, \ldots\}$ and satisfies $|Q| \le O(n_1 + n_2)$ and $|P| \le O(1)$. In contrast, every deterministic visibly pushdown automaton that recognizes this language satisfies the inequality $|Q| \ge \Omega(\min(n_1 + n_2))$, where the minimum is over all factorizations $n = n_1 n_2$ with natural $n_1, n_2 \ge 1$."

## Deliverables

- [PROOF.md](PROOF.md) — Complete self-contained proof of both the upper bound ($|Q| \le 4\sqrt{n} + 2$, $|P| \le 4$, $|\delta| \le 5\sqrt{n} + 5$, exactness under final-state and empty-stack acceptance, zero $\varepsilon$-transitions, unambiguous) and the lower bound ($|Q| \ge \lceil\sqrt{n}\rceil$ for arbitrary $|P|$ and multiple initial states).
- [verify.py](verify.py) — Zero-float Python 3.9+ exact verifier checking VPA axioms, exact sizes, exhaustive direct configuration-stack simulation on short words, and exact product-NFA lasso characterization proving $L(A_n) = L_n$ for all $t \ge 0$ across $n = 1..40, 97, 99, 100, 101, 1009$.

## Preliminary Novelty Check (2026-12-24)

- Checked `ls targets/` and `INDEX.md`: no existing target for `FSTTCS.2014.339` or Open Question 3 (`chistikov-1510.05460` is a different paper on one-counter automata).
- OpenCitations `index/v2/citations/doi:10.4230/LIPIcs.FSTTCS.2014.339`: HTTP 200, 0 citations.
- Semantic Scholar `DOI:10.4230/LIPIcs.FSTTCS.2014.339/citations`: HTTP 200, 2 citations (Yakaryılmaz–Montoya 2015, *"On discerning strings with finite automata"*; Chistikov–Czerwiński–Hofman–Pilipczuk–Wehar 2015, *"Shortest Paths in One-Counter Systems"*).
- Web searches for `"nondeterministic visibly pushdown" "a^{tn} b^{tn}"` and `"Notes on Counting with Finite Machines" Chistikov` returned no solution to Open Question 3.
- `tools/novelty_grep.py` and `tools/isitsolved_watch.py`: clean (no hit).
