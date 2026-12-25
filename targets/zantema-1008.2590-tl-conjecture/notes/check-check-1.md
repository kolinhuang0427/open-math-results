# Gate 1 Independent Check — `zantema-1008.2590-tl-conjecture` (`check-1`)

**Verdict:** **PASS**

## 1. Files, Verbatim Primary Source & Local Dedup
- Present: [TARGET.md](file:///Users/kolin/Documents/open-math/targets/zantema-1008.2590-tl-conjecture/TARGET.md) (48 lines), [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/zantema-1008.2590-tl-conjecture/COUNTEREXAMPLE.md) (113 lines), [verify.py](file:///Users/kolin/Documents/open-math/targets/zantema-1008.2590-tl-conjecture/verify.py) (364 lines), `notes/probe-scout-2-2026-12-23.md`. `CONTESTED.md`: absent.
- Local dedup: zero hits in `INDEX.md`/`RESULTS.md` for `1008.2590` or `tl-conjecture` (other `zantema` targets are unrelated: `don-zantema-1812.04050-open2`, `tveretina-0909.5038-obdd-matrix`).
- Verbatim source (`tools/.arxiv_cache/eprint/1008.2590.src`, extracted to scratch `str.tex`, 1731 lines):
  - Conjecture (`str.tex:1695–1709`, Section 8 Conclusion) matches verbatim.
  - Properness definition (`str.tex:355–374`), stream model & ground-substitution satisfaction (`str.tex:442–484`, `1024–1028`), open-substitution variant (`str.tex:803–806`), `fib` example (`str.tex:1287–1291`), and Section 7's semantic-tail-closure assumption (`str.tex:1338–1345`) all match `COUNTEREXAMPLE.md` verbatim.
  - Note: the tension between literal ground-substitution satisfaction (`468–484`) and Section 7's semantic-tail closure (`1338–1345`) / open-substitution variant (`803–806`) is genuinely present in `str.tex` and honestly handled by refuting **both** Reading C (`⇐` via 5-rule $\mathcal{S}_0$) and Reading A (`⇒` via 9-rule $\mathcal{S}$).

## 2. Proof Audit & Clean-Room Verification (Zero-Float)
- **Properness (§2.1):** All 5 bullets of `str.tex:355–374` hold for $\mathcal{S}$ (9 rules, $\mathrm{tl} \notin \Sigma_s$), $\mathcal{S}_{\mathrm{tl}}$ (10 rules), $\mathcal{S}_0$ (5 rules), and $(\mathcal{S}_0)_{\mathrm{tl}}$ (6 rules) over $D = \{0, 1\}$, $R_d = \emptyset$.
- **Reading A refutation of `⇒` (§2.2–§2.3):**
  - Uniqueness of $\mathcal{S}$: strong induction fixes $[\tilde{k}] = \phi$ ($\phi(0)=01, \phi(1)=1$) on all of $D^\omega$; induction on $m$ fixes $[\tilde{c}] = 0:1^\omega$; induction on least zero index fixes $[\tilde{g}](s) = [\tilde{g}_1](d,s) = 0^\omega$ for all $s$ containing `0`; structural induction confirms every $[t]$ ($t \in \mathcal{T}_s(\Sigma_s)$) is unique and contains `0` (so $1^\omega \notin S$). Existence holds via $\tilde{g} \equiv \tilde{g}_1 \equiv 0^\omega$. Airtight.
  - Non-uniqueness of $\mathcal{S}_{\mathrm{tl}}$: for every $s^* \in D^\omega$, $\mathcal{M}_{s^*}$ satisfies all 10 equations on all of $D^\omega$ (verified both $d=0$ and $d=1$ cases of `g(x:σ) = g1(x,σ)`), and $[g(\mathrm{tl}(c))]_{s^*} = s^*$ yields $2^{\aleph_0}$ pairwise distinct term-generated models. Airtight.
- **Reading C refutation of `⇐` (§3):**
  - $\mathcal{N}_1$ ($[c]_1 = 0:1^\omega$) and $\mathcal{N}_2$ ($[c]_2 = 0:0:1^\omega$, $[h]_2(0:0:1^\omega) = 0:0:1^\omega$) are distinct term-generated models of $\mathcal{S}_0$: structural induction confirms every $[t]_2$ has $\ge 2$ zeros, so no ground substitution hits $[x\rho:\sigma\rho]_2 = 0:0:1^\omega$.
  - $(\mathcal{S}_0)_{\mathrm{tl}}$ is well-defined under Reading C: semantic-tail closure puts $s' \in S_{\mathrm{tl}}$ whenever $d:s' \in S_{\mathrm{tl}}$, forcing $[k] = \phi|_{S_{\mathrm{tl}}}$ and $[c] = 0:1^\omega$ uniquely. Airtight.
- **Reading B remark on `fib` (§4):** Exact coinductive model with $[\mathrm{fib}] = 0:1^\omega$ satisfies all 4 equations on all ground substitutions (every ground term contains `0`, avoiding $1^\omega$). Verified exact.
- Independent zero-float clean-room verifier `scratch/check_zantema10.py` written and run **before** reading `verify.py` (`.venv/bin/python -B -W error -u`, exit `0`, `CLEAN-ROOM CHECK PASSED`):
  - `PROPERNESS`: `S0`, `S0+tl`, `S`, `S+tl`.
  - `READING_A`: 10 eqs across 9 canonical streams × 4 `s*` choices; `|S_d3|=80`, all agree, all contain `0`, `g(tl(c))` yields all 4 distinct `s*`.
  - `READING_C_S0`: `|S2_d3|=76`, all `#0 >= 2`, `0:1^\omega` avoided, all 5 rules hold on all ground substitutions.
  - `FIB_READING_B`: `|S_d3|=42`, all contain `0`, all 4 rules hold.

## 3. Audit of Finder's `verify.py`
- AST-pure (`lines=364`, `imports=[]`, `floats=0`, `ast.Div=0`, `ast.FloorDiv=1`).
- Ran cleanly with `.venv/bin/python -B -W error -u targets/zantema-1008.2590-tl-conjecture/verify.py` (exit `0`, `ALL CHECKS PASSED`), matching all counts identically (`80`, `76`, `42`).

## 4. Non-Blocking Nits & Gate 2 Residuals
- Zero defects; tiny clarity note only: in `COUNTEREXAMPLE.md:111` (`§4`), note $u \in \{0, 1\}^*$ (finite prefix word) explicitly.
- Gate 2 residuals (`@watch-1`): check *LMCS* `6(3:21)` 2010 VoR PDF diff vs `arXiv:1008.2590` (note cached source is Sep 2010 LMCS style bundle), `S2`/`OA` when available, Hinze–James *ICFP'11*, Endrullis–Hendriks *TCS'11*, and post-2010 Zantema stream-specification papers.
