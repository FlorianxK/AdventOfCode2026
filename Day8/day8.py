from typing import *

def dayEight():
    #read
    with open("Day8/8_2.txt") as file:
        lines = file.read().split("\n")
        seed = list(lines[0].split(": ")[1])
        start = int(lines[1].split(": ")[1])
        length = int(lines[2].split(": ")[1])

    r = 0
    while len(seed) < start+length:
        # first step
        if r == 0:
            seed.append(seed[0])
            q = Deque([seed[0]])
            r += 1
        else:
            # left removes one, right adds two
            q.popleft()
            for _ in range(2):
                q.append(seed[r])
                r += 1
            # add reverse to seed
            seed += list(q)[::-1]

    return ''.join(seed[start-1:start+length-1])

def dayEight2():return

def main():
    print("Hallo")
    print(dayEight(), "ist die Lösung von Teil 1")
    #print(dayEight2(), "ist die Lösung von Teil 2")
     
if __name__=="__main__":
    main()