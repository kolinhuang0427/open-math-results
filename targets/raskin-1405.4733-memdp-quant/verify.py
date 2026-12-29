"""Exact zero-float verifier for raskin-1405.4733-memdp-quant."""

from fractions import Fraction
from itertools import product
import math


def check_lemma_hardness_epsilon_counterexample():
  """Check Proposition 3: v = (4, 9) refutes Lemma lemma:hardness-epsilon as stated."""
  v = (4, 9)
  big_v = v[0] * v[1]
  sqrt_v = math.isqrt(big_v)
  assert sqrt_v * sqrt_v == big_v
  w_big = Fraction(1, big_v)
  sqrt_w = Fraction(1, sqrt_v)
  eps = Fraction(1, 72)
  orig_bound = Fraction(1, 4) * sqrt_w
  assert eps < orig_bound  # 1/72 < 1/24

  # Pure strategies in (a, b)^2: in M1, 'a' pays 1/v_i and 'b' pays 1; reversed in M2.
  pure = {}
  for pi in product(("a", "b"), repeat=2):
    p1 = Fraction(1, 1)
    p2 = Fraction(1, 1)
    for idx, act in enumerate(pi):
      if act == "a":
        p1 *= Fraction(1, v[idx])
      else:
        p2 *= Fraction(1, v[idx])
    pure[pi] = (p1, p2)
    assert p1 != sqrt_w or p2 != sqrt_w

  # Behavioral strategy: s1 -> a:1/2, b:1/2; after a play b; after b play a.
  # Induces weights lam(a,b) = 1/2, lam(b,a) = 1/2.
  p1_sigma = Fraction(1, 2) * pure[("a", "b")][0] + Fraction(1, 2) * pure[("b", "a")][0]
  p2_sigma = Fraction(1, 2) * pure[("a", "b")][1] + Fraction(1, 2) * pure[("b", "a")][1]
  assert p1_sigma == Fraction(13, 72)
  assert p2_sigma == Fraction(13, 72)
  d1 = p1_sigma - sqrt_w
  d2 = p2_sigma - sqrt_w
  assert d1 == Fraction(1, 72) and d2 == Fraction(1, 72)
  assert -sqrt_w <= d1 <= eps and -sqrt_w <= d2 <= eps

  # Confirm author's claimed bound sqrt(W)/(1+sqrt(W)) fails while fixed W/(1+sqrt(W)) holds.
  claimed_min_gap = sqrt_w * Fraction(1, 1)
  denom_1pw = Fraction(1, 1) + sqrt_w
  claimed_min_gap = Fraction(sqrt_w.numerator, sqrt_w.denominator) * Fraction(
      denom_1pw.denominator, denom_1pw.numerator
  )
  fixed_min_gap = w_big * Fraction(denom_1pw.denominator, denom_1pw.numerator)
  actual_min_gap = min(abs(p1 - sqrt_w) for p1, _ in pure.values())
  assert claimed_min_gap == Fraction(1, 7)
  assert fixed_min_gap == Fraction(1, 42)
  assert actual_min_gap == Fraction(1, 18)
  assert actual_min_gap < claimed_min_gap
  assert actual_min_gap >= fixed_min_gap

  fixed_eps_bound = Fraction(1, 2) * w_big * sqrt_w * Fraction(denom_1pw.denominator, denom_1pw.numerator)
  assert fixed_eps_bound == Fraction(1, 504)
  assert eps >= fixed_eps_bound


def brute_subset_sum_count(a, target):
  cnt = 0
  n = len(a)
  for bits in product((0, 1), repeat=n):
    if sum(a[i] for i in range(n) if bits[i] == 1) == target:
      cnt += 1
  return cnt


