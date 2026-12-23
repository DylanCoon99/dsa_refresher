import random

# Approach: mergeSort splits in half and merges through one shared buffer; quickSort uses a random
#           pivot with a three-way (Dutch flag) partition and recurses only into the smaller side;
#           heapSort builds a max-heap in place, then repeatedly swaps the root to the end.
# Key insight: sorted and all-equal input only stay fast if the pivot is random and equal keys are
#              grouped instead of being split to one side.
# Time: O(n log n) (merge, heap) / expected O(n log n) (quick)  Space: O(n) / O(1) / O(log n)
# Brute force: selection or insertion sort, O(n^2); first-element-pivot Lomuto quicksort is O(n^2)
#              on sorted or all-equal input.


def _merge_rec(a: list[int], buf: list[int], lo: int, hi: int) -> None:
    if hi - lo < 2:
        return
    mid = lo + (hi - lo) // 2
    _merge_rec(a, buf, lo, mid)
    _merge_rec(a, buf, mid, hi)
    i, j, k = lo, mid, lo
    while i < mid and j < hi:
        if a[j] < a[i]:  # take left on ties: stable
            buf[k] = a[j]
            j += 1
        else:
            buf[k] = a[i]
            i += 1
        k += 1
    while i < mid:
        buf[k] = a[i]
        i += 1
        k += 1
    while j < hi:
        buf[k] = a[j]
        j += 1
        k += 1
    a[lo:hi] = buf[lo:hi]


def mergeSort(a: list[int]) -> None:
    buf = [0] * len(a)
    _merge_rec(a, buf, 0, len(a))  # depth about log2(n)


def _quick_rec(a: list[int], lo: int, hi: int, gen: random.Random) -> None:
    while lo < hi:  # sorts a[lo..hi]
        pivot = a[gen.randint(lo, hi)]
        lt, i, gt = lo, lo, hi  # a[lo:lt] < pivot, a[lt:i] == pivot, a[gt+1:hi+1] > pivot
        while i <= gt:
            x = a[i]
            if x < pivot:
                a[lt], a[i] = x, a[lt]
                lt += 1
                i += 1
            elif x > pivot:
                a[i], a[gt] = a[gt], x
                gt -= 1
            else:
                i += 1
        if lt - lo < hi - gt:  # recurse into the smaller side, loop on the larger
            _quick_rec(a, lo, lt - 1, gen)
            lo = gt + 1
        else:
            _quick_rec(a, gt + 1, hi, gen)
            hi = lt - 1


def quickSort(a: list[int]) -> None:
    if len(a) < 2:
        return
    _quick_rec(a, 0, len(a) - 1, random.Random(12345))


def _sift_down(a: list[int], i: int, n: int) -> None:
    while True:
        child = 2 * i + 1
        if child >= n:
            return
        if child + 1 < n and a[child + 1] > a[child]:
            child += 1
        if a[i] >= a[child]:
            return
        a[i], a[child] = a[child], a[i]
        i = child


def heapSort(a: list[int]) -> None:
    n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        _sift_down(a, i, n)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        _sift_down(a, 0, end)
