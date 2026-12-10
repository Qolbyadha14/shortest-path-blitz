import os
from heapq import heappush, heappop


def main():
    names = os.listdir("/input")
    name = names[0]
    fd = os.open("/input/" + name, os.O_RDONLY)
    chunks = []
    while True:
        b = os.read(fd, 1 << 20)
        if not b:
            break
        chunks.append(b)
    os.close(fd)
    nums = list(map(int, b"".join(chunks).split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]
    ans = [-1] * q
    adj = [[] for _ in range(n)]
    maxw = 0
    it = iter(nums[3:3 + 3 * m])
    for u, v, w in zip(it, it, it):
        if u != v:
            adj[u].append((v, w))
            if w > maxw:
                maxw = w
    i = 3 + 3 * m
    by_src = {}
    for qi in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        if s == t:
            ans[qi] = 0
        else:
            d = by_src.get(s)
            if d is None:
                by_src[s] = {t: [qi]}
            else:
                lst = d.get(t)
                if lst is None:
                    d[t] = [qi]
                else:
                    lst.append(qi)
    if by_src and m:
        dist = [0] * n
        seen = [0] * n
        want = [0] * n
        token = 0
        if maxw == 0:
            for s, tgts in by_src.items():
                token += 1
                seen[s] = token
                for t in tgts:
                    want[t] = token
                stack = [s]
                rem = len(tgts)
                while stack and rem:
                    u = stack.pop()
                    for v, _w in adj[u]:
                        if seen[v] != token:
                            seen[v] = token
                            stack.append(v)
                            if want[v] == token:
                                for qi in tgts[v]:
                                    ans[qi] = 0
                                rem -= 1
                                if not rem:
                                    break
        elif maxw <= 2 and len(by_src) <= 64:
            lim = maxw * (n - 1)
            for s, tgts in by_src.items():
                token += 1
                dist[s] = 0
                seen[s] = token
                for t in tgts:
                    want[t] = token
                buckets = [[] for _ in range(lim + 1)]
                buckets[0].append(s)
                top = 0
                rem = len(tgts)
                d = 0
                while rem and d <= top:
                    b = buckets[d]
                    while b:
                        u = b.pop()
                        if seen[u] != token or dist[u] != d:
                            continue
                        if want[u] == token:
                            for qi in tgts[u]:
                                ans[qi] = d
                            rem -= 1
                            if not rem:
                                break
                        for v, w in adj[u]:
                            nd = d + w
                            if seen[v] != token or nd < dist[v]:
                                seen[v] = token
                                dist[v] = nd
                                buckets[nd].append(v)
                                if nd > top:
                                    top = nd
                    d += 1
        else:
            push = heappush
            pop = heappop
            for s, tgts in by_src.items():
                token += 1
                dist[s] = 0
                seen[s] = token
                for t in tgts:
                    want[t] = token
                heap = [(0, s)]
                rem = len(tgts)
                while heap and rem:
                    d, u = pop(heap)
                    if seen[u] != token or d != dist[u]:
                        continue
                    if want[u] == token:
                        for qi in tgts[u]:
                            ans[qi] = d
                        rem -= 1
                        if not rem:
                            break
                    for v, w in adj[u]:
                        nd = d + w
                        if seen[v] != token or nd < dist[v]:
                            seen[v] = token
                            dist[v] = nd
                            push(heap, (nd, v))
    if name.endswith(".in"):
        outname = name[:-3] + ".out"
    else:
        outname = name + ".out"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    fd = os.open("/output/" + outname, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    os.write(fd, ("\n".join(map(str, ans)) + "\n").encode())
    os.close(fd)
    os._exit(0)


main()
