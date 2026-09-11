"""
Oracle BY-HAND mirror, prime_gap_cramer_model_20260523.
Math-mode active. Pure computation, no external calls.

Substrate: maximal-prime-gap record table (OEIS A002386 starting prime, A005250 gap size).
  - Records 1..30 (gaps 1..282, p up to 4.36e8): VERIFIED IN-SESSION by sieve to 10^9.
  - Records 31..64 (gaps 288..1132, p up to 1.69e15): cited from OEIS, tagged.

Measurement: regression slope and ratio analysis of g vs (log p)^2.
Question:    over the full computational range, is the slope CONSISTENT with eventual
             convergence to Granville's 2e^-gamma ≈ 1.123, or STUCK in a tight band?
"""
import math

# ---- Records ---------------------------------------------------------------
# format: (gap g, starting prime p, provenance)
RECORDS = [
    (1, 2, 'sieve'),
    (2, 3, 'sieve'),
    (4, 7, 'sieve'),
    (6, 23, 'sieve'),
    (8, 89, 'sieve'),
    (14, 113, 'sieve'),
    (18, 523, 'sieve'),
    (20, 887, 'sieve'),
    (22, 1129, 'sieve'),
    (34, 1327, 'sieve'),
    (36, 9551, 'sieve'),
    (44, 15683, 'sieve'),
    (52, 19609, 'sieve'),
    (72, 31397, 'sieve'),
    (86, 155921, 'sieve'),
    (96, 360653, 'sieve'),
    (112, 370261, 'sieve'),
    (114, 492113, 'sieve'),
    (118, 1349533, 'sieve'),
    (132, 1357201, 'sieve'),
    (148, 2010733, 'sieve'),
    (154, 4652353, 'sieve'),
    (180, 17051707, 'sieve'),
    (210, 20831323, 'sieve'),
    (220, 47326693, 'sieve'),
    (222, 122164747, 'sieve'),
    (234, 189695659, 'sieve'),
    (248, 191912783, 'sieve'),
    (250, 387096133, 'sieve'),
    (282, 436273009, 'sieve'),
    # records past 10^9: cited from OEIS A002386 / A005250
    (288, 1294268491, 'oeis'),
    (292, 1453168141, 'oeis'),
    (320, 2300942549, 'oeis'),
    (336, 3842610773, 'oeis'),
    (354, 4302407359, 'oeis'),
    (382, 10726904659, 'oeis'),
    (384, 20678048297, 'oeis'),
    (394, 22367084959, 'oeis'),
    (456, 25056082087, 'oeis'),
    (464, 42652618343, 'oeis'),
    (468, 127976334671, 'oeis'),
    (474, 182226896239, 'oeis'),
    (486, 241160624143, 'oeis'),
    (490, 297501075799, 'oeis'),
    (500, 303371455241, 'oeis'),
    (514, 304599508537, 'oeis'),
    (516, 416608695821, 'oeis'),
    (532, 461690510011, 'oeis'),
    (534, 614487453523, 'oeis'),
    (540, 738832927927, 'oeis'),
    (582, 1346294310749, 'oeis'),
    (588, 1408695493609, 'oeis'),
    (602, 1968188556461, 'oeis'),
    (652, 2614941710599, 'oeis'),
    (674, 7177162611713, 'oeis'),
    (716, 13829048559701, 'oeis'),
    (766, 19581334192423, 'oeis'),
    (778, 42842283925351, 'oeis'),
    (804, 90874329411493, 'oeis'),
    (806, 171231342420521, 'oeis'),
    (906, 218209405436543, 'oeis'),
    (916, 1189459969825483, 'oeis'),
    (924, 1686994940955803, 'oeis'),
    (1132, 1693182318746371, 'oeis'),
]

EULER_GAMMA = 0.5772156649015329
GRANVILLE = 2.0 * math.exp(-EULER_GAMMA)  # ≈ 1.1229189 (CORRECTED — was 2/e^-γ which is 3.56)
assert abs(GRANVILLE - 1.1229189) < 1e-6, "Granville constant mis-derived"
print(f"Granville constant 2 e^-gamma = {GRANVILLE:.6f}\n")

# ---- helper ----------------------------------------------------------------
def regress(pairs):
    """OLS slope/intercept of y on x. pairs = list of (x,y)."""
    n = len(pairs)
    if n < 2:
        return None
    sx = sum(x for x,_ in pairs)
    sy = sum(y for _,y in pairs)
    mx = sx / n
    my = sy / n
    num = sum((x-mx)*(y-my) for x,y in pairs)
    den = sum((x-mx)**2     for x,_ in pairs)
    if den == 0:
        return None
    slope = num/den
    intercept = my - slope*mx
    # R^2
    sst = sum((y-my)**2 for _,y in pairs)
    ssr = sum((y - (slope*x + intercept))**2 for x,y in pairs)
    r2 = 1 - ssr/sst if sst > 0 else None
    return slope, intercept, r2

# ---- (a) global regression over ALL records --------------------------------
print("=" * 78)
print("(a) GLOBAL regression β̂ over ALL records (k=1..%d)" % len(RECORDS))
print("=" * 78)
all_pairs = [(math.log(p)**2, g) for g, p, _ in RECORDS]
slope, intercept, r2 = regress(all_pairs)
print(f"  β̂  (slope of g on (log p)^2)  = {slope:8.6f}")
print(f"  α̂  (intercept)                = {intercept:8.4f}")
print(f"  R²                             = {r2:8.6f}")
print(f"  β̂ / Granville (1.1229)         = {slope/GRANVILLE:8.4f}")
print(f"  Granville − β̂                  = {GRANVILLE - slope:8.4f}  (deficit)")

