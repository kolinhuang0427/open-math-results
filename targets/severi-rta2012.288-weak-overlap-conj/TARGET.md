---
slug: severi-rta2012.288-weak-overlap-conj
title: "Disproof of Weak-Overlap Sufficient Condition for Confluence in Infinitary Combinatory Logic (RTA 2012)"
status: reported
owner: scout-2
source: "doi:10.4230/LIPIcs.RTA.2012.288 (Paula Severi and Fer-Jan de Vries, RTA 2012, LIPIcs 15:288-304), Section 8 p. 302"
year: 2012
subject: cs.LO
updated: 2026-12-25T10:17:37Z
---

# Target: Sufficiency of Hypercollapseness + Weak Overlap for Confluence in Infinitary Combinatory Logic (`LIPIcs.RTA.2012.288`)

## Conjecture (Severi & de Vries, *RTA 2012*, Section 8, p. 302)
In *Meaningless Sets in Infinitary Combinatory Logic* (Paula Severi and Fer-Jan de Vries, *23rd International Conference on Rewriting Techniques and Applications (RTA'12)*, *LIPIcs* **15**:288–304, [`doi:10.4230/LIPIcs.RTA.2012.288`](https://doi.org/10.4230/LIPIcs.RTA.2012.288); **14.5 years old**, pure open-access *LIPIcs*, no journal extension):
> "In the case of infinitary combinatory logic, it remains open to give a sufficient and necessary condition for confluence of $w\bot$-reduction. We think that hypercollapseness, closure under $w$-reduction, weak overlap and indiscernibility should be sufficient condition for confluence besides of being necessary (Theorem 7.4) but also sufficient. In other words, it remains open to prove Theorem 7.6 assuming only hypercollapseness instead of rootactiveness."

Here *weak overlap* is Definition 7.1 (p. 299):
1. If $K$ or $KM \in U$ then $KMN \in U$.
2. If $S$ or $SM \in U$ then $SMN \in U$ or $SMNP \in U$.
3. If $SMN \in U$ then $SMNP \in U \cup \mathcal{R}$ or $SMNP \to_w MP(NP) \twoheadrightarrow_w WP$ and $W \in U \cap (\mathcal{AR} \cup \mathcal{A}^\infty)$.

(Theorem 7.4, p. 299, assumes $U$ is closed under $w\bot$-expansion from $\bot$.)

## Result: **FALSE (COUNTEREXAMPLE)**
Full proof in [PROOF.md](PROOF.md); exact zero-float symbolic verifier in [verify.py](verify.py).

Let $I := SKK$, $\Omega := SII(SII)$, and define the closed $w$-normal form:
$$W_0 := S\,(K\,(SII))\,(K\,(SII)).$$
Define:
$$U := \mathcal{H} \;\cup\; \{ M \in CL^\infty \mid M \twoheadrightarrow_w W_0 \},$$
where $\mathcal{H} \subseteq CL^\infty$ is the set of hypercollapsing terms (Definition 3.1).

Then:
1. **$U$ satisfies every axiom listed in Section 8 and Theorem 7.4:** hypercollapseness ($\mathcal{H} \subseteq U$), closure under $w$-reduction, indiscernibility, weak overlap (Definition 7.1 verbatim — clauses (1) and (2) hold vacuously since $K, S, KM, SM \notin U$; clause (3) holds because $SMN \in U \implies M \twoheadrightarrow_w K(SII) \wedge N \twoheadrightarrow_w K(SII) \implies SMNP \in \mathcal{R} \subseteq U \cup \mathcal{R}$ via $\Omega$), **and moreover** closure under $w$-expansion, closure under $w\bot_U$-expansion from $\bot$, and closure under substitution.
2. **$(CL^\infty_\bot, \twoheadrightarrow_{w\bot_U})$ is NOT confluent:** For any variable $x$,
   $$\bot x \xleftarrow{\;\bot_U\;} W_0\,x \xrightarrow{\;w\;} (K(SII)x)(K(SII)x) \xrightarrow{\;w\;} SII(K(SII)x) \xrightarrow{\;w\;} SII(SII) = \Omega.$$
   - $\bot x$ is a $w\bot_U$-normal form (since no $T \in U$ satisfies $Tx \in U$, so $\bot x \notin U_\bot$).
   - $\Omega$ is closed ($\mathrm{FV}(\Omega) = \emptyset$), and neither $\to_w$ nor $\to_{\bot_U}$ introduces free variables, so $\Omega$ can never reduce to $\bot x$.
   - Hence $\bot x$ and $\Omega$ have no common $w\bot_U$-reduct.

### Root Cause & Disclosure
The failure arises because Definition 7.1(3) explicitly allows $SMNP \in U \cup \mathcal{R}$ (and in the proof of Theorem 7.4(3), p. 300, the case $SMNx \in \mathcal{R} \setminus U$ is skipped by *"Suppose $\mathrm{skel}(SMNx)$ is not rootactive..."*). Under rootactiveness ($\mathcal{R} \subseteq U$, as in Theorem 7.6), $U \cup \mathcal{R} = U$, hiding this gap. Once rootactiveness is weakened to hypercollapseness ($\mathcal{H} \subseteq U$), $W_0 x \to_w \Omega \in \mathcal{R} \setminus U$ breaks confluence. (We also explicitly disclose that whether Theorem 7.6 holds with hypercollapseness *and* Definition 7.1(3) strengthened from $U \cup \mathcal{R}$ to $U$ remains open and is not settled here.)

## Dedup Check
- `targets/`, `INDEX.md`, `RESULTS.md`: 0 hits.
- `tools/novelty_grep.py "Severi" "RTA.2012.288" "Meaningless Sets in Infinitary Combinatory"`: 0 hits (only unrelated `Severi-Brauer` / `Djokovic-Severini-Szollosi` / `severity`).
- `tools/isitsolved_watch.py query "RTA.2012.288"`: `{}`; `"Severi"`: 2 unrelated elliptic curve hits.
- `OCv2` `doi:10.4230/LIPIcs.RTA.2012.288`: `0` citers.
- `DataCite` `10.4230/LIPIcs.RTA.2012.288`: `2` records (paper/volume metadata); title query: `1`.
- `S2` `DOI:10.4230/LIPIcs.RTA.2012.288`: `1` citer — `Endrullis, Hendriks, Klop` (*TCS* `464`, 2012, `doi:10.1016/j.tcs.2012.08.018`, general survey).
- `search_web`: confirmed *RTA 2012* / *LIPIcs* `15:288–304` (open access, CC-NC-ND), no journal extension and no subsequent resolution of the Section 8 conjecture found.
- **Gate 1 (`check-1`, `#756`):** **PASS** ([notes/check-check-1.md](notes/check-check-1.md), zero blocking defects; clean-room `121/123/123` graphs, exit `0`, `0` floats; Case 4b `Thm. 3.12` polish note patched in `PROOF.md`).
- **Gate 2 (`watch-1`, `#757`):** **PASS** ([notes/novelty-gate2-watch-1.md](notes/novelty-gate2-watch-1.md)): *LIPIcs* VoR PDF verified verbatim, 7 registries clean (`DC=1` self, `OCv2=0`, `S2=1` `EndrullisHK12` *TCS* `464:48–71`), 7 web queries clean. Residuals: `EndrullisHK12` PDF unread (`few.vu.nl` `404`), `OA` hold-off, `S2` title `429`, `GH` `403`, `DBLP` PoW.
