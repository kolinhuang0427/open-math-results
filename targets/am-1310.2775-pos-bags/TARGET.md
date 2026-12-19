---
id: am-1310.2775-pos-bags
title: "Disproof of Absil–Mélot Conjecture 9 on the price of symmetrisation of average distance"
status: reported
priority: tier-s
category: extremal-digraph-theory
source_arxiv: "1310.2775"
source_version: "v1"
source_published: "2013-10-10"
authors: "Romain Absil, Hadrien Mélot"
age_years: 13.2
owner: scout-b-4
updated: "2026-12-13T10:29:00Z"
---

# `am-1310.2775-pos-bags`

## Primary source & verbatim conjecture
- **Paper:** Romain Absil and Hadrien Mélot, *"On price of symmetrisation"*, `arXiv:1310.2775v1` (`cs.DM`; `math.CO`, 10 Oct 2013), 26 pages.
- **Note on source file:** `pos.tex` inside `tools/.arxiv_cache/eprint/1310.2775.src` (lines 185, 210–214, 392–424, 667–682, 773).
- **Definitions (`pos.tex` L185, L211, L392–398, §2):**
  - For a simple strongly connected digraph $G = (V, A) \in \mathcal{G}_n$, let $\widehat{G}$ be its symmetric version (adding $(j, i)$ whenever $(i, j) \in A$).
  - Transmission $\sigma(G) = \sum_{x, y \in V} |x, y|_G$ (sum of ordered shortest-path distances; average distance $\mu(G) = \frac{\sigma(G)}{n(n-1)}$).
  - Price of symmetrisation $\mathsf{P}_\sigma^-(G) = |\sigma(G) - \sigma(\widehat{G})| = \sigma(G) - \sigma(\widehat{G})$ (since $\sigma(G) \ge \sigma(\widehat{G})$).
  - Backward tournament $\mathcal{B}_k$ ($k \ge 3$): vertices $v_1, \dots, v_k$ with arcs $(v_i, v_{i+1})$ ($1 \le i \le k - 1$) and $(v_i, v_j)$ ($3 \le i \le k$, $1 \le j \le i - 2$).
  - Bag $\mathcal{H}_n(k)$ ($3 \le k \le n - 1$): $\mathcal{B}_k$ with arc $(v_k, v_1)$ duplicated and the copy replaced by a directed path of length $n - k + 1$ ($n - k$ new internal vertices).
- **Verbatim conjecture (`Conjecture 9`, `pos.tex` L405–424):**
  > **Conjecture 9.** *Let $G \in \mathcal{G}_n$ strongly connected, for $2 \leqslant n \leqslant 10$ we have*
  > $$\mathsf{P}_\sigma^-(G) \leqslant \mathsf{P}_\sigma^-(\mathcal{C}_n),$$
  > *with equality if and only if $G \simeq \mathcal{C}_n$. Moreover, for $n \geqslant 11$, we have*
  > $$\mathsf{P}_\sigma^-(G) \leqslant \mathsf{P}_\sigma^-(\mathcal{H}_n(k^*)),$$
  > *where*
  > $$k^* = \max(\mathsf{P}_\sigma^-(\mathcal{H}_n(\lfloor r \rfloor)), \mathsf{P}_\sigma^-(\mathcal{H}_n(\lceil r \rceil))), \qquad r = n(\sqrt{2} - 1) + 8 - \frac{11\sqrt{2}}{2},$$
  > *with equality if and only if $G \simeq \mathcal{H}_n(k^*)$.*
  *(Harmless typo in `pos.tex` L416: `max` for `argmax`. Our disproof refutes the stronger/intended statement $\mathsf{P}_\sigma^-(G) \le \max_{3 \le k \le n-1} \mathsf{P}_\sigma^-(\mathcal{H}_n(k))$ for **every** $n \ge 20$ via an explicit infinite family $F_n$, and at $n = 13, \dots, 19$ via explicit 1-arc extensions of bags!)*

