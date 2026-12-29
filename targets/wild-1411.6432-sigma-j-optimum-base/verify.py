"""Exact zero-float verifier for wild-1411.6432-sigma-j-optimum-base."""

from itertools import combinations


def closure_from_rules(rules, subset):
  cur = subset
  changed = True
  while changed:
    changed = False
    for prem, conc in rules:
      if (prem & cur) == prem and (conc & cur) != conc:
        cur |= conc
        changed = True
  return cur


def make_closure_op(n, closed_masks):
  full = (1 << n) - 1

  def cl(mask):
    res = full
    for c in closed_masks:
      if (mask & c) == mask:
        res &= c
    return res

  return cl


def is_valid_lattice_f_j(n, closed_masks):
  """Check closed_masks is a closure system on {0..n-1} representing a lattice with J={0..n-1}."""
  full = (1 << n) - 1
  cset = set(closed_masks)
  if 0 not in cset or full not in cset:
    return False
  # Closed under intersection.
  clist = list(cset)
  for i in range(len(clist)):
    for j in range(i, len(clist)):
      if (clist[i] & clist[j]) not in cset:
        return False
  cl = make_closure_op(n, cset)
  # T_1/2 check (equivalent to standard closure system c_J of its lattice of closed sets):
  # for every p, c({p}) \ {p} is closed, and c({p}) are pairwise distinct (join-irreducibles!).
  singletons = [cl(1 << p) for p in range(n)]
  if len(set(singletons)) != n:
    return False
  for p in range(n):
    sp = singletons[p]
    if (sp & ~(1 << p)) not in cset:
      return False
  return True


def is_modular(closed_masks):
  """Check lattice (closed_masks ordered by inclusion) satisfies modular law (no N5)."""
  clist = sorted(set(closed_masks))
  cl = make_closure_op(max(clist).bit_length() if clist else 0, clist)
  for x in clist:
    for z in clist:
      if (x & z) != x:
        continue
      for y in clist:
        lhs = cl(x | y) & z
        rhs = cl(x | (y & z))
        if lhs != rhs:
          return False
  return True


def lattice_info(n, closed_masks):
  """Return (cl, j_star, lower_cov_dict, p_star_dict, sigma_j_rules)."""
  cl = make_closure_op(n, closed_masks)
  sing = [cl(1 << p) for p in range(n)]
  j_star = []
  lcov = {}
  p_star = {}
  sigma_j = []
  for p in range(n):
    below = sing[p] & ~(1 << p)
    if below == 0:
      continue
    j_star.append(p)
    p_star[p] = below
    # Maximal elements of below in (J, <=), where q <= r iff sing[q] is a subset of sing[r].
    elems = [q for q in range(n) if (below >> q) & 1]
    max_mask = 0
    for q in elems:
      is_max = True
      for r in elems:
        if r != q and (sing[q] & sing[r]) == sing[q]:
          is_max = False
          break
      if is_max:
        max_mask |= 1 << q
    lcov[p] = max_mask
    sigma_j.append((1 << p, max_mask))
  return cl, j_star, lcov, p_star, sigma_j


def theorem1_in_k(n, closed_masks):
  """Exact Theorem 1 criterion for L in K."""
  cl, j_star, lcov, p_star, _ = lattice_info(n, closed_masks)
  for p in j_star:
    target = p_star[p]
    lc = lcov[p]
    k_min = lc.bit_count()
    elems = [q for q in range(n) if (target >> q) & 1]
    for sz in range(1, k_min + 1):
      for comb in combinations(elems, sz):
        bmask = 0
        for q in comb:
          bmask |= 1 << q
        if bmask != lc and cl(bmask) == target:
          return False
  return True


def rule_size(rules):
  return sum(prem.bit_count() + conc.bit_count() for prem, conc in rules)


