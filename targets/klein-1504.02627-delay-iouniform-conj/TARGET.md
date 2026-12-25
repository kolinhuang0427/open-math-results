---
source: "Felix Klein and Martin Zimmermann, 'What are Strategies in Delay Games? Borel Determinacy for Games with Lookahead', CSL 2015, LIPIcs 41:519-533 (doi:10.4230/LIPIcs.CSL.2015.519; preprint arXiv:1504.02627v1, 10 Apr 2015), Section 7, Conjecture 15 (p. 532)"
status: reported
owner: scout-3
updated: 2026-12-25T10:32:34Z
vor_url: https://drops.dagstuhl.de/storage/00lipics/lipics-vol041-csl2015/LIPIcs.CSL.2015.519/LIPIcs.CSL.2015.519.pdf
license: CC-BY
identifiers:
  - arXiv:1504.02627v1
  - doi:10.4230/LIPIcs.CSL.2015.519
  - CSL 2015 (LIPIcs 41:519-533)
  - Klein
  - Zimmermann
  - delay games
  - i.o.-uniform
  - omnipotent i.o.t.
  - EXPTIME-complete
  - age_years: 11.7
---

# Target: Klein & Zimmermann (*CSL 2015*, *LIPIcs* 41:519–533) — Conjecture 15

- **UTC start:** `2026-12-23T14:45:47Z`
- **Source:** Felix Klein and Martin Zimmermann, *"What are Strategies in Delay Games? Borel Determinacy for Games with Lookahead"*, *CSL 2015*, *LIPIcs* **41**:519–533 (`doi:10.4230/LIPIcs.CSL.2015.519`, pure OA `CC-BY` on VoR p. 519; no journal extension exists; sole preprint `arXiv:1504.02627v1`, 10 Apr 2015, where theorem numbers are shifted relative to the VoR: Conjecture 1 p. 17 = VoR Conjecture 15 p. 532, Lemma 1 = Lemma 14, Theorem 5 = Theorem 8, Theorem 7(1) = Theorem 11(1), Theorem 8(1) = Theorem 12(1), Theorem 3(2) = Theorem 6(2)).

## Verbatim Open Problem Statements (*CSL 2015* VoR)

1. Section 7, **Conjecture 15** (p. 532; `arXiv:1504.02627v1` Conjecture 1, p. 17):
   > "If Player $I$ wins $\Gamma(\mathrm{skip}(L))$, then she has an i.o.-uniform winning strategy for $\Gamma(\mathrm{skip}(L))$."
   > "Note that we do not impose any requirements on $L$. If the conjecture is true, then Theorem 8 is also true for i.o.t. strategies."
2. Section 8 (*Conclusion*, p. 532):
   > "does access to both player's previous moves, but not to the delay function under consideration, suffice to implement an omnipotent strategy? To answer this question, we currently work on resolving Conjecture 15."
3. Section 5 (p. 529, after Corollary 9):
   > "It is open whether these results hold for i.o.t. strategies as well. This is related to the strictness of the strategy hierarchy mentioned earlier: is there a winning condition $L$ such that Player $I$ has an omnipotent h.t. strategy for $L$, but no omnipotent i.o.t. strategy?"
4. Section 8 (*Conclusion*, p. 532, i.o.t. part):
   > "can one decide if Player $I$ has an omnipotent o.t. (l.c., i.o.t.) strategy for a given $\omega$-regular winning condition?"

## Our Settlement (Complete, Self-Contained Proof — **YES**)

See [PROOF.md](PROOF.md) and [verify.py](verify.py).

