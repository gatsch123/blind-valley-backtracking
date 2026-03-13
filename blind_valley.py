import sys
sys.setrecursionlimit(13000) #for some complex tables
#check if it has a neighbor who has the same value as itself 
def doesHasSameNeighbor(inputList, row, col):
    target = inputList[row][col]
    rows = len(inputList)
    cols = len(inputList[0])
    
    neighbors = [
        (row, col + 1),  #right neighbor
        (row, col - 1),  #left neighbor
        (row - 1, col),  #up neighbor
        (row + 1, col)   #down neighbor
    ]
    #Check if the neighbor coordinate is within the boundaries of the grid and if the value at that coordinate matches the target value
    for nr, nc in neighbors:
        if 0 <= nr < rows and 0 <= nc < cols and inputList[nr][nc] == target:
            return True #if it has neighbor return True
    
    return False #if it doesn't have neighbor return False

#it checks all constrains for the table
def checkConstrains(table,constrains):
    for i in range(len(table)):#for row
        hrcount = table[i].count("H")
        brcount = table[i].count("B")
        if constrains[0][i] == "-1":
            hr = False
        else:
            hr = (hrcount != int(constrains[0][i]))
        if constrains[1][i] == "-1":
            br = False
        else:
            br = (brcount != int(constrains[1][i]))
        if hr or br: #if any constrains is wrong return False
            return False
    for x in range(len(table[0])): #for column
        hccount = 0
        bccount = 0
        for y in range(len(table)):
            if table[y][x] == "H":
                hccount +=1
            if table[y][x] == "B":
                bccount +=1
        if constrains[2][x] == "-1":
            hc = False
        else:
            hc = (hccount != int(constrains[2][x]))
        if constrains[3][x] == "-1":
            bc = False
        else:
            bc = (bccount != int(constrains[3][x]))
        if hc or bc: #if any constrains is wrong return False
            return False
    return True #if no mistake so it returns True

#it solves table recursively
def blindValleySolver(constrains,firstTable,table,violation,k):

    i,j=violation[k] #assign indexes of tile
    if k == len(violation)-1: #if it is last tile , pass
        pass
    else:
        a,b=violation[k+1]
    if i >= len(table) or i <0: #it shouldnt be
        return
    if table[i][j] == "L": 
        table[i][j] = "H"
        table[i][j+1] = "B"
        if doesHasSameNeighbor(table,i,j) or doesHasSameNeighbor(table,i,j+1):
            table[i][j] = "B"
            table[i][j+1] = "H"
            if doesHasSameNeighbor(table,i,j) or doesHasSameNeighbor(table,i,j+1):
                table[i][j] = "N"
                table[i][j+1] = "N"
                if doesHasSameNeighbor(table,i,j) or doesHasSameNeighbor(table,i,j+1):
                    table[i][j] = "L"
                    table[i][j+1] = "R"

                    blindValleySolver(constrains,firstTable,table,violation,k-1)
        
        if k == len(violation)-1: #if it is last element, call it again
            blindValleySolver(constrains,firstTable,table,violation,k)
        else:
            blindValleySolver(constrains,firstTable,table,violation,k+1) #complete the table
    if table[i][j] == "U":
        table[i][j] = "H"
        table[i+1][j] = "B"
        if doesHasSameNeighbor(table,i,j) or doesHasSameNeighbor(table,i+1,j):
            table[i][j] = "B"
            table[i+1][j] = "H"
            if doesHasSameNeighbor(table,i,j) or doesHasSameNeighbor(table,i+1,j):
                table[i][j] = "N"
                table[i+1][j] = "N"
                if doesHasSameNeighbor(table,i,j) or doesHasSameNeighbor(table,i+1,j):
                    table[i][j] = "U"
                    table[i+1][j] = "D"
                    blindValleySolver(constrains,firstTable,table,violation,k-1)

        if k == len(violation)-1: #if it is last element, call it again
            blindValleySolver(constrains,firstTable,table,violation,k)
        else:
            blindValleySolver(constrains,firstTable,table,violation,k+1) #complete the table

    if not checkConstrains(table,constrains): #if constrains are not True
        if table[i][j] == "H":
            if firstTable[i][j] == "L":
                table[i][j] = "B"
                table[i][j+1] = "H"
                if doesHasSameNeighbor(table,i,j) or doesHasSameNeighbor(table,i,j+1):
                    table[i][j] = "N"
                    table[i][j+1] = "N"

            if firstTable[i][j] == "U":
                table[i][j] = "B"
                table[i+1][j] = "H"
                if doesHasSameNeighbor(table,i,j) or doesHasSameNeighbor(table,i+1,j):
                    table[i][j] = "N"
                    table[i+1][j] = "N"
            if k+1 == len(violation):
                blindValleySolver(constrains,firstTable,table,violation,k)
            else:
                if table[a][b] == "L" or "U": #if the other tile isnt filled call it
                    blindValleySolver(constrains,firstTable,table,violation,k+1) 
    if not checkConstrains(table,constrains):#if constrains are not True
        if table[i][j] == "B":
            if firstTable[i][j] == "L":
                table[i][j] = "N"
                table[i][j+1] = "N"
            if firstTable[i][j] == "U":
                table[i][j] = "N"
                table[i+1][j] = "N"
            if k+1 == len(violation):
                blindValleySolver(constrains,firstTable,table,violation,k)
            else:
                if table[a][b] == "L" or "U": #if the other tile isnt filled call it
                    blindValleySolver(constrains,firstTable,table,violation,k+1)    
    if not checkConstrains(table,constrains):#if constrains are not True
        if table[i][j] == "N":
            if firstTable[i][j] == "L":
                table[i][j] = "L"
                table[i][j+1] = "R"
            if firstTable[i][j] == "U":
                table[i][j] = "U"
                table[i+1][j] = "D"    
            blindValleySolver(constrains,firstTable,table,violation,k-1)
    if checkConstrains(table,constrains): #if constrains are True,then return the table
        return table
    else:
        blindValleySolver(constrains,firstTable,table,violation,k-1)      
    

def main():
    tiles = []
    inputFile = open(sys.argv[1], "r")
    outputFile = open(sys.argv[2], "w")
    inputList = [] 
    for line in inputFile: #takes the inputs
        inputListe = [elem for elem in line.split()]
        inputList.append(inputListe)
    inputListt = []
    inputFile = open(sys.argv[1], "r")
    for line in inputFile: #takes the inputs again and they do not affect each other
        inputListe = [elem for elem in line.split()]
        inputListt.append(inputListe)
    constrains = inputList[:4] #first 4 element
    firstTable = inputList[4:] #elements except first 4 element
    table = inputListt[4:] #elements except first 4 element
    for i in range(len(firstTable)): #get the tiles
        for j in range(len(firstTable[0])):
            if firstTable[i][j] == "L":
                tiles.append([i, j])
            if firstTable[i][j] == "U":
                tiles.append([i, j])
    try: #if function cant solve,print("No solution!")
        output = blindValleySolver(constrains,firstTable,table,tiles,0)
        for i, row in enumerate(output):
            outputFile.write(" ".join(row))
            if i != len(output) - 1: 
                outputFile.write("\n")
    except Exception:
        outputFile.write("No solution!")
    inputFile.close()
    outputFile.close()
   
if __name__ == "__main__":
    main()
    
    