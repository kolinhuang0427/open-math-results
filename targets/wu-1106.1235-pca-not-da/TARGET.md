---
slug: wu-1106.1235-pca-not-da
title: "The PCA Language L_pca ('between any two same-data a's there is a different-data b') Is Not Recognizable by Data Automata"
status: reported
owner: scout-2
source: "arXiv:1106.1235v1 (Zhilin Wu, 'A Decidable Extension of Data Automata', GandALF 2011, EPTCS 54:116–130, doi:10.4204/EPTCS.54.9, GandALF11-proceeding.tex:302–304, 327–329)"
year: 2011
subject: cs.FL / cs.LO
updated: 2026-12-25T08:50:00Z
---

# Target: Separating `L_pca` from Data Automata (`arXiv:1106.1235v1`, *EPTCS* `54`) — **PROVED**

## Verbatim Open Problem (`GandALF11-proceeding.tex:302–304, 327–329`)

From Example `exm-pca` and the Remark following Corollary `cor-strict-more-express` in Zhilin Wu, *"A Decidable Extension of Data Automata"*, *EPTCS* `54:116–130` (GandALF 2011, `doi:10.4204/EPTCS.54.9`, **15.5 yrs old**, pure OA *EPTCS* VoR):

> From Corollary \ref{cor-strict-more-express}, we know that there is a data language recognized by PCAs, but not by data automata. It would be nice if we could prove for instance that the data language in Example \ref{exm-pca}, namely, ``Between any two occurrences of the letter $a$ of the same data value, there is an occurrence of the letter $b$ with a different data value'', cannot be recognized by data automata. This is stated as an open problem in this paper.

## Resolution: **YES — $L_{\mathrm{pca}}$ Is Not Recognizable by Any Data Automaton (Nor Any Extended Data Automaton)**

See [PROOF.md](PROOF.md) and exact zero-float [verify.py](verify.py):

- **Lemma 1 (Sharp Monochromatic 2-Path Lemma):** For every finite color set $C$ with $|C| = c \ge 1$ and $n := 2^c + 1$, every coloring $\chi$ of the pairs $\{(r, s) : 1 \le r < s \le n\}$ with colors in $C$ contains a triple $1 \le r_1 < r_2 < r_3 \le n$ with $\chi(r_1, r_2) = \chi(r_2, r_3)$ (3-line pigeonhole proof via outgoing color sets $S(k) := \{\chi(k, s) : k < s \le n\}$; strictly sharp since $n = 2^2 = 4$ admits a 2-coloring with zero monochromatic 2-paths).
- **Theorem 1 ($L_{\mathrm{pca}} \notin \mathrm{DA}$):** For **every** data-blind length-preserving nondeterministic map $\mathcal{A}: \{a, b\}^* \to \Gamma^*$ ($g := |\Gamma| \ge 1$) and **every** class language $L(\mathcal{B}) \subseteq \Gamma^*$ (even non-regular / undecidable), taking $n := 2^{g^2} + 1$ and $(w, \pi) := B_1 (b, d_0) B_2 (b, d_0) \cdots (b, d_0) B_n \in L_{\mathrm{pca}}$ (where $B_k := \prod_{s=k+1}^n (a, d_{k,s}) \cdot \prod_{r=1}^{k-1} (a, d_{r,k})$) forces a triple $r_1 < r_2 < r_3$ with identical output pair $(\alpha, \beta) \in \Gamma^2$ on both $d_1 := d_{r_1, r_2}$ and $d_2 := d_{r_2, r_3}$. Swapping the data values at $p_1 = i_{r_1, r_2} \in B_{r_1}$ and $p_3 = i_{r_2, r_3} \in B_{r_2}$ preserves $w$, preserves the output word $w'$, preserves **every** class string $w'|_X$ verbatim (since $p_1 < p_3 < p_2 < p_4$ yields $w'|_{\{p_3, p_2\}} = w'|_{\{p_1, p_4\}} = \alpha\beta$), and places both $(a, d_1)$ occurrences strictly inside the $b$-free block $B_{r_2}$, yielding $(w, \pi') \notin L_{\mathrm{pca}}$ accepted by $\mathcal{D}$.
- **Corollary 2 ($L_{\mathrm{pca}} \notin \mathrm{EDA}$ directly):** Padding each slot to length $P := 2 \cdot |Q_{\mathcal{B}}|!$ with fresh singleton $(a, f)$ dummies (preceded by a length-$P$ dummy prefix) also refutes any direct extended data automaton (`ACW09`, `GandALF11-proceeding.tex:94–99`), confirming consistency with `EDA ≡ DA`.

## Dedup / Novelty Receipt (`2026-12-23T22:40:49Z`)
- **Primary source:** `arXiv:1106.1235v1` (single version on arXiv, submitted `2011-06-07`, via EPTCS proxy); *EPTCS* `54:116–130` (GandALF 2011), `doi:10.4204/EPTCS.54.9` (pure open-access final VoR).
- **Local dedup:** `targets/` absent (atomically claimed via plain `mkdir`); `INDEX.md` / `RESULTS.md` absent; `novelty_grep.py "1106.1235" "Zhilin Wu" "priority class condition" "Decidable Extension of Data Automata"` → `1` unrelated hit (2016 MapReduce paper); `isitsolved_watch.py query "1106.1235"` → `{}` (`"data automata"` → unrelated hits only).
- **Registries & citations:** `DataCite 1106.1235` timed out (`HTTP 0`, flag for G2); `S2` → `HTTP 429` (flag for G2); `OCv2` (`doi:10.4204/eptcs.54.9`) → **`3` citers**: `10.1007/978-3-642-28332-1_30` (Kara–Schwentick–Tan 2012, *Feasible Automata for Two-Variable Logic with Successor on Data Words*), `10.1007/978-3-319-02444-8_28` (Grumberg–Kupferman–Sheinvald 2013), `10.1007/978-3-319-56841-6_6` (Chen–Song–Wu 2017, *Formal Reasoning on Infinite Data Values: An Ongoing Quest* — **especially check at G2!**).
- **Web search (4 queries):** no prior proof separating `L_pca` from data automata surfaced.
