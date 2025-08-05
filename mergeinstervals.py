def merge(intervals):
    intervals.sort(key=lambda x: x[0])
    res = []
    for cur in intervals:
        if not res or res[-1][1] < cur[0]:
            res.append(cur)
        else:
            res[-1][1] = max(res[-1][1], cur[1])
    return res
