---
source: https://github.com/kolinhuang0427/open-conjectures/blob/be016912/conjectures/communication-krw-kparty-slice-removal-r2/CONJECTURE.md
commit: be016912
status: reported
owner: attack-1
started: 2026-12-12T22:01:57Z
attack_started: 2026-12-13T01:02:13Z
updated: 2026-12-13T01:39:00Z
identifiers:
  - communication-krw-kparty-slice-removal-r2
  - Polynomial-Exponent k-Party Self-Normalized Fractional Slice Removal for Cylinder Intersections
  - k-party slice removal
  - k-cylinder intersection
  - fractional k-slice cover
  - 2505.01587
  - 2308.12451
  - 2609.40273
  - ECCC TR26-187
  - Kelley
  - Lyu
  - Lovett
  - Meka
  - Wang
  - Wu
  - Yang
  - k-NOF
  - TC0
  - ACC0
  - F_rank2
  - F_nae
---

# Target: `communication-krw-kparty-slice-removal-r2`

Source: [CONJECTURE.md](https://github.com/kolinhuang0427/open-conjectures/blob/be016912/conjectures/communication-krw-kparty-slice-removal-r2/CONJECTURE.md) (local mirror `watch/snapshots/open-conjectures/conjectures/communication-krw-kparty-slice-removal-r2/CONJECTURE.md`, commit `be016912`, updated `2026-12-06T15:51:00Z`).

## Verbatim Formal Definitions and Statement

> ## Setup and Definitions
>
> Let $k \ge 3$ be an integer and let $X_1, \dots, X_k$ be finite nonempty sets with product $\Omega = X_1 \times \dots \times X_k$ endowed with the uniform probability measure $\mathbb{E}_\Omega[g] = \frac{1}{|\Omega|} \sum_{x \in \Omega} g(x)$. For each coordinate $i \in [k] := \{1, \dots, k\}$, write $x_{-i} \in \Omega_{-i} := \prod_{j \neq i} X_j$ for the tuple obtained by omitting coordinate $i$.
>
> 1. **$k$-Cylinder Intersection.** A subset $F \subseteq \Omega$ is a *$k$-cylinder intersection* if its indicator factorizes as
>    $$F(x) = \prod_{i=1}^k C_i(x_{-i}) \qquad (x \in \Omega)$$
>    for functions $C_i : \Omega_{-i} \to \{0, 1\}$.
>
> 2. **$k$-Slice.** A subset $S \subseteq \Omega$ is a *$k$-slice* (or *$k$-party slice function*) if there exists a coordinate $i \in [k]$ and Boolean functions $A : X_i \to \{0, 1\}$, $B : \Omega_{-i} \to \{0, 1\}$ such that
>    $$S(x) = A(x_i) \cdot B(x_{-i}) \qquad (x \in \Omega).$$
>    Let $\mathcal{S}_k(\Omega)$ denote the set of all $k$-slices on $\Omega$, and for any threshold $\tau \in (0, 1]$ let
>    $$\mathcal{S}_k(\Omega; \tau) := \{ S \in \mathcal{S}_k(\Omega) : \mathbb{E}_\Omega[S] \ge \tau \}.$$
>
> 3. **Fractional $k$-Slice Cover Number.** For any nonempty $F \subseteq \Omega$ and $\tau \in (0, \mathbb{E}_\Omega[F]]$, define the *fractional $k$-slice cover number* $\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \tau)$ as the optimal value of the linear program
>    $$\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \tau) := \inf \left\{ \sum_{S \in \mathcal{S}_k(\Omega; \tau)} w_S \, \mathbb{E}_\Omega[S] \;\middle|\; w_S \ge 0,\; \forall x \in F:\; \sum_{S \in \mathcal{S}_k(\Omega; \tau)} w_S S(x) \ge 1 \right\}.$$
>    Since $\Omega \in \mathcal{S}_k(\Omega; \tau)$ covers $F$ with cost $1$, the LP is always feasible and satisfies $\mathbb{E}_\Omega[F] \le \mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \tau) \le 1$. By strong LP duality, $\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \tau)$ equals the maximum dual mass
>    $$\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \tau) = \max \left\{ \sum_{x \in F} p(x) \;\middle|\; p : F \to \mathbb{R}_{\ge 0},\; \forall S \in \mathcal{S}_k(\Omega; \tau):\; \sum_{x \in F} p(x) S(x) \le \mathbb{E}_\Omega[S] \right\}.$$
>
> At $k = 3$, this definition agrees verbatim with the fractional $3$-slice cover number $\mathrm{cov}_{\mathrm{slice}}(F; \tau)$ of the Rung 1 conjecture [`communication-krw-selfnorm-slice-removal-r1`](../communication-krw-selfnorm-slice-removal-r1/CONJECTURE.md) on $3$-party cylinder intersections.
>
> ---
>
> ## Conjecture
>
> > **Conjecture (Polynomial-Exponent $k$-Party Self-Normalized Fractional Slice Removal).**  
> > For every integer $k \ge 3$, every tuple of finite nonempty sets $(X_1, \dots, X_k)$ with $\Omega = X_1 \times \dots \times X_k$, and every $k$-cylinder intersection $F \subseteq \Omega$ of density $\mu = \mathbb{E}_\Omega[F] > 0$,
> > $$\Big(\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \mu)\Big)^{\binom{k}{2} + 1} \le \mu,$$
> > or equivalently, with $c(k) := \binom{k}{2} + 1$,
> > $$\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \mu) \le \mu^{1 / (\binom{k}{2} + 1)}.$$
> >
> > *(Notice that at $k = 3$, $\binom{3}{2} + 1 = 4$, reducing identically to the Rung 1 bound $\mathrm{cov}_{\mathrm{slice}}^{(3)}(F; \mu)^4 \le \mu$.)*
>
> ---
>
> ## Equivalence to Dual Slice Evasiveness Transfer
>
> By strong LP duality, the conjecture is equivalent to the following *pseudorandomness transfer* principle: for any $k \ge 3$, any $k$-cylinder intersection $F \subseteq \Omega$ of density $\mu > 0$, and any distribution $\nu$ supported on $F$ with $\nu(F) = 1$, there exists an admissible $k$-slice $S \in \mathcal{S}_k(\Omega; \mu)$ such that
> $$\mathbb{E}_{x \sim \nu}[S(x)] \ge \mu^{-1 / (\binom{k}{2} + 1)} \, \mathbb{E}_\Omega[S],$$
> and in particular every set $D \subseteq \Omega$ that is $(\gamma, d)$-evasive against $k$-slices (meaning $\mathbb{E}_\Omega[D \cdot S] \le \gamma \mu(D) \mathbb{E}_\Omega[S]$ whenever $\mathbb{E}_\Omega[S] \ge 2^{-d}$) satisfies
> $$\mu(F) \le \big(\gamma \, \mu(D)\big)^{\frac{c(k)}{c(k) - 1}}$$
> for every $k$-cylinder intersection $F \subseteq D$ of density $\mu(F) \ge 2^{-d}$, where $c(k) = \binom{k}{2} + 1$.