def eval_tv_memdp_exact(weights):
  """Exact P1, P2, d_TV, optimal pure strategy for the gadget M_c."""
  m = len(weights)
  big_a = max(weights)
  big_m = (1 << (m + 2)) * (m * big_a) * (m * big_a)
  p1_list = []
  p2_list = []
  s_list = []
  for y in product((0, 1), repeat=m):
    num1 = 1
    num2 = 1
    sc = 0
    for i in range(m):
      tau = (2 * y[i] - 1) * weights[i]
      num1 *= big_m + tau
      num2 *= big_m - tau
      sc += tau
    denom = (2 * big_m) ** m
    p1 = Fraction(num1, denom)
    p2 = Fraction(num2, denom)
    p1_list.append(p1)
    p2_list.append(p2)
    s_list.append(sc)
    assert sc != 0
    assert (sc & 1) == 1
    assert (p1 > p2) == (sc > 0)

  # Symmetry P1(1-y) = P2(y) and unit sums.
  total = 1 << m
  for idx in range(total):
    assert p1_list[idx] == p2_list[total - 1 - idx]
  assert sum(p1_list) == Fraction(1, 1)
  assert sum(p2_list) == Fraction(1, 1)

  # Optimal pure strategy sigma*: e1 iff P1(y) > P2(y).
  p1_opt = sum(p1_list[idx] for idx in range(total) if p1_list[idx] > p2_list[idx])
  p2_opt = sum(p2_list[idx] for idx in range(total) if p1_list[idx] < p2_list[idx])
  dtv = Fraction(1, 2) * sum(abs(p1_list[idx] - p2_list[idx]) for idx in range(total))
  assert p1_opt == p2_opt
  assert p1_opt == Fraction(1, 2) * (Fraction(1, 1) + dtv)

  f_exact = sum(sc for sc in s_list if sc > 0)
  scaled_dtv = (1 << (m - 1)) * big_m * dtv
  assert abs(scaled_dtv - f_exact) < Fraction(1, 4)

  # Recover F(c) strictly via binary search on threshold oracle opt >= alpha_K.
  lo = 1
  hi = (1 << (m - 1)) * m * big_a
  while lo < hi:
    mid = (lo + hi + 1) // 2
    alpha_k = Fraction((1 << m) * big_m + 2 * mid - 1, (1 << (m + 1)) * big_m)
    assert Fraction(1, 2) < alpha_k < Fraction(1, 1)
    assert p1_opt != alpha_k  # strict gap guarantees >= and > agree
    if p1_opt >= alpha_k:
      lo = mid
    else:
      hi = mid - 1
  assert lo == f_exact
  return lo


def check_subset_sum_reduction():
  """Check Theorem 1: exact #Subset-Sum recovery via TV-MEMDP threshold oracle."""
  instances = [
      ((1, 2, 3), 3),        # t=0, count=2
      ((2, 2, 4), 4),        # t=0, count=2
      ((1, 2, 4, 5), 6),     # t=0, count=2
      ((1, 2, 3, 4), 6),     # t=2 (even >0), count=2
      ((1, 3, 4, 6), 9),     # t=4 (even >0), count=1
      ((2, 3, 5), 6),        # t=2 (even >0), count=0
      ((1, 2, 4), 4),        # t=1 (odd >0), count=0
      ((1, 2, 4), 5),        # t=3 (odd >0), count=1
      ((1, 2, 3, 5), 6),     # t=1 (odd >0), count=2
      ((1, 2, 3, 4), 3),     # t=-4 (<0, flip), count=2
  ]
  for a, target in instances:
    expected = brute_subset_sum_count(a, target)
    big_u = sum(a)
    t = 2 * target - big_u
    if t < 0:
      t = -t
    base_w = tuple(4 * x for x in a)
    if t == 0:
      f1 = eval_tv_memdp_exact(base_w + (1,))
      f3 = eval_tv_memdp_exact(base_w + (3,))
      assert (f3 - f1) % 2 == 0
      recovered = (f3 - f1) // 2
    else:
      f_m1 = eval_tv_memdp_exact(base_w + (4 * t - 1,))
      f_p1 = eval_tv_memdp_exact(base_w + (4 * t + 1,))
      f_p3 = eval_tv_memdp_exact(base_w + (4 * t + 3,))
      diff2 = f_p3 - 2 * f_p1 + f_m1
      assert diff2 % 2 == 0
      recovered = diff2 // 2
    assert recovered == expected, (a, target, recovered, expected)