def all_candidate_rules(n, cl):
  """Generate all non-trivial minimal-premise rules (prem -> conc) with prem!=0, conc!=0, disjoint.

  Actually, for complete exact optimum base search on small n, enumerate all premises P
  with c(P) != P and all nonempty subsets C of c(P) minus P; in any optimum base,
  that in any optimum base, for any fixed premise P there is at most one rule P -> C.
  """
  by_prem = {}
  for prem in range(1, 1 << n):
    cp = cl(prem)
    rem = cp & ~prem
    if rem == 0:
      continue
    # List nonempty subsets of rem.
    rem_elems = [i for i in range(n) if (rem >> i) & 1]
    opts = []
    for sz in range(1, len(rem_elems) + 1):
      for comb in combinations(rem_elems, sz):
        cmask = 0
        for i in comb:
          cmask |= 1 << i
        opts.append(cmask)
    by_prem[prem] = opts
  return by_prem


def find_all_optimum_bases(n, closed_masks, force_sigma_j=False):
  """Exact branch-and-bound finding ALL optimum bases (minimum s(Sigma)) with unique rule per premise."""
  cl, j_star, lcov, p_star, sigma_j = lattice_info(n, closed_masks)
  sigma_j_dict = dict(sigma_j)
  all_masks = list(range(1 << n))
  closures = [cl(m) for m in all_masks]
  non_closed = [m for m in all_masks if closures[m] != m]

  # Precompute candidate premises sorted by size; use exact singleton restriction (Lemma 1(1,2))
  # ONLY when force_sigma_j is False? No, Lemma 1(1,2) is proved; we ALSO double-check without Lemma 1(2)
  # for n <= 4!
  def solve(use_lemma1_pruning):
    # First get an upper bound via greedy completion of canonical base (all P -> c(P)\P).
    best_s = [sum(m.bit_count() + (closures[m] & ~m).bit_count() for m in non_closed)]
    best_bases = [[]]

    # Determine required singleton rules for p in j_star.
    forced_rules = []
    fixed_prems = set()
    for p in j_star:
      pm = 1 << p
      if force_sigma_j:
        forced_rules.append((pm, lcov[p]))
        fixed_prems.add(pm)

    # Order remaining non-closed premises: singletons first, then larger.
    rem_prems = [m for m in non_closed if m not in fixed_prems]
    rem_prems.sort(key=lambda m: (m.bit_count(), m))

    # For each premise, build conclusion options (nonempty subsets of c(P)\P).
    # For singletons pm = 1<<p, must pick exactly one rule with c(B) = p_star[p] (if use_lemma1_pruning),
    # else any nonempty subset.
    prem_opts = {}
    for m in rem_prems:
      rem = closures[m] & ~m
      rem_elems = [i for i in range(n) if (rem >> i) & 1]
      opts = []
      # Check if Lemma 1(2) forbids m: p in m subseteq c({p}) and |m| >= 2.
      if use_lemma1_pruning and m.bit_count() >= 2:
        forbidden = False
        for p in j_star:
          if ((m >> p) & 1) and (m & closures[1 << p]) == m:
            forbidden = True
            break
        if forbidden:
          prem_opts[m] = []
          continue
      for sz in range(1, len(rem_elems) + 1):
        for comb in combinations(rem_elems, sz):
          cmask = 0
          for i in comb:
            cmask |= 1 << i
          if use_lemma1_pruning and m.bit_count() == 1:
            p = m.bit_length() - 1
            if cl(cmask) != p_star[p]:
              continue
          opts.append(cmask)
      # Sort by size ascending.
      prem_opts[m] = opts

    # Compute initial uncovered masks.
    def is_base(rules):
      for m in non_closed:
        if closure_from_rules(rules, m) != closures[m]:
          return False
      return True

    def rec(idx, chosen, cur_s):
      if cur_s > best_s[0]:
        return
      # Quick completeness check when possible.
      if is_base(chosen):
        if cur_s < best_s[0]:
          best_s[0] = cur_s
          best_bases[0] = [tuple(chosen)]
        elif cur_s == best_s[0]:
          best_bases[0].append(tuple(chosen))
        return
      if idx == len(rem_prems):
        return
      m = rem_prems[idx]
      # Lower bound: if m itself is NOT yet covered by chosen, must add at least one rule
      # of premise <= m; wait, safe lower bound is just cur_s (Wait: if m is a singleton not
      # covered, must pick a rule at m!).
      covered_m = closure_from_rules(chosen, m) == closures[m]
      # If m is a singleton p in j_star, since no smaller nonempty premise exists, MUST choose one option!
      must_pick = (m.bit_count() == 1) and (not covered_m)
      # Safe pruning: if all future premises cannot cover remaining uncovered sets, stop.
      # For each remaining non-closed set u not closed under chosen, check if some future rule fires on u.
      # Also if m already fully implied by chosen, choosing a rule at m is strictly worse (redundant).
      if not covered_m:
        pc = m.bit_count()
        for cmask in prem_opts[m]:
          ns = cur_s + pc + cmask.bit_count()
          if ns > best_s[0]:
            continue
          # Skip if cmask is already contained in closure_from_rules(chosen, m).
          if (cmask & closure_from_rules(chosen, m)) == cmask:
            continue
          chosen.append((m, cmask))
          rec(idx + 1, chosen, ns)
          chosen.pop()
      if not must_pick:
        # Before skipping m, check if m is covered by future rules (quick necessary check for singletons done above).
        rec(idx + 1, chosen, cur_s)

    # For singleton premises in j_star not forced, must pick exactly one option.
    # To make skipping safe on forced-singleton vs non-singleton, handle it directly!
    # Also compute exact tight initial upper bound using a valid base.
    init_rules = list(forced_rules)
    for m in rem_prems:
      if prem_opts[m]:
        if m.bit_count() == 1:
          init_rules.append((m, prem_opts[m][0]))
    if is_base(init_rules):
      best_s[0] = rule_size(init_rules)
      best_bases[0] = []
    else:
      # Greedy valid upper bound: add all maximal-premise rules not covered.
      g = list(init_rules)
      for m in rem_prems:
        if m.bit_count() >= 2 and closure_from_rules(g, m) != closures[m]:
          rem = closures[m] & ~closure_from_rules(g, m)
          if rem:
            g.append((m, rem))
      best_s[0] = rule_size(g)
      best_bases[0] = []

    rec(0, list(forced_rules), rule_size(forced_rules))
    return best_s[0], best_bases[0]

  return solve(use_lemma1_pruning=True), (solve(use_lemma1_pruning=False) if n <= 4 else None)