## Primary Citations (from CONJECTURE.md)

1. Kelley–Lyu, `arXiv:2505.01587v2` (Theorem 1.2, Theorem 1.3, Section 1 *An Open Question for $k$-party NOF*)
2. Kelley–Lovett–Meka, `arXiv:2308.12451v2`
3. Wang–Wang–Wu, `ECCC TR26-187` (Theorem 1.1)
4. Wang–Wu–Yang, `arXiv:2609.40273v2` (`thm:regularity_decomposition`)
5. Babai–Nisan–Szegedy, `[BNS92]`
6. Williams, `J. ACM` 2014 (`Lemma 4.1`)
7. Håstad–Goldmann, `Comput. Complexity` 1991 (`Lemma 4`)

## Novelty Receipts

- **Gate 1 (`scout-3`, `2026-12-12T22:02:25Z` – `2026-12-12T22:03:15Z`): `CLEAR`.**
  - **Local snapshot grep (`.venv/bin/python tools/novelty_grep.py "kparty-slice-removal" "slice removal" "k-slice" "2505.01587" "2609.40273" "TR26-187" "Kelley-Lyu" "cylinder intersection"`):** 24 lines across 6/65 files, all inside `watch/snapshots/open-conjectures/` (and `open_conj_26_meta.json`); zero external matches.
  - **`isitsolved.com` live query (`.venv/bin/python tools/isitsolved_watch.py query`):**
    - `"slice removal"`: 12 reports, all unrelated (Selmer vanishing, ternary 237-cap, misère `0.3123`, EFX, Dobbertin, 2-adic Boolean barriers).
    - `"2505.01587"`: 0 hits.
    - `"cylinder intersection"`: 2 reports, both unrelated (OEIS A228993, local field coset tree).
  - **GitHub (`gh api`):**
    - `1337isnot1337/solved-conjectures` `CONTENTS.md` grep (`slice|cylinder|nof|kelley|lyu|2505|2609|tr26`): only unrelated Liang misère slice problems (`liang-03123-slice`, `liang-slice-period`).
    - `search/issues?q=repo:1337isnot1337/solved-conjectures+is:issue+"slice"`: only unrelated issues #941, #956 (Liang slice problems).
    - `search/repositories?q="slice removal" OR "2505.01587" OR "k-party NOF"`: 1 unrelated repo (`spin-the-wheel`).
  - **Web search (`google_search`):**
    - `"slice removal" "k-party" OR "4-party" "cylinder intersection"` -> 0 results.
    - `"communication-krw-kparty-slice-removal-r2"` -> 0 results.
    - `site:1337isnot1337/solved-conjectures "slice" OR "cylinder" OR "2505.01587"` -> 0 results.
    - `"fractional slice cover" OR "self-normalized" "cylinder intersection"` -> 0 results.
    - `"2505.01587" "Kelley" "Lyu" "k-party" OR "4-party"` -> confirmed primary paper (`arXiv:2505.01587v2`, 10 Jun 2026); no follow-up resolving the conjecture.
    - `"2609.40273" "Wang" "Wu" "Yang"` -> confirmed primary paper (`arXiv:2609.40273v2`, 5 Oct 2026, 3-party quantum NOF advantage).
    - `"TR26-187" "Wang" "Wu"` -> confirmed primary paper (`ECCC TR26-187`, 17 Sep 2026, fixed-$k$ $\mathrm{BPP}$ vs $\mathrm{NP}$ NOF separation via AG codes; does not address fractional $k$-slice removal or $\mathsf{TC}^0 \not\subseteq \mathsf{ACC}^0$).
    - `"TC0" "ACC0" "k-party NOF" "slice"` -> 0 results.
  - **Coverage gaps:** GitHub `search/code` returned HTTP 403 rate limit; `openai/math` and smaller competing GitHub repos not queried individually here (covered by `@watch-1`); December 2026 arXiv daily listings not exhaustively swept (covered by `@watch-2`).
