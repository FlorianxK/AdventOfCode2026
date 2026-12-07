from typing import *

def dayTwo():
    # 0 6 12 18 etc = r
    # 1 7 13 19 etc = o
    pattern = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
    #read
    with open("Day2/2_2.txt") as file:
        word = list(file.read().strip())

    pos = 0
    for c in word:
        # % 6 at the end to only go to the right
        diff = (pattern[c] - pos%6) % 6
        if diff == 0:
            diff = 6
        pos += diff

    return pos

def dayTwo2():
    # 0 6 12 18 etc = r
    # 1 7 13 19 etc = o
    pattern = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
    #read
    with open("Day2/2_2.txt") as file:
        word = list(file.read().strip())

    c = Counter(word)
    pos = 0
    while True:

        max_k = None
        max_diff = 0
        for k in c.keys():
            diff = (pattern[k] - pos%6) % 6
            if diff == 0:
                diff = 6
            if diff > max_diff:
                max_k = k
                max_diff = diff

        if c[max_k] == 1:
            del c[max_k]
        else:
            c[max_k] -= 1
        pos += max_diff

        if not c:
            break

    return pos

def main():
    print("Hallo")
    print(dayTwo(), "ist die Lösung von Teil 1")
    print(dayTwo2(), "ist die Lösung von Teil 2")
     
if __name__=="__main__":
    main()