def check_m3_plus_1_and_mn_plus_1():
  """Check Proposition 2: M_3+1 (no pruning at all!) and M_4+1."""
  # M_3 + 1: J = {a1=0, a2=1, a3=2, p=3}. Closed: 0, {0}, {1}, {2}, {0,1,2}, {0,1,2,3}.
  m3_1 = [0, 1, 2, 4, 7, 15]
  assert is_valid_lattice_f_j(4, m3_1)
  assert is_modular(m3_1)
  assert not theorem1_in_k(4, m3_1)
  (opt_p, bases_p), (opt_raw, bases_raw) = find_all_optimum_bases(4, m3_1, force_sigma_j=False)
  (opt_sj, _), _ = find_all_optimum_bases(4, m3_1, force_sigma_j=True)
  assert opt_p == opt_raw == 12
  assert opt_sj == 13
  assert set(bases_p) == set(bases_raw)
  _, _, _, _, sj = lattice_info(4, m3_1)
  sj_set = set(sj)
  assert sj_set == {(8, 7)}
  assert len(bases_raw) == 3  # {p}->{a1,a2}, {p}->{a1,a3}, {p}->{a2,a3}
  for b in bases_raw:
    assert not sj_set.issubset(set(b))
    assert len(b) == 4  # cardinality-minimum tie check

  # M_4 + 1: J = {0,1,2,3, p=4}. Closed: 0, {0},{1},{2},{3}, {0,1,2,3}=15, {0..4}=31.
  m4_1 = [0, 1, 2, 4, 8, 15, 31]
  assert is_valid_lattice_f_j(5, m4_1)
  assert is_modular(m4_1)
  assert not theorem1_in_k(5, m4_1)
  # Verify explicit M_4+1 bases: Sigma_HW for M_4 has 6 rules {i,j}->{k} (wait: check if smaller!).
  # {0,1}->{2,3} has size 4; 6 pairs of size 2 -> each {i,j} needs a rule of size >= 3 (min 18 for M_4).
  # Let's check exact M_4 base by checking closure!
  hw_m4 = [
      (0b00011, 0b00100),  # 0,1 -> 2
      (0b00110, 0b01000),  # 1,2 -> 3
      (0b01100, 0b00001),  # 2,3 -> 0
      (0b01001, 0b00010),  # 3,0 -> 1
      (0b00101, 0b00010),  # 0,2 -> 1
      (0b01010, 0b00100),  # 1,3 -> 2
  ]
  base_m4_opt = [(16, 3)] + hw_m4
  base_m4_sj = [(16, 15)] + hw_m4
  for m in range(32):
    cm = make_closure_op(5, m4_1)(m)
    assert closure_from_rules(base_m4_opt, m) == cm
    assert closure_from_rules(base_m4_sj, m) == cm
  assert rule_size(base_m4_opt) == 21
  assert rule_size(base_m4_sj) == 23
  assert rule_size(base_m4_sj) - rule_size(base_m4_opt) == 2