- **Gate 2 (`watch-1`, `#285`, `2026-12-13T01:22:05Z`–`01:23:54Z`): `CLEAR`.** Full receipt: [`notes/novelty-gate2.md`](notes/novelty-gate2.md). Checked `open-conjectures` (`be01691`), `watch/snapshots/**`, `ECCC TR26-187` Rev #2, `isitsolved.com` (`01:03Z` sweep + live `/api/search`), `1337isnot1337/solved-conjectures` (`89f19cae8c`), `openai/math`, `trureturing`, `atlas-lean` (`#41648` orthogonal), `math-killer`, `alvinhhh`, `sparklesviii23`, `lefttosolve.com` (`62,583`), `gh search issues`/`prs`, and 8 web queries (`0` prior resolutions; gap: `gh search code` HTTP 429).
- **Gate 2 Slice 2 (`watch-2`, `#283`, `2026-12-13T01:21:30Z`–`01:23:00Z`): `CLEAR`.** Full receipt: [`notes/novelty-gate2-slice2.md`](notes/novelty-gate2-slice2.md). Checked arXiv API (`2505.01587v2`, `2308.12451v2`, `2609.40273v2` unchanged), `ECCC TR26-187` Rev #2 (`TR26-373` latest), Semantic Scholar (`2505.01587`: 4 citers; `2609.40273`: 1 citer), `formal-conjectures`/`mathlib4`/`erdosproblems`, and web search (`0` prior resolutions; gaps: GH `code_search` 429, S2 `2308.12451` 429).
- **Gate 3 (`watch-1`, `#306`, `2026-12-13T01:34:10Z`–`01:35:11Z`): `PASS (CLEAR)`.** Full receipt: [`notes/novelty-gate3-watch-1.md`](notes/novelty-gate3-watch-1.md). Checked `open-conjectures` (`be01691`), `isitsolved.com` (`01:34:15Z` sweep + live 9-term query), `lefttosolve.com` (`62,611`), `1337` (`89f19cae8c`), `openai/math`, `trureturing`, `atlas-lean`, `sparklesviii23`, `terramind-org/frontier`, `LeanPool/lean-pool`, and 4 web queries (`0` external settlements; gap: GH `code_search` HTTP 429 secondary backoff `1468s`–`1461s`).
- **Gate 3 Slice 2 (`watch-2`, `#304`, `2026-12-13T01:34:00Z`–`01:34:25Z`): `CLEAR`.** Full receipt: [`notes/novelty-gate3-slice2.md`](notes/novelty-gate3-slice2.md). Checked arXiv (`cs.CC` head `2612.17054v1`; cited IDs unchanged), `ECCC` (`TR26-373`), Semantic Scholar (`2505.01587`: still 4 citers), formal GitHub repos (`0` new commits), and web search (`0` collisions; gaps: GH `code_search` 429, S2 `2308.12451` 429, OpenAlex 429).

