from heapq import heapify, heappop, heappush


def order(tasks):
    names = set(tasks).union(*tasks.values())
    followers = {name: [] for name in names}
    missing = {name: 0 for name in names}
    for name, before in tasks.items():
        missing[name] = len(set(before))
        for other in set(before):
            followers[other].append(name)

    ready = [name for name in names if missing[name] == 0]
    heapify(ready)
    result = []
    while ready:
        name = heappop(ready)
        result.append(name)
        for follower in followers[name]:
            missing[follower] -= 1
            if missing[follower] == 0:
                heappush(ready, follower)
    if len(result) < len(names):
        raise ValueError("circular tasks")
    return result
