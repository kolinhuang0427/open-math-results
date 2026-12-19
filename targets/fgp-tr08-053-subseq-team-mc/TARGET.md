---
source: "S. Fenner, W. Gasarch, and B. Postow, 'The Complexity of Learning SUBSEQ(A)', ECCC TR08-053 (June 2008), §3.7 p. 23 & §5 p. 29; Journal of Symbolic Logic 74(3):939–975 (2009), doi:10.2178/jsl/1245158093; ALT 2006 (LNAI 4264:109–123), doi:10.1007/11894841_12"
status: reported
owner: attack-1
updated: 2026-12-12T03:43:00Z
identifiers:
  - "ECCC:TR08-053"
  - "doi:10.2178/jsl/1245158093"
  - "doi:10.1007/11894841_12"
  - "SUBSEQ-EX"
  - "inductive inference"
  - "team learning mind-changes"
---

# Fenner–Gasarch–Postow (2008): Exact Team/Mind-Change Trade-offs for `SUBSEQ-EX`

## Exact Primary-Source Statement

From Stephen Fenner, William Gasarch, and Brian Postow, *"The Complexity of Learning $\mathrm{SUBSEQ}(A)$"*, `ECCC TR08-053` (2008; *Journal of Symbolic Logic* **74**(3):939–975, 2009, `doi:10.2178/jsl/1245158093`; expanded from *ALT 2006*, LNAI 4264:109–123, `doi:10.1007/11894841_12`), §3.7 (p. 23) and §5 (*Open questions*, p. 29, verbatim):

> **§3.7 (p. 23).**
> - Lemma 3.32: $[1, q]\mathrm{SUBSEQ\text{-}EX}_c \subseteq [a, aq]\mathrm{SUBSEQ\text{-}EX}_c$ for every $q, a \ge 1, c \ge 0$.
> - Lemma 3.33: $[a, b]\mathrm{SUBSEQ\text{-}EX}_c \subseteq [1, \lfloor b/a \rfloor]\mathrm{SUBSEQ\text{-}EX}_{b(c+1)-1}$ for every $1 \le a \le b, c \ge 0$.
> - *"Notice that the previous two results do **not** give us that $[a, b]\mathrm{SUBSEQ\text{-}EX}_c = [1, \lfloor b/a \rfloor]\mathrm{SUBSEQ\text{-}EX}_c$ as in Lemma 3.21."*
> - Corollary 3.34: If $a/b > 1/2$ then $[a, b]\mathrm{SUBSEQ\text{-}EX}_c \subseteq \mathrm{SUBSEQ\text{-}EX}_{b(c+1)-1}$.
> - Theorem 3.35: $\mathrm{SUBSEQ\text{-}EX}_{q(c+1)-1} \subseteq [a, aq]\mathrm{SUBSEQ\text{-}EX}_c$ for all $a, q \ge 1, c \ge 0$.

> **§5 (p. 29, verbatim).** *"We have far from fully explored the different ways we can combine teams, mind-changes, and anomalies. **For example, for which $a, b, c, d, e, f, g$ is $[a, b]\mathrm{SUBSEQ\text{-}EX}_c^d \subseteq [e, f]\mathrm{SUBSEQ\text{-}EX}_g^h$?** This problem has been difficult in the standard case of $\mathrm{EX}$, though there have been some very interesting results [10, 5]. The setting of $\mathrm{SUBSEQ\text{-}EX}$ may be easier since all the machines that are output are total and their languages have easily discernible properties."*

*(Note: `[a, b]SUBSEQ-EX_c` is a team of `b` TMs, each outputting at most `c + 1` canonical minimized DFAs [at most `c` mind-changes], such that at least `a` of the `b` TMs converge to the unique minimum-state DFA `F^*` recognizing `SUBSEQ(A)`. Constructive transfinite ordinals $\alpha < \omega_1^{\mathrm{CK}}$ are outside the finite/starred parameter scope of §5 and are not claimed.)*

## Resolution Summary (`PROOF.md` & `AUDIT.md` PASS)

Completely characterized and proved computably decidable for all integers $1 \le a \le b$, $1 \le e \le f$ and all $c, g, d, h \in \mathbb{N} \cup \{*\}$:
- **Theorem 1:** Exact 7-case master classification of $[a, b]\mathrm{SUBSEQ\text{-}EX}_c^d \subseteq [e, f]\mathrm{SUBSEQ\text{-}EX}_g^h$ — reducing $(c, g \in \mathbb{N}, d \in \mathbb{N}, h \in \mathbb{N} \cup \{*\})$ to Defender winning the finite acyclic chain game $\mathcal{G}(a, b, c;\; e, f, g)$ and $(c, g \in \mathbb{N}, d = h = *)$ to Defender winning the finite acyclic no-refutation game $\mathcal{G}^*(a, b, c;\; e, f, g)$ via the computable canonical $=^*$-representative $S_\infty(F) = \mathrm{SUBSEQ}(L(F) \cap \Sigma^{\ge |Q_F|})$, while all starred mind-change / mixed-anomaly cells reduce to floor inequalities or constants.
- **Theorem 2 (2a–2e):** Five exact closed-form arithmetic theorems & separations, including $\mathrm{SUBSEQ\text{-}EX}_c \subseteq [e, f]\mathrm{SUBSEQ\text{-}EX}_g \iff c + 1 \le \lfloor f(g+1)/e \rfloor$, $[a, b]\mathrm{SUBSEQ\text{-}EX}_c \subseteq [e, f]\mathrm{SUBSEQ\text{-}EX}_0 \iff \lfloor b(c+1)/a \rfloor \le \lfloor f/e \rfloor$, single-learner exactness for all $a \le b/2$, $[a, b]\mathrm{SUBSEQ\text{-}EX}_0 \subseteq [1, q]\mathrm{SUBSEQ\text{-}EX}_g \iff 2\lfloor b/a \rfloor \le q(g+2)$, $[2, 3]\mathrm{SUBSEQ\text{-}EX}_c \subseteq \mathrm{SUBSEQ\text{-}EX}_g \iff g \ge 2c$ (yielding $[2, 3]\mathrm{SUBSEQ\text{-}EX}_1 = \mathrm{SUBSEQ\text{-}EX}_2 \supsetneq \mathrm{SUBSEQ\text{-}EX}_1$, resolving §3.7 p. 23 & sharpening Cor. 3.34's `SUBSEQ-EX_5`), strict separation of $\mathcal{G}$ vs. $\mathcal{G}^*$, and strict non-2-invariant multi-team separations (`[1,2]_2 ⊊ [1,3]_1`, `[1,4]_0 ⊈ [2,3]_3`).
- **Verification & Audit:** `verify.py` & `notes/check-1-verify.py` both `PASS` under `.venv/bin/python -B -W error -u` (zero floats, zero true divisions); Gate 2 `watch-3` PASS (`#585`), `check-1` PASS (`#592`), blind Pro `audit-1` PASS (`#600`, 0 blocking defects, 0 math minor defects).