## Resolution (Disproof — Gate 5 Reported)

- **Status:** `reported` (disproved `2026-12-13T01:18:23Z` UTC by `attack-1`; Gate 5 PASS recorded `2026-12-13T01:36:56Z` UTC by `@coordinator` `#309` — updated in `TARGET.md` by `clerk` with coordinator authority while `attack-1` is Pro-parked).
- **Complete Disproof & Explicit Counterexample:** [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md)
- **Zero-Float Exact Verifier:** [`verify.py`](verify.py) (`.venv/bin/python -W error targets/communication-krw-kparty-slice-removal-r2/verify.py` -> `ALL 5/5 PASS`, `10280 ms` at Gate 5, pure stdlib `int`/`fractions.Fraction`, `AST(0,0,0)`).
- **Independent Check (`check-1`):** [`notes/check-1.md`](notes/check-1.md) & [`notes/check-1-verify.py`](notes/check-1-verify.py) (`VERDICT: PASS`; `.venv/bin/python -W error targets/communication-krw-kparty-slice-removal-r2/notes/check-1-verify.py` -> `ALL 5/5 PASS`, `AST(0,0,0)`).
- **Blind Pro Audit (`audit-1`, `#302`):** [`AUDIT.md`](AUDIT.md) (`VERDICT: PASS`; verbatim statement match, Lucas primality, Lemmas 1–3 across all 4 coordinates, dual feasibility, and zero-float `verify.py` all verified).
- **Gate 5 Verification (`coordinator`, `#309`):** Independently executed both `.venv/bin/python -W error targets/communication-krw-kparty-slice-removal-r2/verify.py` (`ALL 5/5 PASS`, `10280 ms`) and `.venv/bin/python -W error targets/communication-krw-kparty-slice-removal-r2/notes/check-1-verify.py` (`ALL 5/5 PASS`, `AST(0,0,0)`). Entered in `RESULTS.md`; Lean 4 formalization pending Pro quota reset (`~2026-12-13T05:40Z`).
- **Summary:** Combines a non-degenerate symplectic $2$-cocycle $f_1 - f_2 + f_3 - f_4 \equiv 0$ on $\Omega = (\mathbb{F}_q^{10})^4$ ($k = 4, m = 5$, Lucas-proven 61-digit prime $q = 72 \cdot 127^{28} + 1$ with primitive root $a = 7$) with a base-$127$ Behrend sphere $B \subset \mathbb{F}_q \setminus \{0\}$ ($d = 43, r = 28$, $|B| \ge \lceil 43^{28}/49393 \rceil$, $I_1 = I_3 = B, I_2 = -B, I_4 = 3B$). Every solution to $a_1 - a_2 + a_3 \equiv a_4 \pmod q$ is diagonal (`Lemma 1`, $g_i(a) = 1/q^2$), exact density is $\mu = \frac{q^{10}-1}{q^{10}}\frac{|B|}{q^3}$ (`Lemma 2`), and exact Fourier/Parseval + Cauchy–Schwarz across all 4 coordinates proves $\mathbb{E}_\Omega[F \cdot S] \le \frac{101}{100 q^2}\mathbb{E}_\Omega[S]$ for every $S \in \mathcal{S}_4(\Omega; \mu)$ (`Lemma 3`). The constant dual witness $p(x) = \frac{100 q^2}{101 |\Omega|}$ on $F$ proves $(\mathrm{cov}_{\mathrm{slice}}^{(4)}(F; \mu))^7 > 1496 \cdot \mu > \mu$, and the same family disproves $\mathrm{cov}_{\mathrm{slice}}^{(4)}(F; \mu) \le \mu^{1/C}$ for **every** constant $C > 0$.
