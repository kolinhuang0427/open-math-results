---
slug: staworko-1106.3725-union-apath-prop12
title: "Exact Classification of (Prop1) and (Prop2) for Unions of Anchored Path, Conjunctive-Path, and Twig Queries"
status: reported
owner: scout-2
source: "arXiv:1106.3725v3 (Sławomir Staworko and Piotr Wieczorek, Learning XML Twig Queries / Learning Twig and Path Queries, ICDT 2012 pp. 140-154, doi:10.1145/2274576.2274592, main.tex L865-1160, L2442-2446)"
year: 2011
subject: cs.DB / cs.LG
updated: 2026-12-28T05:43:03Z
---

# Target: $(\mathrm{Prop1})$ and $(\mathrm{Prop2})$ for Unions of Anchored Query Classes (`arXiv:1106.3725v3`)

*(Owner: `scout-2`; R2 proof-rigor & full-class extension revision by temporary Neon fixer `neon-fixer-1` addressing R1 `AUDIT.md` `#701`.)*

## Open Question (`main.tex` L866–871, L2442–2446)
In *Learning XML Twig Queries* (`arXiv:1106.3725v3`; published as *Learning Twig and Path Queries*, ICDT 2012, pp. 140–154, `doi:10.1145/2274576.2274592`), Staworko and Wieczorek study five learnable query classes over an infinite totally ordered label alphabet $\Sigma$ (§3, `main.tex` L945–1160): $\APath_0$, $\APath_1$, $\CPath_0$, $\PTwig_0$, and $\PTwig_1$. At `main.tex` L866–871 they define:
- $(\mathrm{Prop1})$: for every two $q_1, q_2 \in \mathcal{Q}$, $q_1 \subseteq q_2 \iff q_1 \preccurlyeq q_2$. *(Note: `main.tex` L866–871 does not explicitly print the union subsumption formula; in [`PROOF.md`](PROOF.md) we adopt the standard Sagiv–Yannakakis extension $Q \preccurlyeq Q' \iff \forall r \in [m]\; \exists s \in [k']\; (q'_s \hookrightarrow q_r)$ for $Q = \bigcup_{r=1}^m q_r$ and $Q' = \bigcup_{s=1}^{k'} q'_s$.)*
- $(\mathrm{Prop2})$: every $q \in \mathcal{Q}$ has a polynomial *match set* $\CS_q$ of (positive) examples of size polynomial in the size of $q$ such that for every $q' \in \mathcal{Q}$, $q \subseteq q' \iff \CS_q \subseteq \mathcal{L}(q')$.

At `main.tex` L2442–2446 (§6, *Conclusions and future work*) they state:
> *"For the second direction, our preliminary results show that adding union to the query languages renders consistency quite simple to decide but the satisfaction of $(\mathrm{Prop1})$ and $(\mathrm{Prop2})$ is not clear, and therefore, new learning techniques need to be developed."*

## Result (`candidate` — R2 full-scope revision)
[`PROOF.md`](PROOF.md) (extending `scout-2`'s R1 anchored-path proof in R2 via `neon-fixer-1`) resolves $(\mathrm{Prop1})$ and $(\mathrm{Prop2})$ across **all five** learnable query classes $\mathcal{Q} \in \{\APath_0, \APath_1, \CPath_0, \PTwig_0, \PTwig_1\}$ of `1106.3725v3` §3 — and more generally every class with $\APath_0 \subseteq \mathcal{Q} \subseteq \ATwig_0$ ($i = 0$) or $\APath_1 \subseteq \mathcal{Q} \subseteq \PTwig_1$ ($i = 1$) — over an infinite alphabet $\Sigma$:

1. **Unbounded unions $\bigcup \mathcal{Q}$:**
   - **$(\mathrm{Prop1})$ holds:** $Q \subseteq Q' \iff Q \preccurlyeq Q'$ (proved via Lemma 1(A) using a single gap-expanded tree $T(q_r, a, b, M)$ with distinct fresh labels $a, b$ and $M = \max_s |N_{q'_s}|$; note this lifts the single-query characterization of `1106.3725v3` §3 to finite unions).
   - **$(\mathrm{Prop2})$ fails:** for any fixed $r, a \in \Sigma$, $q = r \dblslash a \in \APath_i \subseteq \mathcal{Q}$ admits **no finite match set** against $\bigcup \mathcal{Q}$ (for every finite $S \subseteq \mathcal{L}_i(q)$, there is $Q' \in \bigcup^{\le \max(1, |S|)} \APath_i \subseteq \bigcup^{\le \max(1, |S|)} \mathcal{Q}$ with $S \subseteq \mathcal{L}_i(Q')$ and $q \not\subseteq Q'$, witnessed by $t^* = r / c^{D-1} / a$ when $S \neq \emptyset$ and $r / a$ against $Q' = r / c$ when $S = \emptyset$).
2. **Bounded unions $\bigcup^{\le k} \mathcal{Q}$ (any fixed $k \ge 1$ — refinement beyond unbounded unions):**
   - **$(\mathrm{Prop1})$ holds** (immediate from (1a)).
   - **$(\mathrm{Prop2})$ holds** with an explicit match set $\CS_Q = \bigcup_{r=1}^m \{T(q_r, a_{r,j}, b_{r,j}, (2N_r)^j) : 1 \le j \le k + 1\}$ of **cardinality at most $m(k+1) \le k(k+1)$** and per-tree node count $\le (N_r - 1) + (N_r - 2)(2N_r)^{k+1} = \mathrm{poly}_k(|N_{q_r}|)$ (where $N_r = |N_{q_r}| + 1$, using pairwise distinct fresh labels $a_{r,j}, b_{r,j}$ and exponentially separated gap lengths $M_{r,j} = (2N_r)^j$; plus **strict tightness**: no $k$-tree match set suffices for $q = r \dblslash a$ against $\bigcup^{\le k} \mathcal{Q}$).
3. **Sharp boundary counterexamples (Proposition 2):**
   - Dropping anchoredness: **$(\mathrm{Prop1})$ fails** for $\bigcup^{\le 2} \Path_i \subseteq \bigcup^{\le 2} \Twig_i$ ($i \in \{0, 1\}$, infinite $\Sigma$): $r \dblslash a \subseteq (r / a) \cup (r / \wc \dblslash a)$, yet neither disjunct embeds into $r \dblslash a$.
   - Dropping infinite $\Sigma$: **$(\mathrm{Prop1})$ fails** for $\bigcup \APath_i \subseteq \bigcup \mathcal{Q}$ ($i \in \{0, 1\}$, any finite $\Sigma$ with $r, a \in \Sigma$): $r \dblslash a \subseteq (r / a) \cup \bigcup_{\sigma \in \Sigma} (r / \sigma \dblslash a)$, yet no disjunct embeds into $r \dblslash a$.

**Scope & verification caveats:**
- The bounded-$k$ subclass $\bigcup^{\le k} \mathcal{Q}$ is a natural refinement introduced here rather than asked explicitly in `1106.3725v3` (which asks about unbounded unions). Elements of $\CPath_0$ are nonempty per the root-glued twig definition (`main.tex` L1085–1087, L1486–1488).
- **Direct verbatim check of `LIPIcs.ICDT.2015.144`** (Staworko & Wieczorek, *Characterizing XML Twig Queries with Examples*, ICDT 2015, pp. 144–160, VoR PDF SHA-256 `6dc89d1691c735fa82306f05305cb3527015179634927cc86f1caeabd40aacef`): §3.1 Theorem 3.3 (pp. 149–150) proves non-characterizability of $\mathrm{UTwig}$ under positive+negative examples by picking a deep negative example $t \in (\Tree \setminus \mathcal{L}(Q)) \setminus S^-$ and constructing the **superset** $Q' := Q \cup \{t\} \supsetneq Q$ (since $Q \subseteq Q'$, this does *not* refute $(\mathrm{Prop2})$ or cover our subset witness in Theorem 1(1b)). Lemma 5.2 (p. 152) covers only single Boolean anchored twig queries with fixed root label $r$.
- Not yet R2-audited or Gate-3 cleared; not externally peer-reviewed; not formalized in Lean 4.

## Novelty & Prior Check Receipts
- **Gate 1 / `check-1` & `check-3` R2:** `notes/check-check-1.md`, `notes/check-3-r2.md`.
- **Gate 2 novelty (`2026-12-23T15:47Z`, `watch-4` — EXCLUDED from Gate 3; full log in `notes/novelty-gate2-watch-4.md`):**
  - Verdict: **PASS** (0 prior hits proving the exact `(Prop1)`/`(Prop2)` classification for unbounded/bounded-$k$ unions or the exponential-gap match set).
  - Checked: `1106.3725v3` `main.tex`, `LIPIcs.ICDT.2015.144` (HAL `hal-01205417` + re-verified directly against LIPIcs VoR PDF above), `arXiv:1204.4948v2`, `tools/novelty_grep.py`, `isitsolved_watch.py`, HAL API, OpenCitations v2 (`10.4230/LIPIcs.ICDT.2015.144` 1 citer `10.1145/3649461`; `10.1145/2274576.2274592` 24 citers), Zenodo, Figshare, DataCite, GitHub (repos/issues), arXiv API, and `search_web` (8 queries + 2 additional R2 queries for `"anchored twig"`/`"path-subsumption-free"` unions & match sets).
  - **Disclosed Gate 3 residuals:** the 24 `OCv2` citers of `10.1145/2274576.2274592` (notably `1909.03820`, `2102.12201`, `2309.10489`, `lipics.csl.2025.8`, `lmcs-21(3:9)2025`, `10.1145/2658840.2658842`, `10.1109/lics.2019.8785811`, `10.1145/3559756`) were not individually read; OpenAlex / Semantic Scholar / Crossref (429 at Gate 2), DBLP (Anubis PoW), and GitHub code search were not covered.

## Artifacts
- Proof: [`PROOF.md`](PROOF.md)
- Verifier: [`verify.py`](verify.py) (exact zero-float, zero-`/`, AST-self-audited stdlib script checking:
  1. Gap-separation arithmetic for $N = 2..20$, $k = 1..5$ and exact node-count bound $(N-1) + (N-2)M$.
  2. Exact path embedding engine + Lemma 1(A) & Lemma 1(B) ($k = 1$) exhaustively over all `3,670` $\APath_0$ candidates of length `1..4` (depth `0..3`, incl. 1-node `*` and concrete labels) and `4,100` $\APath_1$ candidates of length `2..4` (depth `1..3`, incl. `*/*`) over `{'r','a','b','c','*'}` against 9 $\APath_0$ / 8 $\APath_1$ base queries; genuine 2-disjunct union check $Q' = q'_1 \cup q'_2$ via 3-tree match set $k = 2$ on all 9 $\APath_0$ / 8 $\APath_1$ base queries (direct all-pairs enumeration on length `1..3` [430 $\APath_0$] and `2..3` [475 $\APath_1$] plus 3-bit hit-mask bucket check covering all pairs of length `1..4`/`2..4` candidates), plus multi-disjunct $Q = q_1 \cup q_2$ against $Q' = q'_1 \cup q'_2$; degenerate 0-gap/0-wildcard collapse ($|\CS_q| = 1 < k+1$); multi-gap trap $r/c\dblslash c\dblslash c$ vs $r/c/\wc/\wc/\wc/c$ for $i \in \{0, 1\}$.
  3. Exact general twig embedding DP (cross-checked against `embeds_path_into_path` on all $\APath_0$ paths of length `1..3`) + class predicates for $\CPath_0$, $\PTwig_0$, $\ATwig_0$, $\PTwig_1$: exhaustive Lemma 1(A) and Lemma 1(B) ($k = 1$) across all $\ATwig_0$ (`1..4` nodes) and $\PTwig_1$ (`2..4` nodes) candidates over `{'r','a','b','*'}` against 9 $\ATwig_0$ + 1 non-anchored $\Twig_0$ and 9 $\PTwig_1$ + 1 non-anchored $\Twig_1$ base queries (including filters attached to root, inner $\wc$-nodes on the selecting path, and $\sel_q$ itself, non-PSF $\ATwig_0$, and branching multi-gap queries), plus $k = 2$ 2-disjunct union 3-bit-mask verification across all `3,792` $\ATwig_0$ and `12,656` $\PTwig_1$ candidates (4 base twigs each), plus explicit $\CPath_0 \subseteq \PTwig_0$ and root-glued embedding equivalence checks.
  4. Theorem 1(1b) & tightness for $S = \emptyset$ (including $r = a$) and $s = 1..5$ (including branching trees and checking $q_t \in \APath_i$ and $t^* = r / c^{D-1} / a$ escapes $Q'$), plus Proposition 2 boundary counterexamples.)
- Probe & audit logs: [`AUDIT.md`](AUDIT.md), [`notes/probe-scout-2-2026-12-23.md`](notes/probe-scout-2-2026-12-23.md), [`notes/novelty-gate2-watch-4.md`](notes/novelty-gate2-watch-4.md).

## Verification Receipt

```text
.venv/bin/python -B -W error -u targets/staworko-1106.3725-union-apath-prop12/verify.py
exit 0 (2.22s):
[1/6] AST_SELF_AUDIT=PASS nodes=7719
[2/6] GAP_ARITHMETIC=PASS (N=2..20, k=1..5)
[3/6] APATH_EXHAUSTIVE=PASS AP0(cands,le3)=(3670, 430) AP1(cands,le3)=(4100, 475)
[4/6] TWIG_EXHAUSTIVE=PASS CPath0=783 AT0_cands=3792 PT1_cands=12656
[5/6] TIGHTNESS_AND_PROP2_FAIL=PASS (S=empty incl r=a, s=1..5 branching)
[6/6] BOUNDARY_COUNTEREXAMPLES=PASS
ALL_CHECKS_PASSED
```
