from typing import *

def dayThree():
    arr = []
    #read
    with open("Day3/3_2.txt") as file:
        for line in file:
            arr.append( list(line.strip()) )

    res = 0
    m,n = len(arr),len(arr[0])
    for i in range(m):
        for j in range(n):

            if arr[i][j] == '#':
                l_index = j
                space = 1
                for r_index in range(j+1,n):
                    if arr[i][r_index] == '#':
                        #check other 2 places to make square
                        if i+space < m and arr[i+space][l_index] == '#' and arr[i+space][r_index] == '#':
                            res += 1
                    space += 1
    return res

def dayThree2():
    h = DefaultDict(list)
    #read
    with open("Day3/3_2.txt") as file:
        for i,line in enumerate(file):
            line = line.strip()
            for j in range(len(line)):
                if line[j] == '#':
                    h[i].append( (i,j) )

    res = 0
    # normal squares
    for i,v in h.items():

        for a in range(len(v)):
            l_index = v[a][1]
            for b in range(a+1,len(v)):
                r_index = v[b][1]
                space = r_index-l_index
                if i+space in h and (i+space,l_index) in h[i+space] and (i+space,r_index) in h[i+space]:
                    res += 1
    
    # rotated squares
    for i,v1 in h.items():

        for (y1,x1) in v1:
            
            for j,v2 in h.items():
                if i >= j:
                    continue

                for (y2,x2) in v2:
                    if x1 >= x2:
                        continue
                    change_y = y2-y1
                    change_x = x2-x1

                    third = (y2+change_x,x2-change_y)
                    fourth = (third[0]-change_y,third[1]-change_x)
                    if third[0] in h and third in h[third[0]] and fourth[0] in h and fourth in h[fourth[0]]:
                        res += 1
    return res

def main():
    print("Hallo")
    print(dayThree(), "ist die Lösung von Teil 1")
    print(dayThree2(), "ist die Lösung von Teil 2")
     
if __name__=="__main__":
    main()