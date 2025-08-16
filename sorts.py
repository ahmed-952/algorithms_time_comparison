# sorts.py
# Pure-Python implementations of mergesort, quicksort, and heapsort
# with instrumentation for comparisons and moves (writes/swaps).

from dataclasses import dataclass

@dataclass
class Counters:
    comparisons: int = 0
    moves: int = 0

# ------------------ Utility ------------------
def _swap(a, i, j, c: Counters):
    a[i], a[j] = a[j], a[i]
    c.moves += 3  # count as 3 element writes, similar to low-level swap

# ------------------ Mergesort ------------------
def _insertion(a, lo, hi, c: Counters):
    for i in range(lo+1, hi):
        key = a[i]; c.moves += 1
        j = i
        while j > lo:
            c.comparisons += 1
            if not (key < a[j-1]): break
            a[j] = a[j-1]; c.moves += 1
            j -= 1
        a[j] = key; c.moves += 1

def _merge(a, aux, l, m, r, c: Counters):
    i, j, k = l, m, l
    while i < m and j < r:
        c.comparisons += 1
        if a[i] <= a[j]:
            aux[k] = a[i]; c.moves += 1
            i += 1
        else:
            aux[k] = a[j]; c.moves += 1
            j += 1
        k += 1
    while i < m:
        aux[k] = a[i]; c.moves += 1
        i += 1; k += 1
    while j < r:
        aux[k] = a[j]; c.moves += 1
        j += 1; k += 1
    for t in range(l, r):
        a[t] = aux[t]; c.moves += 1

def _mergesort_rec(a, aux, l, r, c: Counters):
    if r - l <= 32:
        _insertion(a, l, r, c)
        return
    m = l + ((r - l) >> 1)
    _mergesort_rec(a, aux, l, m, c)
    _mergesort_rec(a, aux, m, r, c)
    c.comparisons += 1
    if a[m-1] <= a[m]:
        return
    _merge(a, aux, l, m, r, c)

def mergesort(a):
    """Sorts list a in-place. Returns (comparisons, moves)."""
    c = Counters()
    aux = [0]*len(a)
    _mergesort_rec(a, aux, 0, len(a), c)
    return c

# ------------------ Quicksort ------------------
def _median3(a, i, j, k, c: Counters):
    # Return index of median among (i, j, k)
    if a[i] > a[j]:
        _swap(a, i, j, c); c.comparisons += 1  # also counts one comparison; keep symmetry
    else:
        c.comparisons += 1
    if a[j] > a[k]:
        _swap(a, j, k, c); c.comparisons += 1
    else:
        c.comparisons += 1
    if a[i] > a[j]:
        _swap(a, i, j, c); c.comparisons += 1
    else:
        c.comparisons += 1
    return j

def _insertion_small(a, l, r, c: Counters):
    _insertion(a, l, r, c)

def quicksort(a):
    """Iterative quicksort with Hoare partition + median-of-three + insertion cutoff."""
    c = Counters()
    st = [(0, len(a))]
    while st:
        l, r = st.pop()
        while r - l > 32:
            mid = l + ((r - l) >> 1)
            pividx = _median3(a, l, mid, r-1, c)
            pivot = a[pividx]
            i = l - 1
            j = r
            while True:
                i += 1; c.comparisons += 1
                while a[i] < pivot:
                    i += 1; c.comparisons += 1
                j -= 1; c.comparisons += 1
                while pivot < a[j]:
                    j -= 1; c.comparisons += 1
                if i >= j:
                    break
                _swap(a, i, j, c)
            left = (l, j+1)
            right = (j+1, r)
            if left[1] - left[0] < right[1] - right[0]:
                st.append(right)
                l, r = left
            else:
                st.append(left)
                l, r = right
        if r - l > 1:
            _insertion_small(a, l, r, c)
    return c

# ------------------ Heapsort ------------------
def _sift_down(a, start, end, c: Counters):
    root = start
    while True:
        child = 2*root + 1
        if child >= end:
            break
        if child + 1 < end:
            c.comparisons += 1
            if a[child] < a[child+1]:
                child += 1
        c.comparisons += 1
        if a[root] < a[child]:
            _swap(a, root, child, c)
            root = child
        else:
            break

def heapsort(a):
    c = Counters()
    n = len(a)
    if n < 2:
        return c
    # Build heap
    i = n//2
    while i > 0:
        i -= 1
        _sift_down(a, i, n, c)
    # Extract
    end = n
    while end > 1:
        _swap(a, 0, end-1, c)
        end -= 1
        _sift_down(a, 0, end, c)
    return c
