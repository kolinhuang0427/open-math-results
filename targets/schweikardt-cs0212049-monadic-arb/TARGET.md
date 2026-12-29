---
source: arXiv:cs/0212049v1 (L3312-3314; Information and Computation 205(3):311-379, Mar 2007)
status: reported
reported_utc: 2026-12-29T07:33:00Z
owner: scout-1
updated: 2026-12-22T23:12:00Z
identifiers:
  arxiv: cs/0212049v1
  doi_journal: 10.1016/j.ic.2006.10.002
  s2: ARXIV:cs/0212049
---

# Disproof of the Arbitrary-Structures Extension of `Theorem collapse_Monadic_UU`

## Primary Source & Exact Open Problem

- **Paper:** Nicole Schweikardt, *An Ehrenfeucht–Fraïssé game approach to collapse results in database theory*, `arXiv:cs/0212049v1`, *Information and Computation* 205(3):311–379, March 2007 (`doi:10.1016/j.ic.2006.10.002`). **24.0 years** since arXiv posting (`2002-12-20`); **19.8 years** since journal publication (`2007-03`).
- **Verbatim Open Problem Statement (`cs_0212049.src`, `L3312–3314`):**
  > "It remains open whether Theorem~\ref{theorem:collapse_Monadic_UU} is still valid when replacing ``\emph{$\ZZ$-embeddable} structures'' with ``\emph{arbitrary} structures''."
- **Verbatim Target Theorem (`L2666–2672`):**
  > "Let $\struc{\UU,<}$ be a linearly ordered {infinite} structure, and let $\Mon$ be the class of all {monadic} predicates on $\UU$.
  > The duplicator can translate strategies for the $\FOKleiner$-game into strategies for the $\FO(<,\allowbreak \Mon)$-game on $\ZZ$-embeddable structures over $\UU$."

## Exact Definitions from the Paper

- **`<`-isomorphy & `<`-genericity (`Definition~\ref{definition:kleiner-generic}`, `L1247–1269`):** two $\langle \mathbf{U}, \tau \rangle$-structures $\mathcal{A}, \mathcal{B}$ are `$<$-isomorphic` iff $\langle \overline{\mathrm{adom}(\mathcal{A})}, <, \tau^{\mathcal{A}}, \overline{\mathrm{adom}(\mathcal{A})} \setminus \mathbf{U} \rangle \cong \langle \overline{\mathrm{adom}(\mathcal{B})}, <, \tau^{\mathcal{B}}, \overline{\mathrm{adom}(\mathcal{B})} \setminus \mathbf{U} \rangle$ (where $\overline{\,\cdot\,}$ denotes the Dedekind completion). A Boolean query $Q$ is `$<$-generic` on $\mathcal{C}$ if $Q(\mathcal{A}) = Q(\mathcal{B})$ for all $<$-isomorphic $\mathcal{A}, \mathcal{B} \in \mathcal{C}$.
- **`<`-preserving mapping (`Definition~\ref{definition:KleinerPreserving}`, `L1283–1294`):** $\alpha : U \to \mathbf{V}$ ($U \subseteq \mathbf{U}$, $V = \alpha(U)$) is `$<$-preserving` iff it extends to an isomorphism $\langle \overline{U}, <, \overline{U} \setminus \mathbf{U} \rangle \cong \langle \overline{V}, <, \overline{V} \setminus \mathbf{V} \rangle$. In particular, $\alpha$ is strictly order-preserving ($u < u' \implies \alpha(u) < \alpha(u')$).
- **Translating strategies (`Definition~\ref{definition:TranslatingStrategies}`, `L2051–2095`):** Duplicator can translate strategies for the $\mathrm{FO}_{\mathrm{adom}}(<)$-game into strategies for the $\mathrm{FO}(<, \mathcal{N})$-game on $\mathcal{C}$ over $\mathbf{U}$ iff for every finite $\mathcal{N}' \subseteq \mathcal{N}$, every finite signature $\tau$, and every $k \in \mathbb{N}$, there exists $r(k) \in \mathbb{N}$ such that for all $\mathcal{A}, \mathcal{B} \in \mathcal{C}$:
  $$\langle \mathrm{adom}(\mathcal{A}), <, \tau^{\mathcal{A}} \rangle \equiv_{r(k)} \langle \mathrm{adom}(\mathcal{B}), <, \tau^{\mathcal{B}} \rangle \implies \exists \text{ $<$-preserving } \alpha, \beta \text{ s.t. } \langle \mathbf{U}, <, \mathcal{N}', \alpha(\tau^{\mathcal{A}}) \rangle \equiv_k \langle \mathbf{U}, <, \mathcal{N}', \beta(\tau^{\mathcal{B}}) \rangle.$$
