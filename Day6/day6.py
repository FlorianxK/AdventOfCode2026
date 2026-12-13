from typing import *

def daySix():
    h = DefaultDict(set)
    #read
    with open("Day6/6_2.txt") as file:
        for line in file:
            l,r = line.strip().split("-")
            u = int(l)
            r = [int(x) for x in r.split(",")]
            for v in r:
                h[u].add(v)
                h[v].add(u)

    # middle point has the shortest path in bfs to the edges
    def bfs(key):
        # (node,path_length)
        q = Deque([(key,0)])
        seen = {key}
        max_path_length = 0
        while q:
            u,path_length = q.popleft()
            for v in h[u]:
                if v not in seen:
                    seen.add(v)
                    new_len = path_length+1
                    max_path_length = max(max_path_length,new_len)
                    q.append( (v,new_len) )
        return max_path_length

    min_length = float("inf")
    res_id = 0
    for k in h.keys():
        length = bfs(k)
        if length < min_length:
            min_length = length
            res_id = k
    return res_id

def daySix2():
    h = DefaultDict(set)
    #read
    with open("Day6/6_2.txt") as file:
        for line in file:
            l,r = line.strip().split("-")
            u = int(l)
            r = [int(x) for x in r.split(",")]
            for v in r:
                h[u].add(v)
                h[v].add(u) 

    def bfs(key):
        dist = {key:0}
        # (node,path_length)
        q = Deque([(key,0)])
        seen = {key}
        while q:
            u,path_length = q.popleft()
            for v in h[u]:
                if v not in seen:
                    seen.add(v)
                    new_len = path_length+1
                    dist[v] = new_len
                    q.append( (v,new_len) )
        return dist

    # find all four corners
    corners = [k for k, v in h.items() if len(v) == 2]

    # pick corner A
    A = corners[0]
    distA = bfs(A)

    # find the two corners adjacent to A
    side_length = min(distA[c] for c in corners if c != A)

    B,C = [c for c in corners if c != A and distA[c] == side_length]

    distB = bfs(B)
    distC = bfs(C)
    
    # create grid
    grid = {}
    q = Deque([corners[0]])
    seen = {corners[0]}
    while q:
        v = q.popleft()
        row = (distA[v]+distB[v]-side_length)//2
        col = (distA[v]+distC[v]-side_length)//2
        grid[v] = (row,col)
        for ngh in h[v]:
            if ngh not in seen:
                seen.add(ngh)
                q.append(ngh)

    goal = 2026
    given = [(47,30),(29,59),(56,35)]
    
    coords = {1:given[0], 2:given[1], 3:given[2]}
    # grid positions
    r1,c1 = grid[1]
    r2,c2 = grid[2]
    r3,c3 = grid[3]

    x1,y1 = coords[1]
    x2,y2 = coords[2]
    x3,y3 = coords[3]

    dr2 = r2-r1
    dc2 = c2-c1
    dr3 = r3-r1
    dc3 = c3-c1

    dx2,dy2 = x2-x1, y2-y1
    dx3,dy3 = x3-x1, y3-y1

    det = dr2*dc3 - dr3*dc2

    rowX = (dx2*dc3 - dx3*dc2)//det
    colX = (dr2*dx3 - dr3*dx2)//det

    rowY = (dy2*dc3 - dy3*dc2)//det
    colY = (dr2*dy3 - dr3*dy2)//det

    dr = grid[goal][0]-r1
    dc = grid[goal][1]-c1

    x = x1 + dr*rowX + dc*colX
    y = y1 + dr*rowY + dc*colY

    return f"{x},{y}"

def main():
    print("Hallo")
    print(daySix(), "ist die Lösung von Teil 1")
    print(daySix2(), "ist die Lösung von Teil 2")
     
if __name__=="__main__":
    main()