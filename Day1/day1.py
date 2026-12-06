from typing import *

def dayOne():
    c = Counter()
    #read
    with open("Day1/1_2.txt") as file:
        for line in file:
            value = int(line.strip())
            c[value] += 1

    res = 1
    for id,_ in c.most_common(3):
        res *= id
    return res

def dayOne2():
    c = Counter()
    #read
    with open("Day1/1_2.txt") as file:
        for line in file:
            value = int(line.strip())
            c[value] -= 1

    res = 1
    for id,_ in c.most_common(3):
        res *= id
    return res

def main():
    print("Hallo")
    print(dayOne(), "ist die Lösung von Teil 1")
    print(dayOne2(), "ist die Lösung von Teil 2")
     
if __name__=="__main__":
    main()