def build_product_partition_memdp(v):
  """Raskin-Sankur Product-Partition gadget as an acyclic 2-env MEMDP."""
  n = len(v)
  # Transitions: state -> action -> list of (next_state, Fraction(p1), Fraction(p2))
  trans = {}
  for i in range(n):
    s = f"s{i}"
    sn = f"s{i + 1}"
    p = Fraction(1, v[i])
    q = Fraction(1, 1) - p
    trans[s] = {
        "a": [(sn, p, Fraction(1, 1)), ("bot", q, Fraction(0, 1))],
        "b": [(sn, Fraction(1, 1), p), ("bot", Fraction(0, 1), q)],
    }
  targets = {f"s{n}"}
  sinks = {"bot"}
  return "s0", trans, targets, sinks


def build_env_eliminating_cyclic_union_memdp():
  """Each M_i is individually acyclic (except T/bot), while union graph has cycle s1<->s2."""
  trans = {
      "s0": {
          "go": [
              ("s1", Fraction(1, 2), Fraction(0, 1)),
              ("s2", Fraction(0, 1), Fraction(1, 2)),
              ("s3", Fraction(1, 2), Fraction(1, 2)),
          ]
      },
      # s1 -> s2 exists only in M1; s2 -> s1 exists only in M2.
      "s1": {
          "x": [("s2", Fraction(1, 1), Fraction(0, 1)), ("T", Fraction(0, 1), Fraction(1, 1))],
          "y": [("T", Fraction(1, 2), Fraction(1, 2)), ("bot", Fraction(1, 2), Fraction(1, 2))],
      },
      "s2": {
          "x": [("s1", Fraction(0, 1), Fraction(1, 1)), ("T", Fraction(1, 1), Fraction(0, 1))],
          "y": [("T", Fraction(2, 3), Fraction(1, 3)), ("bot", Fraction(1, 3), Fraction(2, 3))],
      },
      "s3": {
          "left": [("T", Fraction(3, 4), Fraction(1, 4)), ("bot", Fraction(1, 4), Fraction(3, 4))],
          "right": [("T", Fraction(1, 4), Fraction(3, 4)), ("bot", Fraction(3, 4), Fraction(1, 4))],
      },
  }
  return "s0", trans, {"T"}, {"bot"}


def build_small_tv_memdp():
  """Small symmetric TV gadget with w=(4, 4, 1) and M=8 (pure strategy test)."""
  trans = {}
  w = (4, 4, 1)
  big_m = 16
  for i, wi in enumerate(w):
    p1h = Fraction(big_m + wi, 2 * big_m)
    p1t = Fraction(big_m - wi, 2 * big_m)
    trans[f"s{i}"] = {
        "a": [(f"h{i}", p1h, p1t), (f"t{i}", p1t, p1h)]
    }
    trans[f"h{i}"] = {"a": [(f"s{i + 1}", Fraction(1, 1), Fraction(1, 1))]}
    trans[f"t{i}"] = {"a": [(f"s{i + 1}", Fraction(1, 1), Fraction(1, 1))]}
  trans[f"s{len(w)}"] = {
      "e1": [("T", Fraction(1, 1), Fraction(0, 1)), ("bot", Fraction(0, 1), Fraction(1, 1))],
      "e2": [("T", Fraction(0, 1), Fraction(1, 1)), ("bot", Fraction(1, 1), Fraction(0, 1))],
  }
  return "s0", trans, {"T"}, {"bot"}


def common_denom(trans):
  d_val = 1
  for act_map in trans.values():
    for edges in act_map.values():
      for _, p1, p2 in edges:
        d_val = math.lcm(d_val, p1.denominator, p2.denominator)
  return d_val


def enumerate_pure_points(s0, trans, targets, sinks, max_depth):
  """Enumerate all pure history-dependent strategy payoff vectors (p1, p2)."""
  def rec(s, r, e1_ok, e2_ok):
    if s in targets:
      return {(Fraction(1, 1) if e1_ok else Fraction(0, 1), Fraction(1, 1) if e2_ok else Fraction(0, 1))}
    if s in sinks or r == 0 or s not in trans or (not e1_ok and not e2_ok):
      return {(Fraction(0, 1), Fraction(0, 1))}
    pts = set()
    for edges in trans[s].values():
      child_sets = []
      edge_probs = []
      for t, p1, p2 in edges:
        c1 = e1_ok and p1 > 0
        c2 = e2_ok and p2 > 0
        if not c1 and not c2:
          continue
        child_sets.append(rec(t, r - 1, c1, c2))
        edge_probs.append((p1 if e1_ok else Fraction(0, 1), p2 if e2_ok else Fraction(0, 1)))
      if not child_sets:
        pts.add((Fraction(0, 1), Fraction(0, 1)))
        continue
      for combo in product(*child_sets):
        v1 = sum(edge_probs[j][0] * combo[j][0] for j in range(len(combo)))
        v2 = sum(edge_probs[j][1] * combo[j][1] for j in range(len(combo)))
        pts.add((v1, v2))
    return pts

  return list(rec(s0, max_depth, True, True))


