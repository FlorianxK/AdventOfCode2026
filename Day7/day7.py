from typing import *

def daySeven():
    h = {}
    todo = Deque([])
    #read
    with open("Day7/7_2.txt") as file:
        for line in file:
            arr = line.strip().split()
            if "at" in arr:
                # option 1
                loc = arr[0]
                x,y = [int(x) for x in arr[-1].split(",")]
                h[loc] = (x,y)

            elif "from" in arr:
                # option 2
                goal = arr[0]
                start = arr[-1]
                x,y = [int(x) for x in arr[2].split(",")]
                todo.append( (2,start,goal,(x,y)) )

            elif "and" in arr:
                # option 3
                goal = arr[0]
                b1 = arr[-3]
                b2 = arr[-1]
                todo.append( (3,b1,b2,goal) )

    while True:
        next_todo = Deque([])
        
        while todo:
            curr = todo.popleft()
            if curr[0] == 2:
                _,start,goal,(x,y) = curr
                if start not in h:
                    next_todo.append(curr)
                    continue
                sx,sy = h[start]
                h[goal] = (sx+x,sy+y)

            elif curr[0] == 3:
                _,b1,b2,goal = curr
                if b1 not in h or b2 not in h:
                    next_todo.append(curr)
                    continue
                ux,uy = h[b1]
                vx,vy = h[b2]
                dx,dy = abs(ux-vx)//2,abs(uy-vy)//2
                h[goal] = ( (min(ux,vx)+dx,min(uy,vy)+dy) )

        if len(next_todo) < 1 or "SHOVEL" in h:
            break
        else:
            todo = next_todo

    x,y = h["SHOVEL"]
    return f"{x},{y}"

def daySeven2():
    h = {}
    todo = Deque([])
    #read
    with open("Day7/7_2.txt") as file:
        for line in file:
            arr = line.strip().split()
            if "at" in arr:
                # option 1
                loc = arr[0]
                x,y = [int(x) for x in arr[-1].split(",")]
                h[loc] = (x,y)

            elif "from" in arr:
                # option 2
                goal = arr[0]
                start = arr[-1]
                x,y = [int(x) for x in arr[2].split(",")]
                todo.append( (2,start,goal,(x,y)) )

            elif "and" in arr:
                # option 3
                goal = arr[0]
                b1 = arr[-3]
                b2 = arr[-1]
                todo.append( (3,b1,b2,goal) )

    # gets stuck in endless loop at len=554 because of loop dependency

    while True:
        next_todo = Deque([])
        
        while todo:
            curr = todo.popleft()
            if curr[0] == 2:
                _,start,goal,(x,y) = curr
                if start not in h:
                    next_todo.append(curr)
                    continue
                sx,sy = h[start]
                h[goal] = (sx+x,sy+y)

            elif curr[0] == 3:
                _,b1,b2,goal = curr
                if b1 not in h or b2 not in h:
                    next_todo.append(curr)
                    continue
                ux,uy = h[b1]
                vx,vy = h[b2]
                dx,dy = abs(ux-vx)//2,abs(uy-vy)//2
                h[goal] = ( (min(ux,vx)+dx,min(uy,vy)+dy) )

        if len(next_todo) < 1 or "X" in h:
            break
        else:
            todo = next_todo
            print(len(todo))

    x,y = h["X"]
    return f"{x},{y}"


def main():
    print("Hallo")
    print(daySeven(), "ist die Lösung von Teil 1")
    #print(daySeven2(), "ist die Lösung von Teil 2")
     
if __name__=="__main__":
    main()