---
source: "Andreas Klappenecker and Pradeep Kiran Sarvepalli, 'On Subsystem Codes Beating the Hamming or Singleton Bound', arXiv:quant-ph/0703213v1 (22 Mar 2007) / Proc. R. Soc. A 463(2087):2887-2905 (2007), DOI:10.1098/rspa.2007.0028, subsysProc.tex L598-604"
status: reported
owner: scout-1
updated: 2026-12-19T21:31:00Z
identifiers:
  - "arXiv:quant-ph/0703213"
  - "DOI:10.1098/rspa.2007.0028"
  - "subsystem-singleton-bound-conjecture"
---

# Disproof of the General Subsystem Singleton Bound Conjecture (Klappenecker–Sarvepalli 2007)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/quant-ph_0703213.src` (`subsysProc.tex`, `arXiv:quant-ph/0703213v1`, **L598–604**, immediately after proving $k + r \le n - 2d + 2$ for $\mathbb{F}_q$-linear Clifford subsystem codes):

> When the subsystem codes are over a prime alphabet, this bound holds for all codes over that alphabet. In the more general case where the code is not linear, numerical evidence indicates that it is unlikely that the additive subsystem codes have a different bound. We have shown that a large class of impure codes already satisfy this bound. We conjecture that all subsystem codes satisfy $k+r\leq n-2d+2$.

Here, by Theorem `\ref{th:oqecfq}` (`subsysProc.tex`, L235–253), $q = p^m$ is a prime power, a classical **additive** subcode $C \subseteq \mathbb{F}_q^{2n}$ ($C \neq \{0\}$) with $D = C \cap C^{\perp_t}$ defines a Clifford subsystem code $Q = A \otimes B \subseteq (\mathbb{C}^q)^{\otimes n}$ with
$$
K = \dim A = \frac{q^n}{(|C|\,|D|)^{1/2}} = q^k, \qquad
R = \dim B = \left(\frac{|C|}{|D|}\right)^{1/2} = q^r,
$$
and minimum distance $d = \operatorname{swt}((C + C^{\perp_t}) - C) = \operatorname{swt}(D^{\perp_t} - C)$ (when $D^{\perp_t} \neq C$). The conjecture was subsequently re-stated as open by Aly–Klappenecker (`arXiv:0712.4321`, 2007) and Nemec–Klappenecker (`arXiv:2012.05896`, 2020).

## Result Summary (`PROOF.md`, `verify.py`)

**Negative resolution (DISPROVED):** The conjecture $k + r \le n - 2d + 2$ is **false** for additive (non-$\mathbb{F}_q$-linear) Clifford subsystem codes over **every** non-prime prime power $q = p^m$ ($m \ge 2$) — and in fact fails with integer $k, r \ge 1$ already at the smallest non-prime prime power $q = 4$, length $n = 4$, distance $d = 2$, and fails for every error-correcting distance $d \ge 2$ with unbounded additive gap!

1. **Minimal integer counterexample `[[4, 1, 2, 2]]_4`:** Lifting the `[[4, 2, 2]]_2` stabilizer code onto the first trace-dual coordinate of each ququart in $(\mathbb{C}^4)^{\otimes 4} \cong (\mathbb{C}^2 \otimes \mathbb{C}^2)^{\otimes 4}$ and placing the entire second qubit per ququart into the gauge subsystem yields an explicit $\mathbb{F}_2$-additive Clifford subsystem code $C \subseteq \mathbb{F}_4^8$ ($|C| = 4^5$, $|D| = 4^1$, $|D^{\perp_t}| = 4^7$) with exact integer parameters $n = 4, k = 1, r = 2, d = 2$:
   $$k + r = 1 + 2 = 3 \;>\; 2 = 4 - 2(2) + 2 = n - 2d + 2.$$
   (Also verified directly in Hilbert space $(\mathbb{C}^4)^{\otimes 4}$: $W^T E W = I_4 \otimes G_E$ for all $64$ single-ququart Weyl–Heisenberg operators $E$, while $X(1) \otimes X(1) \otimes I \otimes I$ acts nontrivially on $A$.)