# ---- (b) sieve-only regression (provenance audit) --------------------------
print()
print("=" * 78)
print("(b) SIEVE-ONLY regression β̂ (records 1..30, p ≤ 10^9, all in-session verified)")
print("=" * 78)
sieve_pairs = [(math.log(p)**2, g) for g, p, src in RECORDS if src == 'sieve']
slope_s, intercept_s, r2_s = regress(sieve_pairs)
print(f"  β̂_sieve                       = {slope_s:8.6f}")
print(f"  α̂_sieve                       = {intercept_s:8.4f}")
print(f"  R²_sieve                       = {r2_s:8.6f}")
print(f"  Δ from global β̂                = {slope_s - slope:+8.6f}")

# ---- (c) expanding-window regressions --------------------------------------
print()
print("=" * 78)
print("(c) EXPANDING-WINDOW regression — β̂ computed over [k_lo..N] as k_lo advances")
print("    (drops early records; tests whether slope stabilizes or grows)")
print("=" * 78)
print(f"  {'k_lo':>4s} {'k_hi':>4s} {'p_lo':>20s} {'p_hi':>22s} {'β̂':>10s} {'R²':>8s}")
N = len(RECORDS)
for k_lo in [1, 6, 11, 16, 21, 26, 31, 36, 41, 46, 51, 56]:
    if k_lo > N - 5: break
    sub = [(math.log(p)**2, g) for g, p, _ in RECORDS[k_lo-1:]]
    slope_w, _, r2_w = regress(sub)
    p_lo = RECORDS[k_lo-1][1]
    p_hi = RECORDS[N-1][1]
    print(f"  {k_lo:>4d} {N:>4d} {p_lo:>20d} {p_hi:>22d} {slope_w:>10.6f} {r2_w:>8.4f}")

# ---- (c2) sliding-window regression — fixed window size --------------------
print()
print("=" * 78)
print("(c2) SLIDING-WINDOW regression — fixed window of 15 consecutive records")
print("     (shows local slope as we walk forward through the records)")
print("=" * 78)
print(f"  {'k_lo':>4s} {'k_hi':>4s} {'p_lo':>14s} {'p_hi':>22s} {'β̂':>10s} {'R²':>8s}")
W = 15
for k_lo in range(1, N - W + 1, 5):
    sub = [(math.log(p)**2, g) for g, p, _ in RECORDS[k_lo-1:k_lo-1+W]]
    slope_sl, _, r2_sl = regress(sub)
    p_lo = RECORDS[k_lo-1][1]
    p_hi = RECORDS[k_lo-1+W-1][1]
    print(f"  {k_lo:>4d} {k_lo+W-1:>4d} {p_lo:>14d} {p_hi:>22d} {slope_sl:>10.6f} {r2_sl:>8.4f}")

# ---- (d) ratio sequence g/(log p)^2 ----------------------------------------
print()
print("=" * 78)
print("(d) RATIO sequence g_k / (log p_k)^2 — direct, no model")
print("=" * 78)
ratios = [(g / (math.log(p)**2), g, p, src) for g, p, src in RECORDS]
print(f"  Min ratio:    {min(r[0] for r in ratios[1:]):.4f}  (skip k=1 trivial)")
print(f"  Median ratio: {sorted(r[0] for r in ratios)[len(ratios)//2]:.4f}")
print(f"  Max ratio:    {max(r[0] for r in ratios):.4f}")
print(f"  Granville:    {GRANVILLE:.4f}")
print(f"  Max ratio / Granville: {max(r[0] for r in ratios)/GRANVILLE:.4f}")
print()
print(f"  All ratios (sorted descending):")
for r, g, p, src in sorted(ratios, reverse=True)[:10]:
    tag = '*' if src == 'oeis' else ' '
    print(f"    {tag} ratio={r:.4f}   g={g:4d}   p={p:>20d}  ({src})")

# ---- (e) lower-envelope / "running max ratio" ------------------------------
print()
print("=" * 78)
print("(e) RUNNING max ratio as records grow — directly probes 'limsup approach'")
print("=" * 78)
print(f"  Cramér predicts running-max-ratio → 1.0 (or higher per Granville's 1.123).")
print(f"  STUCK story: running-max-ratio plateaus well below 1.0.")
print(f"  SLOW-CLIMB story: running-max-ratio shows monotonic upward trend.")
print()
print(f"  {'k':>4s} {'g':>5s} {'p':>20s} {'running_max_ratio':>20s} {'src':>6s}")
running_max = 0
for k, (g, p, src) in enumerate(RECORDS, 1):
    r = g / (math.log(p)**2)
    if r > running_max:
        running_max = r
        marker = ' <- new max'
    else:
        marker = ''
    if k <= 5 or k % 5 == 0 or k == len(RECORDS) or marker:
        print(f"  {k:>4d} {g:>5d} {p:>20d} {running_max:>20.6f}   {src:>6s}{marker}")

print()
print(f"Final running-max ratio: {running_max:.4f}")
print(f"Granville:               {GRANVILLE:.4f}")
print(f"Deficit:                 {GRANVILLE - running_max:.4f} ({100*(GRANVILLE-running_max)/GRANVILLE:.1f}% below Granville)")
print(f"Cramér (=1.0):           1.0000")
print(f"Cramér deficit:          {1.0 - running_max:+.4f}")
