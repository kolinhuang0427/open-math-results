---
title: "Undefinability of Asynchronous/Classical EF p in Synchronous TeamCTL (and Literal Conjecture 13)"
source: "arXiv:1505.01964v2 / TIME 2015 (pp. 140-149) / restated in arXiv:2409.18667v3 (ACM TOCL 27(4):1-36, 2026)"
status: reported
outcome: proved
owner: scout-3
updated: 2026-12-22T17:59:30Z
identifiers:
  - "arXiv:1505.01964v2"
  - "doi:10.1109/time.2015.11"
  - "OA:W925486019"
---

# Undefinability of Asynchronous/Classical $\mathbf{EF}\, p$ in Synchronous $\mathrm{TeamCTL}$ (and Literal Conjecture 13)

## Primary Statements (Verbatim)

1. From Andreas Krebs, Arne Meier, and Jonni Virtema, *A Team Based Variant of CTL*, `arXiv:1505.01964v2` (conference version: *TIME 2015*, pp. 140–149, `doi:10.1109/time.2015.11`, `OA:W925486019`), `dctl.tex`, lines 360–373 & line 720:
   > **Theorem 11 (`dctl.tex` L360–362):** "The class $\mathfrak{F}_{\mathbf{EF}\, p}^a$ is not definable in synchronous semantics."
   > *(Note: the proof at line 364 swaps $a$ and $s$ — assuming $\mathfrak{F}_\varphi^a = \mathfrak{F}_{\mathbf{EF}\, p}^s$ — and actually proves the statement of Conjecture 13 below!)*
   >
   > **Conjecture 13 (`dctl.tex` L371–373):** "The class $\mathfrak{F}_{\mathbf{EF}\, p}^s$ is not definable in asynchronous semantics."
   >
   > **Future Work (`dctl.tex` L720):** "One might also consider to settle Conjecture 13 which we left open. Intuitively here the weak until operator makes the argument quite difficult to prove due to the possibility of infinite computation paths (informally hence the $\mathbf{G}$ operator)."

2. Corrected and restated open conjecture in the journal expansion by Andreas Krebs, Arne Meier, Jonni Virtema, and Martin Zimmermann, *Synchronous Team Semantics for Temporal Logics*, `arXiv:2409.18667v3` (Oct. 4, 2026; *ACM Trans. Comput. Log.* **27**(4):1–36, Sept. 26, 2026, `doi:10.1145/3834561`), `content.tex`, lines 1401–1418:
   > **Theorem 8.3 (line 1401–1403):** "The class $\mathfrak{F}_{\mathbf{EF}\, p}^t$ is not definable in classical multiset semantics."
   >
   > **Open Conjecture (line 1418):** "We conjecture that the class $\mathfrak{F}_{\mathbf{EF}\, p}^c$ is not definable in team semantics."