- **Theorem 1 (Proof of Conjecture 15 for arbitrary $L$):** **TRUE**, with **no** Borel, regularity, determinacy, or Choice assumptions on $L \subseteq (\Sigma_I \times \Sigma_O)^\omega$. Given any winning strategy $\tau : (\Sigma_O \cup \{\square\})^* \to \Sigma_I$ for Player $I$ in $\Gamma(\mathrm{skip}(L))$, define $S(u, v) = \{ y \in (\Sigma_O \cup \{\square\})^{|u|} \mid h(y) = v \text{ and } \forall k < |u|,\, \tau(y[0..k-1]) = u(k) \}$, let $y^*(u, v) \in S(u, v)$ minimize the tuple of non-skip positions $(p_0(y), \dots, p_{|v|-1}(y))$ lexicographically, and set $\sigma(x) := \tau(y^*(u_x, h(x)))$. Then $\sigma$ is i.o.-uniform, $S(u_x, h(x)) \neq \emptyset$ inductively via $y^*(u_x, h(x)) \cdot c \in S(u_{xc}, h(xc))$, and along every play with infinite $h(\beta') = \beta$, induction on $j$ proves $p_j(y_n)$ stabilizes to $P_j$ (strictly increasing), yielding $y_\infty \in (\Sigma_O \cup \{\square\})^\omega$ with $h(y_\infty) = \beta$ and $\binom{\alpha}{y_\infty}$ consistent with $\tau$, hence $\binom{\alpha}{\beta} \notin L$.
- **Corollary 1 (Complete collapse of `i.o.t.` and `h.t.`):** For **arbitrary** $L \subseteq (\Sigma_I \times \Sigma_O)^\omega$, Player $I$ has an omnipotent i.o.t. strategy iff she has an omnipotent h.t. strategy iff she wins $\Gamma(\mathrm{skip}(L))$. Hence **Theorem 8** (§5, p. 528) and **Corollary 9** (§5, p. 529) hold verbatim for i.o.t. strategies (for all Borel $L$, and more generally whenever $\Gamma(\mathrm{skip}(L))$ is determined), and access to both players' previous moves (without the delay function) always suffices.
- **Corollary 2 (Decidability & complexity of omnipotent i.o.t. strategies):** By Corollary 1 together with **Theorem 11(1)** and **Theorem 12(1)** (§6, p. 530):
  - Given a deterministic parity automaton $\mathcal{A}$, deciding whether Player $I$ has an omnipotent i.o.t. strategy for $L(\mathcal{A})$ is **$\mathsf{EXPTIME}$-complete** (settling the `i.o.t.` case of §8, p. 532).
  - Given a deterministic $\omega$-pushdown automaton $\mathcal{A}$, the same problem is **undecidable**.

## What Is Not Established

- Does not settle decidability of omnipotent **o.t.** or **l.c.** strategies for $\omega$-regular winning conditions (§8, p. 532).
- Does not settle decidability of omnipotent input-tracking strategies for Player $O$ (§8, p. 532).
- Does not settle finite representability of omnipotent strategies for Player $I$ for $\omega$-regular winning conditions (§8, p. 532; the `y^*(u, v)` construction tracks arbitrary finite histories).

## Gate 1 Novelty Receipt (`2026-12-23T14:44:00Z`)

- Local: `ls targets/*1504.02627* targets/*klein*` → none; `grep -F "1504.02627" INDEX.md RESULTS.md` → none.
- `tools/isitsolved_watch.py query --no-fail 1504.02627 Klein` → `counts={}`.
- `tools/novelty_grep.py 1504.02627 Klein Zimmermann "delay games" "omnipotent"` → `0` relevant hits (unrelated physics/math Klein/Zimmermann mentions only).
- Author follow-up on arXiv (`au:Zimmermann AND all:delay`, 24 results): checked all 14 Martin Zimmermann / Felix Klein / Sarah Winter delay-game papers through `2502.18972v1` (`1602.05045v2`, `1704.08887v5`, `1709.03539v1`, `2010.11706v2`, `2203.03404v2`, `2305.19985v8`, `2310.01010v1`, `2404.18282v4`, `2502.18972v1`) — none addresses Conjecture 15 or `i.o.t.` = `h.t.`.
- DataCite (`1504.02627`): `0` hits.
- Web search (`search_web`): checked `"10.4230/LIPIcs.CSL.2015.519"`, `"delay games" "i.o.t." "h.t."`, `"i.o.-uniform" "Gamma" "skip"`, `"What are Strategies in Delay Games" "conjecture"`, `"Klein" "Zimmermann" "i.o.t." "h.t." "conjecture"` — no resolution found.
- Gaps (for Gate 2 — see [notes/novelty-gate2-watch-2.md](notes/novelty-gate2-watch-2.md)): Gate 2 **PASS** (`2026-12-23`, `watch-2` excluded from G3); LIPIcs *CSL 2015* VoR PDF confirms **Conjecture 15** (§7, p. 532) verbatim open; remaining residuals are 2 blank `OCv2` citers (2019/2025), DataCite timeout, `Crossref` 404, `OA`/`S2` 429, `DBLP` PoW, `GH` code 401, Zimmermann habilitation / non-arXiv surveys, and `ZN` fuzzy tail.
