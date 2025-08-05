import heapq

def kSmallestPairs(nums1, nums2, k):
    res = []
    if not nums1 or not nums2: return res
    min_heap = [(nums1[0]+nums2[0], 0, 0)]
    visited = set((0,0))
    while min_heap and len(res) < k:
        s, i, j = heapq.heappop(min_heap)
        res.append([nums1[i], nums2[j]])
        for ni, nj in [(i+1, j), (i, j+1)]:
            if ni < len(nums1) and nj < len(nums2) and (ni, nj) not in visited:
                visited.add((ni, nj))
                heapq.heappush(min_heap, (nums1[ni]+nums2[nj], ni, nj))
    return res
