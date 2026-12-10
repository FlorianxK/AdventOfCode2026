from typing import *

def dayFour():
    barcodes = []
    #read
    with open("Day4/4_2.txt") as file:
        for line in file:
            barcodes.append( list(line.strip()) )

    def min_instructions(barcode):
        n = len(barcode)

        # k = length of shortest repeating substring
        for k in range(1,n+1):
            instructions = {}

            valid = True

            for i,c in enumerate(barcode):
                if c == "?":
                    continue

                pos = i%k

                if pos in instructions and instructions[pos] != c:
                    valid = False
                    break

                instructions[pos] = c

            if valid:
                return k

        return n

    res = sum(min_instructions(barcode) for barcode in barcodes)
    return res

def dayFour2():
    barcode = list()
    #read
    with open("Day4/4_2.txt") as file:
        for line in file:
            barcode.extend( list(line.strip()) )

    def min_instructions(barcode):
        n = len(barcode)

        # k = length of shortest repeating substring
        for k in range(1,n+1):
            instructions = {}

            valid = True

            for i,c in enumerate(barcode):
                if c == "?":
                    continue

                pos = i%k

                if pos in instructions and instructions[pos] != c:
                    valid = False
                    break

                instructions[pos] = c

            if valid:
                return k

        return n

    res = min_instructions(barcode)
    return res

def main():
    print("Hallo")
    print(dayFour(), "ist die Lösung von Teil 1")
    print(dayFour2(), "ist die Lösung von Teil 2")
     
if __name__=="__main__":
    main()