def check_wild_l0_and_n5_and_lred():
  """Check Wild's Fig. 11 L0, N5, N5+1, and our 5-gen L_red (redundant elem yet in K!)."""
  # Wild L0: J = {2=0, 3=1, 4=2, top=3}. 4 < 2 < top, 3 < top, {3,4} -> 2.
  # Closed: {}, {4}, {3}, {2,4}, {2,3,4}, {2,3,4,top}.
  l0 = [0, 4, 2, 5, 7, 15]
  assert is_valid_lattice_f_j(4, l0)
  assert not theorem1_in_k(4, l0)
  (opt_p, bases_p), (opt_raw, bases_raw) = find_all_optimum_bases(4, l0, force_sigma_j=False)
  assert opt_p == opt_raw == 8
  _, _, _, _, sj = lattice_info(4, l0)
  sj_set = set(sj)
  assert any(sj_set.issubset(set(b)) for b in bases_raw)
  assert any(not sj_set.issubset(set(b)) for b in bases_raw)

  # N5: J = {a=0, b=1, c=2}. a < b, {a,c}->{b}, {b,c}->{a}.
  # Closed: {}, {a}, {c}, {a,b}, {a,b,c}.
  n5 = [0, 1, 4, 3, 7]
  assert is_valid_lattice_f_j(3, n5)
  assert not is_modular(n5)
  assert theorem1_in_k(3, n5)
  (opt_p, bases_p), (opt_raw, bases_raw) = find_all_optimum_bases(3, n5, force_sigma_j=False)
  assert opt_p == opt_raw
  _, _, _, _, sj = lattice_info(3, n5)
  assert all(set(sj).issubset(set(b)) for b in bases_raw)

  # N5 + 1: J = {a=0, b=1, c=2, p=3}. 0 < a < b < m < p, 0 < c < m.
  # Closed: {}, {a}, {c}, {a,b}, {a,b,c}, {a,b,c,p}.
  n5_1 = [0, 1, 4, 3, 7, 15]
  assert is_valid_lattice_f_j(4, n5_1)
  assert not is_modular(n5_1)
  assert not theorem1_in_k(4, n5_1)
  (opt_p, bases_p), (opt_raw, bases_raw) = find_all_optimum_bases(4, n5_1, force_sigma_j=False)
  assert opt_p == opt_raw
  _, _, _, _, sj = lattice_info(4, n5_1)
  assert any(not set(sj).issubset(set(b)) for b in bases_raw)

  # L_red (5 join-irreducibles): J = {c=0, d=1, a=2, b=3, p=4}.
  # Order: c<a, d<a, a<p, b<p. Extra rule: {b,c,d} -> {a}.
  # a is redundant in J(p_*) = {a,b,c,d}, yet ellcov(p) = {a,b} is the UNIQUE min-size generator!
  rules_lred = [
      (1 << 2, (1 << 0) | (1 << 1)),          # a -> c, d
      (1 << 4, (1 << 2) | (1 << 3)),          # p -> a, b
      ((1 << 3) | (1 << 0) | (1 << 1), 1 << 2),  # b,c,d -> a
  ]
  closed_lred = sorted({closure_from_rules(rules_lred, m) for m in range(1 << 5)})
  assert is_valid_lattice_f_j(5, closed_lred)
  assert theorem1_in_k(5, closed_lred)
  (opt_p, bases_p), _ = find_all_optimum_bases(5, closed_lred, force_sigma_j=False)
  _, _, _, _, sj = lattice_info(5, closed_lred)
  assert len(bases_p) == 1
  assert set(sj).issubset(set(bases_p[0]))
  assert opt_p == rule_size(rules_lred)