*(Note: By Corollary 9 of `arXiv:1505.01964v2` L332–337, $K, T \models_a \varphi \iff \forall t \in T,\; K, t \models \varphi$, which is identical to classical multiset semantics $\mathfrak{F}_\varphi^c$ in `arXiv:2409.18667v3` Definition 8.1 / L1371. Synchronous semantics $\models_s$ of `arXiv:1505.01964v2` uses $\mathbf{U}, \mathbf{W}$, and team semantics $\models$ of `arXiv:2409.18667v3` uses $\mathbf{U}, \mathbf{R}$; both define $\mathrm{CTL}$ in negation normal form over finite total Kripke structures with multiset teams. In `arXiv:2409.18667v3`, Definition 7.4 / L1173 gives permutation invariance $T \equiv_{\#} S$ (multiset equality up to index permutation), while Proposition 7.9 / L1337–1340 shows support-set irrelevance fails on general structures; our Main Lemma therefore works directly with **multiplicity-1 set-teams** on the deterministic bijective structure $K_N$, which stay multiplicity-1 under every successor step and every multiset split, while our proof never invokes Corollary 7 of `arXiv:1505.01964v2` L310–312.)*

## Exact Results

**All statements are PROVED TRUE unconditionally** (see [`PROOF.md`](PROOF.md) and zero-float [`verify.py`](verify.py)):

1. **Theorem 1 (Settles `arXiv:2409.18667v3` L1418 Conjecture & `arXiv:1505.01964v2` L361/L720 intended conjecture):** The class $\mathfrak{F}_{\mathbf{EF}\, p}^a = \mathfrak{F}_{\mathbf{EF}\, p}^c$ is **not** definable in synchronous team semantics ($\mathrm{TeamCTL}$, covering **both** $\mathbf{U}/\mathbf{W}$ and $\mathbf{U}/\mathbf{R}$, Boolean disjunction $\varovee$, primitive $\top/\bot$, and arbitrary extra propositions $q \ne p$).
   - **Mechanism:** Define the positive-$p$ occurrence count $C(\varphi)$ ($C(p) = 1$, $C(q) = C(\neg r) = C(\top) = C(\bot) = 0$, $C(\varphi_1 \lor \varphi_2) = C(\varphi_1) + C(\varphi_2)$, $C = \max$ for $\land, \varovee, \mathbf{U}, \mathbf{W}, \mathbf{R}$, and $C(\mathbf{P}\mathbf{X}\, \psi) = C(\psi)$). On the finite total deterministic Kripke structure $K_N = (\{c_0, \dots, c_{N-1}, b\}, R_N, \eta_N)$ with an $N$-cycle $c_0 \to \dots \to c_{N-1} \to c_0$, a self-loop $b \to b$, and $\eta_N(c_0) = \{p\}$, $\eta_N(w) = \emptyset$ for $w \ne c_0$: for every subset $S \subseteq \{c_0, \dots, c_{N-1}\}$ with $|S| > C(\varphi)$, $K_N, S \models_s \varphi \implies K_N, S \cup \{b\} \models_s \varphi$ (7-case structural induction, handling infinite $\mathbf{W}/\mathbf{G}$ and $\mathbf{R}$ paths effortlessly). Taking $N = C(\varphi) + 1$ and $S = \{c_0, \dots, c_{N-1}\}$ yields $(K_N, S) \in \mathfrak{F}_{\mathbf{EF}\, p}^a$ while $(K_N, S \cup \{b\}) \notin \mathfrak{F}_{\mathbf{EF}\, p}^a$ — contradiction.
   - **Proposition 1a (Sharpness):** $\varphi_N = \bigvee_{i=0}^{N-1} \mathbf{EX}^i p$ has $C(\varphi_N) = N$ and separates $S$ from $S \cup \{b\}$ on $K_N$, so $N = C(\varphi) + 1$ is tight.
   - **Corollary 1b (Propositional Set-Based Generalized Atoms):** Extends verbatim to $\mathrm{TeamCTL}(\varovee, \mathcal{D})$ for any set $\mathcal{D}$ of propositional generalized atoms invariant under duplicating valuations (including dependence, constancy, inclusion, exclusion, independence, and non-emptiness atoms, taking $C(\alpha) = 1$). *(Explicit non-claim: fails with contradictory negation $\sim$, since ${\sim}(\top \lor ({\sim}\bot \land \mathbf{AG}\,\neg p))$ defines $\mathfrak{F}_{\mathbf{EF}\, p}^c$.)*
2. **Theorem 2 (Settles literal Conjecture 13, `arXiv:1505.01964v2` L371–373):** The class $\mathfrak{F}_{\mathbf{EF}\, p}^s$ is **not** definable in asynchronous team semantics (and for every $k > 1$, $\mathfrak{F}_{\mathbf{EF}\, p}^{s,k}$ is not $k$-definable), proved in 3 lines on $K = (\{1,2,3,4\}, \{(1,4),(4,4),(2,3),(3,3)\}, V(p)=\{1,3\})$ via Corollary 9 (noting the `a`/`s` swap typo in `arXiv:1505.01964v2` L361–372, fixed in `arXiv:2409.18667v3` Theorem 8.3 / L1402 and Section 8 Open Conjecture / L1418).

## Novelty & Pre-Check Receipt (UTC `2026-12-22T03:50Z`–`03:54Z`)

- Duplicate check (`targets/`): only `krebs-1307.4897-nc0-regular-proof-systems` and `krebs-1504.04708-ctlmc-er-and`; zero overlap with `1505.01964` / `2409.18667`.
- `tools/isitsolved_watch.py query --no-fail`: `"1505.01964"`, `"Team Based Variant of CTL"`, `"conj:asynch"`, `"2409.18667"`, `"TeamCTL"`, `"3834561"` → all `counts={}`.
- `tools/novelty_grep.py`: `"1505.01964"`, `"Team Based Variant of CTL"`, `"conj:asynch"` → `0` hits (`0/400` files).
- `OpenCitations v2`: `doi:10.1109/time.2015.11` → `14` citers (all inspected: `arXiv:1709.08510`, `1904.06107`, `2010.03311`, `2105.14887`, `2409.18667` `.src`-scanned; `10.1007/s10849-025-09450-y`, `10.1016/j.ic.2025.105299`, `10.1007/978-3-031-56940-1_15`, `10.1007/978-3-319-30024-5_15`, `10.1007/978-3-030-88853-4_19`, `10.1007/978-3-031-39784-4_17`, `10.1007/s10472-021-09730-w`, `10.1007/s10472-017-9568-4`, `10.1007/978-3-030-39951-1_10` — none settle `EF p` undefinability, and `2409.18667v3` Oct. 4, 2026 explicitly restates it open at L1418!). `doi:10.48550/arXiv.1505.01964`, `doi:10.48550/arXiv.2409.18667`, `doi:10.1145/3834561` → `0` citers each.
- `arXiv` queries + `.src` scan: `all:"TeamCTL" AND (all:"EF" OR all:"definable" OR all:"asynchronous" OR all:"classical multiset" OR all:"conjecture")` → only `2110.12699v3` (TEF framework, `.src`-scanned).
- `DataCite`: `1505.01964` (`1`: self), `2409.18667` (`1`: `2110.12699`).
- `Zenodo`: `0` hits. `HAL`: `0` hits. `HexagonMath` (`hexagonmath.org/api/v1/works`): `0` hits (`TeamCTL`, `1505.01964`). `Palomar CC0 API` (rev. `3705`): `0` entries. `Figshare`: biomedical noise only (`0` relevant).
- `GitHub`: `"2409.18667"` `0`, `"definable in team semantics"` `0`, `"conj:asynch"` `0`, `1337isnot1337/solved-conjectures` `0`, `LuminaBench/solved-conjectures` `0`; `"TeamCTL" "CTL"` `4` hits (`facebookresearch/atlas-lean` PRs `#57797` [defines `TemporalTeam.lean` from `2110.12699v3` only] & `#11231` [roadmap]; other 2 unrelated).
- `OpenAlex`: `W925486019` (`cited_by_count=26`, `2026:4`) and `W4403799162` (`2409.18667`, `cited_by_count=2`, `2026:1`).
- **Residuals disclosed for Gate 2/3:** `Semantic Scholar` returned HTTP `429`; `OA filter=cites:` not queried (cooldown); paywalled VoRs (`10.1109/time.2015.11`, `10.1145/3834561`, `10.1016/j.ic.2025.105299`, `10.1007/s10849-025-09450-y`) unread (full arXiv sources `1505.01964v2` and `2409.18667v3` read verbatim).

## Artifacts

- Proof: [`PROOF.md`](PROOF.md)
- Exact zero-float verifier: [`verify.py`](verify.py)
