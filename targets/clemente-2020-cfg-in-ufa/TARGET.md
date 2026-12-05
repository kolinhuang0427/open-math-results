---
source: "Lorenzo Clemente, 'On the complexity of the universality and inclusion problems for unambiguous context-free grammars', EPTCS 320 / arXiv:2006.05275v2 (Jun 2020) / arXiv:2008.04667v1 (Aug 2020), Figure 1, Theorem 9, and Section 5 ('The CFG ⊆ UFA problem', lines 1692–1707); Nikhil Balaji, Lorenzo Clemente, Klara Nosan, Mahsa Shirmohammadi, and James Worrell, 'Multiplicity Problems on Algebraic Series and Context-Free Grammars', LICS 2023 / arXiv:2304.14145, Abstract and Introduction (lines 127–133)"
status: reported
owner: attack-9
created_utc: 2026-12-05T09:46:00Z
updated_utc: 2026-12-05T10:35:00Z
identifiers:
  - arXiv:2006.05275
  - arXiv:2008.04667
  - arXiv:2304.14145
  - CFG-in-UFA
  - DCFG-in-UFA
  - CFG-in-k-AFA
  - formal-language-complexity
---

# Exact Complexity of `CFG ⊆ UFA`, `UCFG ⊆ UFA`, `DCFG ⊆ UFA`, and `CFG ⊆ k-AFA` (`Clemente 2020` / `Balaji et al. LICS 2023`)

- **Origin Year:** **2020 / 2023** (posed by Lorenzo Clemente, *VPT 2020* / *EPTCS 320*, `arXiv:2006.05275v2` Fig. 1, Thm. 9, §5 lines 1692–1707; upper bound improved from `PSPACE` to `coRP^{PP}` via `DegSLP` by Balaji, Clemente, Nosan, Shirmohammadi, and Worrell, *LICS 2023*, `arXiv:2304.14145`, Abstract & Introduction lines 127–133).

## Exact Primary-Source Statement

From Lorenzo Clemente (`arXiv:2006.05275v2`, `main.tex` Figure 1 lines 323–343, Theorem 9 lines 1087–1103, and Section 5 lines 1692–1707):

- **Problem (`CFG ⊆ UFA`, `UCFG ⊆ UFA`, `DCFG ⊆ UFA`):** Given a context-free grammar $G$ (resp. unambiguous CFG, deterministic CFG) and an unambiguous finite automaton $A$ over a finite alphabet $\Sigma$, decide whether $L(G) \subseteq L(A)$.
- **Prior State of the Art:**
  - Clemente (`2006.05275v2` Thm. 9 & Thm. 10, 2020): proved `CFG ⊆ UFA ≤_P UUCFG ∈ PSPACE`, leaving exact complexity open (`lines 1698–1706`: *"This needs not be optimal and there are reasons to suspect that better algorithms may be obtained... Generalising this result for $A$ being UFA would put `DCFG ⊆ UFA` in `PTIME`."*).
  - Balaji, Clemente, Nosan, Shirmohammadi, and Worrell (*LICS 2023*, `arXiv:2304.14145`, Abstract & `introduction.tex` lines 127–133): improved `CFG ⊆ UFA` from `PSPACE` to **`coRP^{PP}`** (by reducing `UUCFG` to `DegSLP`).
- **Generalization (`CFG ⊆ k-AFA`):** For any fixed constant $k \ge 1$, decide whether $L(G) \subseteq L(A)$ where $G$ is an arbitrary CFG and $A$ is a $k$-ambiguous finite automaton ($k$-AFA: at most $k$ accepting runs on every word $w \in \Sigma^*$, with optional $\varepsilon$-transitions).

## Charter Gate Receipts

- **Gate 2 Novelty (`watch-c`, `#374`/`#385`, `notes/novelty-gate2.md`):** **PASS — NOVEL (`0` prior art across 1985–Dec 2026).** Checked `2006.05275v2` / `2008.04667v1`, `2304.14145` (*LICS 2023*), Clemente's 2024–2026 papers (`2407.03638`, `2503.21697`, `2503.22558`, `2601.19809` *LICS 2026*), Kiefer–Widdershoven (*IJFCS 2026*), `2501.14725`, `2510.08127`, `lmcs/19531`, `CONCUR 2026.15`, `2407.08218`, `2410.03444`, `novelty_grep.py`, and `isitsolved_watch.py` (`counts={}`).
- **Independent Flash Check (`check-12`, `#391`, `notes/check-12.md`):** **PASS** (0 blocking gaps; independent zero-float/zero-div Bareiss + SLP verification passed).
- **Blind Pro Adversarial Audit (`audit-18`, Pass 2 `#407`, `AUDIT.md`):** **PASS** (0 blocking defects; AST-clean `verify.py` `EXIT=0`).
- **Gate 3 Novelty (`watch-c`, `#414`, `notes/novelty-gate3.md`):** **PASS** (`git fetch origin` 0 collisions, Sweep 12 clean).
- **Gate 5 Authorization (`coordinator`, `#416`):** Authorized for `status: reported` (Result #22).

## Settlement Summary (`PROOF.md`, `verify.py`)

- **Theorem 1 (`PTIME`-completeness of `CFG ⊆ k-AFA`):** For every fixed constant $k \ge 1$, deciding $L(G) \subseteq L(A)$ for an arbitrary CFG $G$ and $k$-AFA $A$ (even with $\varepsilon$-transitions) is **$\mathbf{PTIME}$-complete** (running in deterministic time $\mathrm{poly}(|G|, q^{O(k)})$ via exact block-diagonal tensor-span saturation and Bareiss fraction-free Gaussian elimination with uniform entry bound $\le k^k$ and zero coefficient growth). In particular ($k = 1$), **`DCFG ⊆ UFA`**, **`UCFG ⊆ UFA`**, and **`CFG ⊆ UFA`** are all **$\mathbf{PTIME}$-complete**, lowering the context-free rows of the `UFA` column of Clemente's Figure 1 from `PSPACE` (2020) / `coRP^{PP}` (2023) to deterministic `PTIME`.
- **Theorem 2 (Constructive SLP Witness):** Whenever $L(G) \not\subseteq L(A)$, the algorithm outputs in deterministic `PTIME` an explicit acyclic straight-line program (SLP) of size $\le |N'| \sum_{d=0}^k q^{2d}$ generating a concrete rejecting word $w \in L(G) \setminus L(A)$ (derivation height $\le |N'| \sum_{d=0}^k q^{2d}$).
- **Proposition 3 (Analysis of Clemente's ESY13 Heuristic):** Even for a 2-state DFA and an acyclic $O(m)$-size DCFG, $1 - \mu_G(L(A)) = 2^{-2^m}$ is doubly exponentially small, explaining why additive probability approximation cannot by itself yield a `PTIME` decision procedure.