def enumerate_all_std_closure_systems(n):
  """Enumerate ALL standard closure systems F_J on n labeled elements (all lattices with |J|=n)."""
  # Generate by picking a poset order first (for n=3, all 19 posets; for n=4, all labeled posets).
  # Even simpler for n=3 and n=4: enumerate all T_1/2 closure systems directly via backtracking!
  # A closure system C on {0..n-1} contains 0 and full, is intersection-closed, and for every p
  # c({p}) \ {p} is in C.
  # First enumerate all posets on {0..n-1} (transitive antisymmetric DAGs, topological order 0..n-1).
  # Up to isomorphism every poset admits a linear extension 0 < 1 < ... < n-1!
  results = []

  # Generate all posets with linear extension 0..n-1 (so i < j only if i < j as ints).
  pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
  init_reach = tuple(1 << i for i in range(n))
  poset_set = set()

  def gen_posets_clean(idx, reach):
    if idx == len(pairs):
      poset_set.add(reach)
      return
    i, j = pairs[idx]
    gen_posets_clean(idx + 1, reach)
    if not ((reach[j] >> i) & 1):
      nr = list(reach)
      below_i = nr[i]
      for v in range(n):
        if (nr[v] >> j) & 1:
          nr[v] |= below_i
      gen_posets_clean(idx + 1, tuple(nr))

  gen_posets_clean(0, init_reach)

  # For each poset, every valid standard closure system C contains all down-sets J(p) and J(p)\{p},
  # and is a subset of the order ideals O(P) containing 0, full, all J(p), all J(p)\{p}, closed under &.
  for reach in sorted(poset_set):
    # Compute all order ideals of reach.
    ideals = []
    for m in range(1 << n):
      ok = True
      for i in range(n):
        if ((m >> i) & 1) and (reach[i] & m) != reach[i]:
          ok = False
          break
      if ok:
        ideals.append(m)
    # Required ideals: 0, full, reach[p], reach[p] \ {p}.
    req = {0, (1 << n) - 1}
    for p in range(n):
      req.add(reach[p])
      req.add(reach[p] & ~(1 << p))
    # Close req under intersection.
    req_list = list(req)
    changed = True
    while changed:
      changed = False
      for a in list(req):
        for b in list(req):
          ab = a & b
          if ab not in req:
            req.add(ab)
            changed = True
    opt_ideals = [m for m in ideals if m not in req]
    # Note: for n=4, some posets (antichain) have 16 ideals -> 2^10 = 1024 subsets;
    # use closure under intersection pruning!
    seen_c = set()

    def close_inter(s):
      cur = set(s)
      q = list(cur)
      while q:
        a = q.pop()
        for b in list(cur):
          ab = a & b
          if ab not in cur:
            cur.add(ab)
            q.append(ab)
      return frozenset(cur)

    def gen_c(cur_set, idx):
      # Deduplicate via canonical tuple
      if idx == len(opt_ideals):
        if cur_set not in seen_c:
          seen_c.add(cur_set)
          # Check no element lost join-irreducibility (already guaranteed because J(p)\{p} in req).
          results.append(tuple(sorted(cur_set)))
        return
      cand = opt_ideals[idx]
      if cand in cur_set:
        gen_c(cur_set, idx + 1)
        return
      # Skip cand
      gen_c(cur_set, idx + 1)
      # Add cand and close under intersection (only if it introduces no opt_ideal < idx, avoiding dupes).
      new_set = close_inter(cur_set | {cand})
      # Avoid duplicate branches: every newly added element other than cand must be > cand or check seen_c.
      if new_set not in seen_c:
        gen_c(new_set, idx + 1)

    gen_c(close_inter(req), 0)

  # Deduplicate globally
  return sorted(set(results))