def bellman_integer_f(s0, trans, targets, sinks, u1, u2, big_d, max_depth):
  """Exact integer recursion F(s, w1, w2, r) from Theorem 2."""
  int_trans = {}
  for s, act_map in trans.items():
    int_trans[s] = {}
    for a, edges in act_map.items():
      int_trans[s][a] = [
          (t, p1.numerator * (big_d // p1.denominator), p2.numerator * (big_d // p2.denominator))
          for t, p1, p2 in edges
      ]

  def rec(s, w1, w2, r):
    if s in targets:
      return (big_d ** r) * (w1 + w2)
    if s in sinks or r == 0 or (w1 == 0 and w2 == 0) or s not in int_trans:
      return 0
    best = 0
    for edges in int_trans[s].values():
      total = 0
      for t, n1, n2 in edges:
        nw1 = w1 * n1
        nw2 = w2 * n2
        if nw1 == 0 and nw2 == 0:
          continue
        total += rec(t, nw1, nw2, r - 1)
      if total > best:
        best = total
    return best

  return rec(s0, u1, u2, max_depth)


def pareto_normals(int_pts):
  """Exact upper-right Pareto frontier edge normals + axis normals (Theorem 2 Claim 2.2)."""
  # Sort by x ascending, y descending; keep strictly decreasing y.
  sorted_pts = sorted(set(int_pts), key=lambda p: (p[0], -p[1]))
  pareto = []
  for pt in sorted_pts:
    if pareto and pareto[-1][0] == pt[0]:
      continue
    while pareto and pareto[-1][1] <= pt[1]:
      pareto.pop()
    # Remove non-convex interior points (cross product >= 0 means colinear or below hull).
    while len(pareto) >= 2:
      a, b, c = pareto[-2], pareto[-1], pt
      # (b-a) x (c-a) >= 0 means b is on or below segment [a, c]
      cross = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
      if cross >= 0:
        pareto.pop()
      else:
        break
    pareto.append(pt)
  normals = [(1, 0), (0, 1)]
  for i in range(len(pareto) - 1):
    vj, vk = pareto[i], pareto[i + 1]
    u1 = vj[1] - vk[1]
    u2 = vk[0] - vj[0]
    assert u1 > 0 and u2 > 0
    g = math.gcd(u1, u2)
    normals.append((u1 // g, u2 // g))
  return pareto, normals


def check_point_in_dominated_hull(pareto, a1, a2):
  """Exact check whether (a1, a2) is dominated by Conv(pareto) using Fraction."""
  if a1 > pareto[-1][0] or a2 > pareto[0][1]:
    return False
  if a1 <= pareto[0][0]:
    return a2 <= pareto[0][1]
  for i in range(len(pareto) - 1):
    vj, vk = pareto[i], pareto[i + 1]
    if vj[0] <= a1 <= vk[0]:
      # Check a2 <= vj.y + (vk.y - vj.y) * (a1 - vj.x) / (vk.x - vj.x)
      return (a2 - vj[1]) * (vk[0] - vj[0]) <= (vk[1] - vj[1]) * (a1 - vj[0])
  return False


def check_pspace_theorem():
  """Check Theorem 2: F(s0, u1, u2, d) exactness & Pareto normal separation."""
  memdps = [
      ("pp_4_9", build_product_partition_memdp((4, 9)), 2),
      ("pp_2_2_4", build_product_partition_memdp((2, 2, 4)), 3),
      ("cyc_union", build_env_eliminating_cyclic_union_memdp(), 6),
      ("small_tv", build_small_tv_memdp(), 6),
  ]
  for name, (s0, trans, targets, sinks), max_depth in memdps:
    big_d = common_denom(trans)
    scale = big_d ** max_depth
    pts = enumerate_pure_points(s0, trans, targets, sinks, max_depth)
    int_pts = []
    for p1, p2 in pts:
      n1 = p1 * scale
      n2 = p2 * scale
      assert n1.denominator == 1 and n2.denominator == 1
      int_pts.append((n1.numerator, n2.numerator))
    pareto, normals = pareto_normals(int_pts)
    for u1, u2 in normals:
      f_val = bellman_integer_f(s0, trans, targets, sinks, u1, u2, big_d, max_depth)
      exp_max = max(u1 * x + u2 * y for x, y in int_pts)
      assert f_val == exp_max, (name, (u1, u2), f_val, exp_max)
    # Test Claim 2.2 separation on a grid around the Pareto frontier.
    sample_xs = {0, pareto[0][0], pareto[-1][0], pareto[-1][0] + 1}
    sample_ys = {0, pareto[-1][1], pareto[0][1], pareto[0][1] + 1}
    for i in range(len(pareto) - 1):
      mid_x = (pareto[i][0] + pareto[i + 1][0]) // 2
      mid_y = (pareto[i][1] + pareto[i + 1][1]) // 2
      sample_xs.add(mid_x)
      sample_ys.update((mid_y, mid_y + 1, mid_y - 1 if mid_y > 0 else 0))
    for a1 in sample_xs:
      for a2 in sample_ys:
        feasible = check_point_in_dominated_hull(pareto, a1, a2)
        sep_holds = all(
            bellman_integer_f(s0, trans, targets, sinks, u1, u2, big_d, max_depth)
            >= u1 * a1 + u2 * a2
            for u1, u2 in normals
        )
        assert feasible == sep_holds, (name, (a1, a2), feasible, sep_holds)

  # Specifically verify Product-Partition (4, 9) NO vs (2, 2, 4) YES at (1 - sqrt(W), 1 - sqrt(W)) for reaching bot.
  s0, trans, _, _ = build_product_partition_memdp((4, 9))
  big_d = common_denom(trans)
  scale = big_d ** 2
  pareto, normals = pareto_normals([
      ((p1 * scale).numerator, (p2 * scale).numerator)
      for p1, p2 in enumerate_pure_points(s0, trans, {"bot"}, {"s2"}, 2)
  ])
  thr = Fraction(5, 6) * scale
  assert thr.denominator == 1
  assert not check_point_in_dominated_hull(pareto, thr.numerator, thr.numerator)
  assert any(
      bellman_integer_f(s0, trans, {"bot"}, {"s2"}, u1, u2, big_d, 2) < (u1 + u2) * thr.numerator
      for u1, u2 in normals
  )

  s0, trans, _, _ = build_product_partition_memdp((2, 2, 4))
  big_d = common_denom(trans)
  scale = big_d ** 3
  pareto, normals = pareto_normals([
      ((p1 * scale).numerator, (p2 * scale).numerator)
      for p1, p2 in enumerate_pure_points(s0, trans, {"bot"}, {"s3"}, 3)
  ])
  thr = Fraction(3, 4) * scale
  assert thr.denominator == 1
  assert check_point_in_dominated_hull(pareto, thr.numerator, thr.numerator)
  assert all(
      bellman_integer_f(s0, trans, {"bot"}, {"s3"}, u1, u2, big_d, 3) >= (u1 + u2) * thr.numerator
      for u1, u2 in normals
  )


def main():
  check_lemma_hardness_epsilon_counterexample()
  print("Check 1 PASS: v=(4,9), eps=1/72 < sqrt(W)/4=1/24 refutes Lemma hardness-epsilon (fix: < 1/504).")
  check_subset_sum_reduction()
  print("Check 2 PASS: #Subset-Sum -> symmetric d_TV MEMDP exact recovery verified on 10 instances (t=0, even>0, odd>0, <0).")
  check_pspace_theorem()
  print("Check 3 PASS: exact integer Bellman F(s,w,r) & Pareto-normal separation verified on 4 acyclic MEMDPs (incl. union-cycle & PP gadgets).")
  print("ALL CHECKS PASS")


if __name__ == "__main__":
  main()