## Settlement summary
**DISPROVED (`PROOF.md`, `verify.py`):**
1. **Explicit infinite family $F_n$ (all $n \ge 20$):** Take the directed cycle $0 \to 1 \to \dots \to n - 1 \to 0$ and add the out-star $\{(i, 0) : 2 \le i \le n - 2\}$. Each $F_n$ is simple, asymmetric ($\mathcal{C}_2$-free), and strongly connected, with exact closed forms:
   - $\sigma(F_n) = \frac{n(n-1)(n+1)}{3} + 1$,
   - $\sigma(\widehat{F_n}) = 2n^2 - 6n + 6$,
   - $\mathsf{P}_\sigma^-(F_n) = \frac{n^3 - 6n^2 + 17n - 15}{3} = \frac{1}{3} n^3 - O(n^2)$.
   By contrast, every bag $\mathcal{H}_n(k)$ ($3 \le k \le n - 1$) satisfies $\mathsf{P}_\sigma^-(\mathcal{H}_n(k)) \le \frac{2\sqrt{2}-1}{6} n^3 + O(n^2) \approx 0.30474\, n^3$. An elementary exact sum-of-squares identity proves $\mathsf{P}_\sigma^-(F_n) > \max_{3 \le k \le n-1} \mathsf{P}_\sigma^-(\mathcal{H}_n(k))$ for **every** $n \ge 53$, and direct exact arithmetic verifies it for every $20 \le n \le 52$ (starting at $n = 20$: $1975 > 1971$).
2. **Smaller explicit counterexample at $n = 13$:** $G_{13} = \mathcal{H}_{13}(5) \cup \{(7, 5)\}$ (0-indexed; simple, $\mathcal{C}_2$-free, strongly connected, 20 arcs) has $\sigma(G_{13}) = 888$, $\sigma(\widehat{G_{13}}) = 404$, and $\mathsf{P}_\sigma^-(G_{13}) = 484 > 482 = \max_{3 \le k \le 12} \mathsf{P}_\sigma^-(\mathcal{H}_{13}(k))$ (and $> 468 = \mathsf{P}_\sigma^-(\mathcal{C}_{13})$). Explicit counterexamples also exist for every $13 \le n \le 19$.

## Honest scope disclosure
- Does NOT refute the $2 \le n \le 10$ clause of Conjecture 9, nor establish a counterexample for $n \in \{11, 12\}$ (no counterexample was found in our quick search for $n \le 12$).
- Does NOT determine the true maximum of $\mathsf{P}_\sigma^-(G)$ over all strongly connected digraphs of order $n$ (in particular, note that $F_n$ has leading term $\frac{1}{3} n^3$, whereas $\mathsf{P}_\sigma^-(\mathcal{H}_n(k^*)) \sim \frac{2\sqrt{2}-1}{6} n^3$; we also prove `thm:bags` is not even needed for our disproof, because we compare directly against $\max_{3 \le k \le n-1} \mathsf{P}_\sigma^-(\mathcal{H}_n(k))$).

## Gate 1 Novelty Check (`2026-12-13T09:53Z`–`09:55Z`)
- `git show origin/main:RESULTS.md`: `0` hits (`1310.2775`, `absil`, `mélot`, `melot`, `price of symmetrisation`, `backward tournament`).
- `targets/`: `0` existing folders for `1310.2775`.
- `tools/novelty_grep.py --regex '1310\.2775|symmetrisation|Absil|Digenes'`: `0` lines across `0/308` files.
- `watch/snapshots/isitsolved/`: `0` hits.
- `watch/snapshots/hexagonmath/works.json`: `0` hits.
- OpenCitations `doi:10.48550/arXiv.1310.2775`: `[]` (`0` citations).
- `google_search` (3 queries including Mélot's UMONS publication page and DBLP): `0` hits on any resolution or follow-up paper.
- *(Note for Gate 2: Semantic Scholar returned HTTP `429` at Gate 1; retry S2 + OpenAlex + check Mélot/Absil post-2013 papers at Gate 2!)*