- **Equivalence with natural generic collapse (`Theorem~\ref{theorem:EF-Collapse}`, `L2102–2118`):** the above strategy-translation property holds iff $\mathrm{OrderGen}\,\mathrm{FO}(<, \mathcal{N}) = \mathrm{FO}_{\mathrm{adom}}(<)$ on $\mathcal{C}$ over $\mathbf{U}$.

## Resolution Summary

**ANSWER: NO.**
`Theorem~\ref{theorem:collapse_Monadic_UU}` is **FALSE** when replacing `$\mathbb{Z}$-embeddable structures` with `arbitrary structures` (and equivalently, by `Theorem~\ref{theorem:EF-Collapse}`, $\mathrm{OrderGen}\,\mathrm{FO}(<, \mathrm{Mon}) \neq \mathrm{FO}_{\mathrm{adom}}(<)$ on $\mathcal{C}_{\mathrm{arb}}$).

In fact, the counterexample requires **no monadic predicates at all** ($\mathrm{Mon}' = \emptyset$), a **single unary relation symbol** $\tau = \{R\}$, the standard Dedekind-complete universe $\mathbf{U} = (\mathbb{R}, <)$, and **$k = 3$ rounds**:
- $\mathcal{A}$: $R^{\mathcal{A}} = \mathrm{adom}(\mathcal{A}) := \mathbb{Z} \subseteq \mathbb{R}$ (order type $\mathbb{Z}$).
- $\mathcal{B}$: $R^{\mathcal{B}} = \mathrm{adom}(\mathcal{B}) := \mathbb{Z}_{\le -1} \cup \{-1/n : n \ge 2\} \cup \{1 + 1/n : n \ge 2\} \cup \mathbb{Z}_{\ge 2} \subseteq \mathbb{R}$ (order type $\mathbb{Z} + \mathbb{Z}$).

1. **Duplicator wins $\mathrm{FO}_{\mathrm{adom}}(<)$ for *every* $r \in \mathbb{N}$:** both $(\mathbb{Z}, <, \mathbb{Z})$ and $(\mathbb{Z} + \mathbb{Z}, <, \mathbb{Z} + \mathbb{Z})$ are discrete linear orders without endpoints, so $\langle \mathrm{adom}(\mathcal{A}), <, R^{\mathcal{A}} \rangle \equiv_r \langle \mathrm{adom}(\mathcal{B}), <, R^{\mathcal{B}} \rangle$ for every $r \in \mathbb{N}$ (explicit $2^m$-threshold strategy).
2. **Spoiler wins the $3$-round $\mathrm{FO}(<)$-game for *every* pair of strictly increasing maps $\alpha : \mathrm{adom}(\mathcal{A}) \to \mathbb{R}$ and $\beta : \mathrm{adom}(\mathcal{B}) \to \mathbb{R}$:** the quantifier-rank-$3$ sentence
   $$\varphi := \exists x \Bigl(\neg R(x) \land (\exists a\,(R(a)\land a < x)) \land (\exists b\,(R(b)\land x < b)) \land \forall a\bigl((R(a)\land a < x)\to\exists a'(R(a')\land a < a' < x)\bigr) \land \forall b\bigl((R(b)\land x < b)\to\exists b'(R(b')\land x < b' < b)\bigr)\Bigr)$$
   (expressing *"there is an interior Dedekind gap of $R$ realized in $\mathbb{R}$"*) is **strictly $<$-generic** under `Definition~\ref{definition:kleiner-generic}` (`L1247–1269`), is **true** on $(\mathbb{R}, <, \beta(R^{\mathcal{B}}))$ (witnessed by $x := \sup_{\mathbb{R}} \beta(C_1) \in \mathbb{R}$), and is **false** on $(\mathbb{R}, <, \alpha(R^{\mathcal{A}}))$ (every nonempty bounded-above subset of $\alpha(\mathbb{Z})$ containing some element below an upper bound $\alpha(M)$ has a maximum!).

*(Honest scope remark: this also shows `OrderGen FO(<, Mon) = FO_adom(<)` fails on $\mathcal{C}_{\mathrm{arb}}$ over $(\mathbb{R}, <)$. It does **not** settle the distinct open question at `L8631–8633` asking whether `OrderGen FO(<, Mon) = OrderGen FO(<)` on $\mathcal{C}_{\mathrm{arb}}$, since $\varphi$ already lies in $\mathrm{FO}(<)$.)*

See [PROOF.md](PROOF.md) for the complete self-contained proof (including the explicit Dedekind-completion $<$-genericity verification and both the sentence and direct 3-round EF-game refutations) and [verify.py](verify.py) for the exact-arithmetic, zero-import, zero-float verification suite.

## Gate 1 Novelty Receipt (`2026-12-22T23:11Z`)

- `targets/`: unique (`targets/schweikardt-cs0212049-monadic-arb/` created via `mkdir` at `2026-12-22T23:09:06Z`).
- `CrossRef` (`10.1016/j.ic.2006.10.002`): verified *Information and Computation* 205(3):311–379, March 2007.
- `Semantic Scholar` (`ARXIV:cs/0212049`, `7` citers, all inspected):
  1. 2025 *Regular Representations of Uniform TC0* (also 2023 preprint) — uniform $\mathrm{TC}^0$, unrelated.
  2. 2012 *Regular tree languages, cardinality predicates, and addition-invariant FO* (also 2010/2018 *Addition-Invariant FO and Regularity*) — addition-invariant FO, unrelated.
  3. 2007 *On complexity of Ehrenfeucht–Fraïssé games* — EF game complexity, unrelated.
  4. 2005 *First-order expressibility of languages with neutral letters or: The Crane Beach conjecture* — finite strings, unrelated.
- `OpenCitations v2` (`3` citers, all inspected via CrossRef): `10.1145/3750044` (*ACM TOCL* 2025, pp. 1–46, *Regular Representations of Uniform $\mathrm{TC}^0$*), `10.1109/lics.2010.16` (*LICS 2010*, pp. 273–282, *Addition-Invariant FO and Regularity*), `10.1016/j.apal.2009.07.011` (*APAL* 2009, pp. 404–415, *On complexity of Ehrenfeucht–Fraïssé games*) — all unrelated to `L3312–3314`.
- `DataCite` (`5` hits): only the original paper + 4 unrelated; `Zenodo` (`"cs/0212049"` / title): `0`; `HAL` (exact phrase): `0`; `arXiv` (`all:"Schweikardt" AND all:"monadic" AND all:"collapse"`): only `cs/0212049` itself.
- `tools/novelty_grep.py` (`"0212049"`): `0`; `tools/isitsolved_watch.py query --no-fail` (`cs/0212049`, `0212049`, `Schweikardt`, `monadic`): clear (only unrelated `IIS-C-6220`, `IIS-O-5283`, etc.).
- `search_web` (`"Schweikardt" "monadic" "arbitrary structures" "Z-embeddable" OR "collapse_Monadic"`): only the original paper; no resolution found.