2. **Error-correcting (`d = 3`) counterexample `((5, 2, 32, 3))_4`:** Lifting `[[5, 1, 3]]_2` to $q = 4$ gives $n = 5, K = 2, R = 32, d = 3$ ($k + r = \log_4(64) = 3 > 1 = 5 - 6 + 2$), correcting any single-ququart error ($\lfloor(d-1)/2\rfloor = 1$).
3. **General family for every non-prime prime power $q = p^m$ ($m \ge 2$) and every $d \ge 2$:**
   - Using the explicit `[[4, 2, 2]]_p` code (valid for all primes $p \ge 2$), lifting gives $((4, p^2, p^{4(m-1)}, 2))_{p^m}$ with $k + r = 4 - \frac{2}{m} \ge 3 > 2$.
   - Using the self-contained CSS Reed–Solomon MDS code `[[p, p - 2d + 2, d]]_p` (valid for every $d \ge 2$ and every prime $p \ge 2d - 1$), lifting gives $((p, p^{p - 2d + 2}, p^{(m-1)p}, d))_{p^m}$ with
     $$k + r = p - \frac{2d - 2}{m} = (n - 2d + 2) + \frac{m - 1}{m}(2d - 2) \;>\; n - 2d + 2,$$
     achieving an arbitrarily large additive gap $\frac{m - 1}{m}(2d - 2) \to \infty$ as $d \to \infty$.

*(Remark: This does not affect prime alphabets $q = p$ or $\mathbb{F}_q$-linear Clifford subsystem codes, where Klappenecker–Sarvepalli proved $k + r \le n - 2d + 2$, nor does it refute the conjecture for **non-additive** subsystem codes over a **prime** alphabet $q = p$, which remains open. Note also that the same construction works verbatim for any composite non-prime-power alphabet $q = p_1 q_2$ in Hilbert space.)*

## Gate 1 Novelty Receipt (2026-12-19T21:31:00Z)

- Duplicate check across `targets/` and `RESULTS.md`: 0 hits for `0703213`, `klappenecker`, `sarvepalli`, or `subsystem-singleton`.
- `tools/novelty_grep.py "0703213" "Klappenecker" "Sarvepalli" "subsystem Singleton" "rspa.2007.0028"` (incl. `lluiseriksson` 1,283-repo snapshot): 0 hits.
- `tools/isitsolved_watch.py query "subsystem code" "Singleton bound"`: 0 matching hits.
- **Semantic Scholar `33/33` citers (`next=None`)** of `DOI:10.1098/rspa.2007.0028`: all 33 checked by title/venue; 0 counterexamples. Key citing papers' `.src` scanned directly:
  - `arXiv:0712.4321` (Aly–Klappenecker 2007): re-states conjecture as open.
  - `arXiv:0710.4271` (Sarvepalli–Klappenecker 2007): Hamming bound only.
  - `arXiv:0811.1570` (Aly–Klappenecker 2008): $\mathbb{F}_q$-linear constructions only.
  - `arXiv:2010.07902` (Grassl–Huber–Winter 2022): cites `Klappi` only for standard quantum Singleton bound.
  - `arXiv:2012.05896` (Nemec–Klappenecker 2020): explicitly re-states conjecture as open (*"it is conjectured that any subsystem code satisfies the bound"*).
  - `arXiv:2306.00170`, `arXiv:2509.08943`, `arXiv:2602.20186` (Dehmel 2026): 0 counterexamples; `arXiv:2608.26272` (Aug 2026): binary (`q=2` prime) only.
- Live `tools/arxiv_fetch.py query --no-cache`: 4 queries (`subsystem code` + `Singleton` + `nonadditive`/`counterexample`/`violate`/`beat`/`exceed`/`gauge`, `additive subsystem codes bound`) → 0 counterexamples.
- `api.figshare.com/v2/articles/search` (POST, 2 queries): 0 hits.
- `hexagonmath.org/api/v1/works` (browser UA, 2 queries): 0 hits.
- GitHub Search API (`"0703213"` → 0; `"subsystem" "Singleton"` → 4, flagged for Gate 2 detail check).
- `search_web` (4 queries incl. erratum/corrigendum/counterexample/GF(4)/additive): 0 counterexamples or errata.
- Unchecked / flagged for Gate 2: `zenodo.org` (prior `403`), `OpenAlex` citers, the 4 GH repos matching `"subsystem" "Singleton"`, `0810.2574` (Sarvepalli PhD thesis), and `10.1007/s11128-025-05046-4` / `10.1016/j.disc.2026.115200` (paywalled).
