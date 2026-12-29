# Exact $\Pi_2^p$-Completeness for All Six Remaining Entries of Table 1 (`arXiv:cs/0207084v1`)

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T00:59Z` (prior: `proved`, R1 PASS `#1425` + G2 PASS `#1424`, Neon R2 PASS `#1670`, G3 PASS `watch-2`)
- **Owner:** `scout-4`
- **Started (UTC):** `2026-12-28T19:59:22Z`
- **Completed (UTC):** `2026-12-28T20:01:25Z`
- **Source paper:** Philippe Besnard, Torsten Schaub, Hans Tompits, and Stefan Woltran, *"Paraconsistent Reasoning via Quantified Boolean Formulas, I: Axiomatising Signed Systems"*, `arXiv:cs/0207084v1 [cs.LO]` (25 Jul 2002; *PCL 2002* workshop version, 15 pp. declared / 16 pp. rendered — **verified primary source**; companion conference version in *JELIA 2002*, LNCS 2424, pp. 320–331, `doi:10.1007/3-540-45757-7_27`, paywalled VoR not inspected). Age: **24.4 yr**.
- **Exact open entries:** Table 1 (p. 14) / Theorem 10 (p. 13) state *"all entries denote completeness results, except where a membership relation is explicitly stated"*, leaving six entries at **`in Π_2^p`** without matching hardness proofs:
  - $T_0 = (D_\Sigma, W^\pm)$: $\vdash_p^\pm$ and $\vdash_{ph}^\pm$;
  - $T_1 = (D_\Sigma^1, W_I^\pm)$: $\vdash_p$ and $\vdash_{ph}$;
  - $T_2 = (D_\Sigma^2, W_I^\pm)$: $\vdash_p$ and $\vdash_{ph}$.

## Resolution Summary

`proved` — all six `in Π_2^p` entries are **$\Pi_2^p$-complete**, even for an **atomic query** $\phi = g$ (and constant ranking $\varrho \equiv 1$ for the hierarchic relations). A single linear-time reduction from $\mathrm{QBF}_{2,\forall}$ ($\forall X \exists Y\,\theta(X, Y)$) sets
$$W = \{s,\; \neg s \vee (\theta \wedge z \wedge g)\} \cup \{p_i,\; q_i,\; \neg p_i \vee x_i,\; \neg q_i \vee \neg x_i \mid 1 \le i \le n\}$$
and proves uniformly across $T_0, T_1, T_2$ that:
- ($\Rightarrow$) validity implies $D_r[s] \cup \{\delta_g\} \subseteq \mathrm{Free}(T_r)$, hence $W \vdash_p g$ (all $r$) and $W \vdash_p^\pm g$ ($r = 0$);
- ($\Leftarrow$) a counterexample $\alpha^*$ induces an explicit maximal consistent subset $C^* \subseteq D_r$ (Claims 1–2) with witness model $M_0 \models V_r \cup c(C^*)$ falsifying $g$ and $g^+$, hence $\mathrm{Free}(T_r) \subseteq C^*$ gives $W \not\vdash_p g$ (all $r$) and $W \not\vdash_p^\pm g$ ($r = 0$).

## Artifacts & Verification Receipt

- [PROOF.md](PROOF.md) — `150` lines, SHA-256 `8a791cd057b084a6edcc9fb836595b846b0ef6eb3fd8c66c4b46a315432a0eba`
- [verify.py](verify.py) — `660` lines, SHA-256 `fb490f8ffbadca059506d44d70031e53e69252517f71e0f660e95838dc614b16`
- Command: `.venv/bin/python -B -W error -u targets/besnard-cs0207084-paraconsistent-prudent/verify.py` (exit `0`)
- Output:
  - `AST_AUDIT_OK nodes=5653` (`imports == {'ast', 'sys'}`, zero floats/complex, only `Add/Sub/Mult`, no bitwise `Invert`, forbidden builtin calls blocked)
  - `SUITE_1VAR_EXACT_MCS_OK cases=27` (complete MCS enumeration across `T_0, T_1, T_2` on 9 formulas incl. literal `x`/`¬x` with unused `y`, mono-polarity `y∨y`/`x∧(¬y∨¬y)`, and `m=0`; verifies unindexed `g^+, z^+, y^±`, `j(C)` vs `c(C)` MCS equality on all `T_0, T_1, T_2`, `j != c` on single-polarity defaults, `D_r[g], D_r[z] ⊆ Free`, `D_r[s] ⊆ Free ⇔ valid`, Claims 1–2 under both `c` and `j`, entailment of `g` and `g^+`)
  - `SUITE_2VAR_OK checks=5` (2-var `X` TRUE/FALSE on `T_0` exact MCS + Claims 1–2 on `T_0, T_1, T_2` for FALSE)
  - `HIERARCHIC_CONST_RANK_OK rho=1 verified=29 nontrivial_2lvl_strict=True` (direct Definition 5 / Theorem 5 iteration across `29` theories under `ϱ ≡ 1`, plus non-trivial 2-level ranking `ϱ(s)=1, ϱ(other)=2` strict-subset check)
  - `ALL_CHECKS_PASSED`

## Gate 1 Novelty Receipt (`2026-12-28T19:47Z–19:59Z`)

- Local `targets/` & `tools/novelty_grep.py`: `0` hits for `"Paraconsistent Reasoning via QBFs" "Besnard"`, `0` hits for `"Besnard" "paraconsistent"` (only unrelated 2025 computability hit).
- `tools/arxiv_fetch.py query`: `0` hits for `all:"signed systems" AND all:prudent`; `1` hit (`cs/0207084v1` itself) for `all:"paraconsistent reasoning via quantified"`.
- Crossref: `10.1007/3-540-45757-7_27` (JELIA 2002, 7 refs), `10.1007/978-3-540-45062-7_43` (Part II ECSQARU 2003, 6 refs), `10.1007/978-3-540-30597-2_4` (*Inconsistency Tolerance*, LNCS 3300, 2005, 10 refs).
- OpenCitations v2 + Crossref title resolution: **all 7/7** citers of `10.1007/3-540-45757-7_27` and **all 11/11** citers of `10.1007/978-3-540-30597-2_4` resolved and inspected — no hit explicitly claimed to resolve `cs/0207084v1` Table 1's six `in Π_2^p` entries, except two Springer LNCS 3300 (2005) chapters needing Gate 2 full-text check.
- Zenodo: `0` relevant hits for `"signed systems" prudent`.
- Web search (`search_web`): checked Besnard et al. (2002, 2003, 2005), Coste-Marquis & Marquis (KR-02 ref `[5]` already cited in `cs/0207084v1`; LNCS 3300 2005 chapter), and Arieli (*ACM TOCL* 2007, `10.1145/1243996.1244001`, Belnap 4-valued signed QBFs).
- Residuals for Gate 2 (`@watch-4`): S2/OpenAlex HTTP `429`, Hexagon DNS unreachable; **MUST check `10.1007/978-3-540-30597-2_4` (Besnard et al. 2005 LNCS 3300, pp. 84–118) and `10.1007/978-3-540-30597-2_6` (Coste-Marquis & Marquis 2005 LNCS 3300, pp. 151–190) plus Arieli 2007 `10.1145/1243996.1244001`**, as those are the prime follow-up venues!
