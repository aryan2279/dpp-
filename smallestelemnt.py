def kthSmallest(root, k):
    stack = []
    cur = root
    count = 0
    while stack or cur:
        while cur:
            stack.append(cur)
            cur = cur.left
        node = stack.pop()
        count += 1
        if count == k:
            return node.val
        cur = node.right