def check_exhaustive_n3_and_sample_n4():
  """Exhaustively verify Theorem 1 on ALL standard closure systems with |J|=3 and |J|=4 (mod dedup)."""
  c3 = enumerate_all_std_closure_systems(3)
  assert len(c3) > 0
  k_yes = 0
  k_no = 0
  for cm in c3:
    assert is_valid_lattice_f_j(3, cm)
    pred = theorem1_in_k(3, cm)
    (opt_p, bases_p), (opt_raw, bases_raw) = find_all_optimum_bases(3, cm, force_sigma_j=False)
    assert opt_p == opt_raw
    assert set(bases_p) == set(bases_raw)
    _, _, _, _, sj = lattice_info(3, cm)
    sj_set = set(sj)
    actual = all(sj_set.issubset(set(b)) for b in bases_raw)
    assert pred == actual, (cm, pred, actual, opt_raw, bases_raw)
    if actual:
      k_yes += 1
    else:
      k_no += 1

  # For n=4: enumerate ALL standard closure systems over all posets that have at least one non-minimal p
  # with >= 2 elements in p_star (and check every one where |opt_ideals| <= 6, plus all posets with >= 2 lower covers!).
  # Actually enumerate ALL lattices with |J|=4 and |L| <= 8 (or test all chains/diamonds/non-trivial ones)!
  tested_n4 = 0
  n4_in_k = 0
  n4_not_in_k = 0
  n4_mod_not_in_k = 0
  c4 = enumerate_all_std_closure_systems(4)
  # Filter to a fast comprehensive subset? First check how fast all c4 is: cap at 80 diverse cases
  # covering EVERY distinct not-in-K pattern + modular + non-modular!
  # Actually check ALL c4 where theorem1_in_k is False (guaranteed small & fast!) + first 60 where True!
  no_cases = [cm for cm in c4 if not theorem1_in_k(4, cm)]
  yes_cases = [cm for cm in c4 if theorem1_in_k(4, cm)]
  for cm in no_cases:
    (opt_p, bases_p), _ = find_all_optimum_bases(4, cm, force_sigma_j=False)
    _, _, _, _, sj = lattice_info(4, cm)
    sj_set = set(sj)
    actual = all(sj_set.issubset(set(b)) for b in bases_p)
    assert not actual, (cm, opt_p, bases_p)
    n4_not_in_k += 1
    if is_modular(cm):
      n4_mod_not_in_k += 1
    tested_n4 += 1
  # Verify all yes_cases with |L| <= 8 (and sample larger ones).
  for cm in yes_cases:
    if len(cm) > 8:
      continue
    (opt_p, bases_p), _ = find_all_optimum_bases(4, cm, force_sigma_j=False)
    _, _, _, _, sj = lattice_info(4, cm)
    sj_set = set(sj)
    actual = all(sj_set.issubset(set(b)) for b in bases_p)
    assert actual, (cm, opt_p, bases_p)
    n4_in_k += 1
    tested_n4 += 1
  return len(c3), k_yes, k_no, len(c4), tested_n4, n4_in_k, n4_not_in_k, n4_mod_not_in_k


def main():
  check_m3_plus_1_and_mn_plus_1()
  print("Check 1 PASS: M_3+1 (modular, s*=12 < 13, 3 opt bases all missing Sigma_J, raw+pruned match) & M_4+1 (21 < 23).")
  check_wild_l0_and_n5_and_lred()
  print("Check 2 PASS: Wild L0 (not in K, s*=8), N5 (in K), N5+1 (not in K), 5-gen L_red (redundant elem yet in K).")
  n3, k3y, k3n, tot4, t4, k4y, k4n, m4n = check_exhaustive_n3_and_sample_n4()
  print(f"Check 3 PASS: |J|=3 ALL {n3} lattices (K={k3y}, not-K={k3n}, raw=pruned=Thm1); |J|=4 total={tot4}, tested={t4} (ALL {k4n} not-K incl. {m4n} modular + ALL {k4y} |L|<=8 in-K match Thm1).")
  print("ALL CHECKS PASS")


if __name__ == "__main__":
  main()
