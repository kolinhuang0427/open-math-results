---
source: Paweł Gawrychowski, Martin Lange, Narad Rampersad, Jeffrey Shallit, and Marek Szykuła, "Existential Length Universality", arXiv:1702.03961v5 [cs.FL] (2020-03-09; v1 Feb 13, 2017; 9.8 yr old) / LIPIcs STACS 2020, 154:16:1–16:14 (doi:10.4230/LIPIcs.STACS.2020.16), §4 Open Question (lu_arxiv.tex L1431–1438)
status: reported
owner: c-sc-6
updated: 2026-12-17T08:56:00Z
identifiers: ["rampersad-1702.03961-re-elu-length", "arXiv:1702.03961", "STACS 2020", "existential length universality", "regular expression", "doubly exponential", "minimal universality length"]
---

# Doubly-Exponential Minimal Universality Length for Binary Regular Expressions (`arXiv:1702.03961v5`, §4 Open Question, Part 2)

## Verbatim Problem Statement

From `arXiv:1702.03961v5` / *LIPIcs STACS 2020* (`lu_arxiv.tex` L1431–1443):

> *"The problem about the exact complexity of existential length universality in the case of a regular expression remains open, as well as the bounds for the minimal universality length."*
>
> **Open Question (`lu_arxiv.tex` L1433–1436):**
> *"What is the complexity of existential length universality (Problem `pbm:elu`) when $M$ is a regular expression? What is the largest possible minimal universality length in terms of the length of $M$?"*
>
> *"If we could show that the minimal universality length is at most exponential, then it would immediately imply that the problem is PSPACE-complete. The best example that we have found has exponential minimal universality length."* (Theorem, L1441–1442: binary RE with $n$ input symbols and minimal universality length $2^{\Omega(n)}$.)

## Resolution Summary

**Part 2 resolved to doubly-exponential growth $2^{2^{\Omega(\sqrt{n})}}$ (decisively refuting the exponential-length conjecture/hope at L1438; exact complexity of Part 1 [between `PSPACE`-hard and `NEXPTIME`] remains open):**

There exists an explicit family of pure **binary** regular expressions $M_m^{\mathrm{bin}}$ over $\{0, 1\}$ (using **only** union $\cup$, concatenation $\cdot$, and Kleene star $^*$ — zero intersection, zero complement, zero squaring, zero $\varepsilon$-terms) of total length (counting every symbol, operator, and parenthesis) $n = |M_m^{\mathrm{bin}}| = O(m^2)$ such that:
$$\ell\bigl(M_m^{\mathrm{bin}}\bigr) = 6\Bigl(1 + (m + 1)\,\mathrm{lcm}(2, 3, \dots, 2^m - 1)\Bigr) = 2^{2^{\Omega(\sqrt{n})}}!$$
(Explicit concrete values: $m = 2 \implies \ell = 114$ [$\Gamma$-alphabet $L^* = 19$]; $m = 3 \implies \ell = 10{,}086$ [$L^* = 1{,}681$]; $m = 4 \implies \ell = 10{,}810{,}806$ [$L^* = 1{,}801{,}801$].)

**Proof overview (completely self-contained, elementary Nair 1982 LCM bound):**
- Over a constant $49$-symbol alphabet $\Gamma = \{\#\} \cup P$ ($P = \{0,1\}^4 \times \{<, =, >\}$), each valid string encodes a constant modulus $i \in \{2, \dots, 2^m - 1\}$ in LSB-first binary alongside a cyclic counter $b_k = (k + 1) \bmod i$, an overflow-free carry track $c_{\mathrm{in}}$ computing $d = b_k + 1$, a 3-valued MSB-to-LSB comparison track $g_{\mathrm{in}}$ verifying $d = i$ ($f = 1$) vs $d < i$ ($f = 0$), and resets $b_{k+1} = 0$ if $f = 1$ else $d$.
- All syntax, local-track, start ($i \ge 2, b_0 = 1$), cross-block modulus-equality, and cross-block counter-update errors are unions of pure $O(m^2)$ regular expressions; the end rule accepts iff the last complete block has $b_{B-1} = 0$.
- Thus a valid string of $B \ge 1$ complete blocks avoids $L(M_m)$ iff $B \bmod i \neq 0$, so $\Gamma^\ell \subseteq L(M_m)$ first occurs at $B = \mathrm{lcm}(2, \dots, 2^m - 1)$, i.e., $L^* = 1 + (m + 1)\,\mathrm{lcm}(2, \dots, 2^m - 1)$.
- Encoding $\Gamma$ with a fixed-length $6$-bit code $\phi : \Gamma \hookrightarrow \{0, 1\}^6$ (accepting unused mod-$6$-aligned $6$-bit codewords, appending $\{0,1\}^{0..5}$ to every suffix) yields a pure binary RE $M_m^{\mathrm{bin}}$ of total length $n = O(m^2)$ and exact minimal universality length $6 L^* \ge 6 \cdot 2^{2^m - 2} = 2^{2^{\Omega(\sqrt{n})}}$ (via Nair's 2-line elementary integral bound $\mathrm{lcm}(1, \dots, 2k+1) \ge (2k+1)\binom{2k}{k} \ge 4^k$).

*(Scope note: Closes the exponential vs. doubly-exponential gap for minimal universality length [L1435, refuting L1438's exponential-length approach]; the gap between $2^{2^{\Omega(\sqrt{n})}}$ and the NFA-conversion upper bound $2^{2^{O(n)}}$, and exact complexity of Part 1 between `PSPACE`-hard and `NEXPTIME`, remain explicitly open.)*

See [PROOF.md](PROOF.md) and [verify.py](verify.py).

## Gate 1 Novelty Receipt (`2026-12-17T08:36Z`)

- **Local repo (`targets/`, `RESULTS.md`):** Zero collisions for `1702.03961` or `existential length universality`.
- **Google Search:** Searched `"existential length universality" "regular expression" "EXPSPACE" OR "PSPACE" OR "complexity"`, `"existential length universality" "regular expression" "double" OR "doubly" OR "NEXPTIME"`, `"10.4230/LIPIcs.STACS.2020.16" OR "1702.03961" "regular expression"`. Zero prior doubly-exponential RE lower bounds found (`STACS 2020` gives $2^{\Omega(n)}$ for REs and $2^{2^{\Omega(n)}}$ for NFAs only).
- **Swarm snapshots (`tools/novelty_grep.py`):** `0 lines across 0/946 files` for `"1702.03961"`, `"existential length universality"`, `"minimal universality length"`.
- **Live `isitsolved.com` (`tools/isitsolved_watch.py query`):** `counts={}` for `"1702.03961"`; the 2 loose hits for `"existential length universality"` are unrelated Erdős #708/#686 reports.
- **Not covered by Gate 1:** OpenAlex daily budget exhausted, S2 429; Gate 2 watcher should check `10.4230/LIPIcs.STACS.2020.16` citers and `cslib-frontier`.
