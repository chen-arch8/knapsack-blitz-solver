# Strategy

Discard overweight and zero-value items. If the remaining items all fit, take them all. Otherwise, estimate work for capacity DP (`n * W`), value DP (`n * total value`), and, for at most 30 items, meet in the middle (`n * 2^(n/2)`); use the least estimated cost. The input guarantees that at least one method is feasible.

Capacity DP tracks the best value for each capacity, updating downward for each item. Value DP tracks the minimum weight for each value, also updating downward. Meet in the middle enumerates feasible subsets of both halves, sorts the second half, prunes dominated pairs and uses binary search for the best compatible partner. Descending DP updates and disjoint half subsets ensure each item is used at most once; each method considers all relevant combinations and is exact.

Local Python 3.13.18 wall times, including interpreter startup and file I/O, in seconds: 1,500 tiny cases 0.034; 20,000 items at capacity 60 0.084; 20,000 items with 250 usable at capacity 4,000 0.088; 15,000 all fitting 0.042; 26/28/30-item meet in the middle 0.034/0.048/0.074; 500 small-value items 0.054; 150 items at capacity 8,000 0.111. These are machine-specific, not server timings. Answers were checked against independent capacity or value DP, exhaustive half enumeration, or direct summation as appropriate.
