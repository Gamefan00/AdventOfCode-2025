#Open file and print values
def code_solver1(startVal):
    curVal = startVal
    zeroCount = 0
    with open('day1-input.txt', 'r') as f:
        for line in f:
            dir = line[0]
            val = int(line.strip("RL"))
            if dir == "R":
                curVal = (curVal + val)%100

            else:
                curVal = (curVal - val)%100
            
            if curVal == 0:
                zeroCount += 1
    return(zeroCount)

print(code_solver1(50))

def code_solver2(startVal):
    #count amount of times curVal stops or goes past the value zero
    curVal = startVal
    zeroCount = 0
    with open('day1-input.txt', 'r') as f:
        for line in f:
            direction = line[0]
            val = int(line[1:].strip())
            if direction == "R":
                zeroCount += (curVal + val) // 100
                curVal = (curVal + val) % 100

            else:
                if val > curVal and val > 0:
                    zeroCount += 1 + (val - curVal) // 100
                curVal = (curVal - val) % 100
            
    print(curVal)

    return(zeroCount)

print(code_solver2(50))