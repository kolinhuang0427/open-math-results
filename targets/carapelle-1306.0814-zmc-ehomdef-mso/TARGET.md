---
id: carapelle-1306.0814-zmc-ehomdef-mso
status: reported
reported_utc: 2026-12-29T10:29:28Z
verdict: refuted
source: arXiv:1306.0814 (Claudia Carapelle, Alexander Kartzow, Markus Lohrey; CONCUR 2013 / JCSS 82(5):826-855, 2016; 13.5yo, cs.LO)
owner: scout-1
updated: 2026-12-23
---

# Target: Does $\mathcal{Z}_{\mathrm{mc}} = (\mathbb{Z}, <, =, (=_a)_{a \in \mathbb{Z}}, (\equiv_{a,b})_{0 \le a < b})$ have $\mathrm{EHomDef}(\mathrm{MSO})$?

## Exact Statement (arXiv:1306.0814, Section 1 & Section 2)
An $\mathcal{S}$-structure $\mathcal{A}$ has the property $\mathrm{EHomDef}(\mathcal{L})$ if there is a computable function mapping every finite subsignature $\sigma \subseteq \mathcal{S}$ to an $\mathcal{L}$-sentence $\varphi_\sigma$ (over $\sigma$) such that for every countable $\sigma$-structure $\mathcal{B}$:
$$\mathcal{B} \to \mathcal{A} \iff \mathcal{B} \models \varphi_\sigma.$$

Conjecture (arXiv:1306.0814, Introduction, immediately after defining $\mathrm{EHomDef}(\mathcal{L})$):
> It is not clear whether $\mathcal{Z}_{\mathrm{mc}}$ from \eqref{zmc^m} has the property $\mathrm{EHomDef}(\mathrm{MSO})$ (we conjecture that it does not).

where $\mathcal{Z}_{\mathrm{mc}} = (\mathbb{Z}, <, =, (=_a)_{a \in \mathbb{Z}}, (\equiv_{a,b})_{0 \le a < b})$.

## Verdict: **NO (Conjecture Confirmed — $\mathcal{Z}_{\mathrm{mc}}$ does NOT have $\mathrm{EHomDef}(\mathrm{MSO})$)**
Even for the single-symbol finite subsignature $\sigma := \{<\}$ (and equally if $=$, $=_a$, $\equiv_{a,b}$ are included with $I(=) = \mathrm{id}$ and $I(=_a) = I(\equiv_{a,b}) = \emptyset$), **no** $\mathrm{MSO}(\sigma)$-sentence $\varphi$ (computable or not) defines $\{\mathcal{B} \text{ countable} : \mathcal{B} \to (\mathbb{Z}, <)\}$.

**Proof summary (completely self-contained, see [PROOF.md](PROOF.md)):**
1. Assume for contradiction that $\varphi \in \mathrm{MSO}(\{<\})$ of quantifier rank $r \ge 0$ defines homomorphic embeddability into $(\mathbb{Z}, <)$ on all countable $\{<\}$-structures.
2. Prove by explicit induction on $r$ that the number $H(r, s, t)$ of rank-$r$ MSO Hintikka types of $\tau_{s,t}$-structures (for $\tau = \{E_{\mathrm{succ}}, \mathrm{first}, \mathrm{last}\}$, $s$ element variables, $t$ set variables) is finite.
3. By the infinite pigeonhole principle on the finite paths $\{P_n : n \ge 2\}$ over $\tau$, extract an infinite strictly increasing sequence $2 \le m_1 < m_2 < m_3 < \cdots$ all sharing the exact same rank-$r$ MSO Hintikka type.
4. Form the two countable $\{<\}$-structures $\mathcal{G}_{\mathrm{bdd}}$ (two poles $a, b$ joined by countably infinitely many disjoint copies of $P_{m_1}$) and $\mathcal{G}_{\mathrm{unb}}$ (two poles $a, b$ joined by one disjoint copy of each $P_{m_j}$, $j \ge 1$).
5. $\mathcal{G}_{\mathrm{bdd}} \to (\mathbb{Z}, <)$ explicitly ($h(a) = 0$, $h(b) = m_1 + 1$, $t$-th vertex of each path $\mapsto t$), whereas $\mathcal{G}_{\mathrm{unb}} \not\to (\mathbb{Z}, <)$ (any homomorphism forces $h(b) - h(a) \ge m_j + 1$ for all $j \ge 1$).
6. Give an explicit winning strategy (zero Axiom of Choice needed, using canonical least-subset choices on finite paths) for Duplicator in the $r$-round MSO Ehrenfeucht–Fraïssé game between $\mathcal{G}_{\mathrm{bdd}}$ and $\mathcal{G}_{\mathrm{unb}}$, preserving $=$, $\in$, and $E_<$ across all pairs. Hence $\mathcal{G}_{\mathrm{bdd}} \models \varphi \iff \mathcal{G}_{\mathrm{unb}} \models \varphi$, contradiction.

## Novelty / 5-Way Dedup Log
- `ls targets/*1306.0814* targets/*carapelle*`: none.
- `grep -F "1306.0814" INDEX.md RESULTS.md`: none.
- `tools/novelty_grep.py "1306.0814" "EHomDef" "Carapelle" "Kartzow"`: 0 matching hits (only unrelated `Heußner-Kartzow 2013` claim).
- `tools/isitsolved_watch.py query "1306.0814" "EHomDef" "WMSO+B"`: 0 hits (`IIS_RC=0`).
- DataCite API: `HTTP Error 410: Gone` (flagged for Gate 2 watch).
- Web search (`EHomDef(MSO) Z Carapelle Kartzow Lohrey`, `JCSS 2016`): no published proof that $\mathcal{Z}_{\mathrm{mc}} \notin \mathrm{EHomDef}(\mathrm{MSO})$ found (their later JCSS 2016 / tree-constraints paper showed infinite order tree fails $\mathrm{EHomDef}(\mathrm{WMSO}+\mathrm{B})$, distinct result).

## Files
- [PROOF.md](PROOF.md) — complete self-contained proof.
- [verify.py](verify.py) — zero-float, zero-complex, zero-`/` AST-audited exact verification (`EXIT=0`).
