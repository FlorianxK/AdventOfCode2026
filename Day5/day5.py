from typing import *
from itertools import product
from collections import deque

def dayFive():
    moves = []
    #read
    with open("Day5/5_2.txt") as file:
        arr = file.read().split()
        moves = [x[1:-1] for x in arr]

    def addA(screen,move):
        if screen == "0":
            screen = move
        else:
            screen += move
        return screen

    def multA(screen,move):
        screen_int = int(screen)
        move_int = int(move[1:])
        return str( screen_int*move_int )

    def divA(screen,move):
        screen_int = int(screen)
        move_int = int(move[1:])
        return str( screen_int//move_int )

    def replace(screen,move):
        # A->B
        a,b = move.split("->")
        l_screen = list(screen)
        for i in range(len(l_screen)):
            if l_screen[i] == a:
                l_screen[i] = b
        return ''.join(l_screen)

    def change_to_oct(screen):
        screen_int = int(screen)
        return str( oct(screen_int) )[2:]

    def bksp(screen):
        if len(screen) <= 1:
            return "0"
        return screen[:-1]

    res = set()
    for group in list(product(moves,repeat=3)):
        screen = "0"
        for move in group:
            if move == "bksp":
                screen = bksp(screen)
            elif move == "oct":
                screen = change_to_oct(screen)
            elif "->" in move:
                screen = replace(screen,move)
            elif "/" in move:
                screen = divA(screen,move)
            elif "*" in move:
                screen = multA(screen,move)
            else:
                screen = addA(screen,move)

        res.add(screen)
        
    return sum(int(x) for x in res)

def dayFive2():
    with open("Day5/5_2.txt") as file:
        arr = file.read().split()
        moves = [x[1:-1] for x in arr]

    def addA(screen,move):
        if screen == "0":
            screen = move
        else:
            screen += move
        return screen

    def multA(screen,move):
        screen_int = int(screen)
        move_int = int(move[1:])
        return str( screen_int*move_int )

    def divA(screen,move):
        screen_int = int(screen)
        move_int = int(move[1:])
        return str( screen_int//move_int )

    def replace(screen,move):
        # A->B
        a,b = move.split("->")
        l_screen = list(screen)
        for i in range(len(l_screen)):
            if l_screen[i] == a:
                l_screen[i] = b
        return ''.join(l_screen)

    def change_to_oct(screen):
        screen_int = int(screen)
        return str( oct(screen_int) )[2:]

    def bksp(screen):
        if len(screen) <= 1:
            return "0"
        return screen[:-1]
    
    visited = {"0"}
    q = deque(["0"])

    while q:
        screen = q.popleft()

        for move in moves:
            if move == "bksp":
                new_screen = bksp(screen)
            elif move == "oct":
                new_screen = change_to_oct(screen)
            elif "->" in move:
                new_screen = replace(screen, move)
            elif "/" in move:
                new_screen = divA(screen, move)
            elif "*" in move:
                new_screen = multA(screen, move)
            else:
                new_screen = addA(screen, move)

            if len(new_screen) > 4:
                continue

            if new_screen not in visited:
                visited.add(new_screen)
                q.append(new_screen)

    return sum(int(x) for x in visited)

def main():
    print("Hallo")
    print(dayFive(), "ist die Lösung von Teil 1")
    print(dayFive2(), "ist die Lösung von Teil 2")
     
if __name__=="__main__":
    main()