# ---------------------------------------------------------------
# Import Libraries
# ---------------------------------------------------------------

import random
import math
import time
import os

# ---------------------------------------------------------------
# initialise variables
# ---------------------------------------------------------------

# player A pays the jail bill immedietely
playerAspaceLandingCounts = [0] * 41 # 41 values for 41 spaces. 0 for GO, -1 for jail
playerAgoPasses = 0
playerApos = 0
playerAhasChance = False
playerAhasChest = False
playerAjailFails = 0
playerAdoubles = 0
playerApayedBailCount = 0
playerAturns = 0

# player B only pays the jail bill when they have to. Will use GOOJ card before 3rd roll though
playerBspaceLandingCounts = [0] * 41 # 41 values for 41 spaces. 0 for GO, -1 for jail
playerBgoPasses = 0
playerBpos = 0
playerBhasChance = False
playerBhasChest = False
playerBjailFails = 0
playerBdoubles = 0
playerBpayedBailCount = 0
playerBturns = 0

RollA = 0
RollB = 0
RollTot = 0

ChanceChestCard = 1

diceRolls = 0

data = [[[0 for _ in range(41)] for _ in range(6)] for _ in range(101)]
# data[roll][statistic][space] | do note that this will loop the data from the past 101 dice rolls. Data from roll 101 will go to [0]
# for statistic: 0, 1, 2 = playerA roll, turn, lap and 3, 4, 5 = playerB roll, turn, lap

halfReadyForBenchmark = False
fullReadyForBenchmark = False
benchmarkstring = "BlueMushroom64's benchmark of data stability: N/A"
benchmark = 0
lowesteverbenchmark = float("inf")

f = "{:.10f}" # the format we use to make each decimal output 10 d.p

iterations = 0 # keep track of how many iterations this program has run. This increases at the same rate as diceRolls but fully resets upon restarting the program even when continuing from old data
startTime = time.perf_counter()

# ---------------------------------------------------------------
# MODIFY INTERVAL INCREASE OPTIONS HERE:
# ---------------------------------------------------------------

CONSTANTINTERVAL = True # Whether the program should maintain the same interval throughout the code
interval = 5000000 # How many iterations will the program run before printing and saving results
intervalIncreaseRate = 2 # the number that interval will multiply by after each print statement (note that this is wrapped in a ceiling function). This will only happen if CONSTANTINTERVAL == False

# ---------------------------------------------------------------
# restore saved simulation progress
# ---------------------------------------------------------------

os.chdir(os.path.dirname(os.path.abspath(__file__)))

try:
    with open("AspaceLandings","r") as file:
        i = 0
        for row in file:
            playerAspaceLandingCounts[i] = int(row)
            i += 1
except:
    print("AspaceLandings not found")
    

try:
    with open("Aotherstats","r") as file:
        playerAgoPasses = int(file.readline())
        playerApos = int(file.readline())
        playerAhasChance = bool(file.readline())
        playerAhasChest = bool(file.readline())
        playerAjailFails = int(file.readline())
        playerAdoubles = int(file.readline())
        playerApayedBailCount = int(file.readline())
        playerAturns = int(file.readline())
except:
    print("Aotherstats not found")

try:
    with open("BspaceLandings","r") as file:
        i = 0
        for row in file:
            playerBspaceLandingCounts[i] = int(row)
            i += 1
except:
    print("BspaceLandings not found")

try:
    with open("Botherstats","r") as file:
        playerBgoPasses = int(file.readline())
        playerBpos = int(file.readline())
        playerBhasChance = bool(file.readline())
        playerBhasChest = bool(file.readline())
        playerBjailFails = int(file.readline())
        playerBdoubles = int(file.readline())
        playerBpayedBailCount = int(file.readline())
        playerBturns = int(file.readline())
except:
    print("Botherstats not found")

try: 
    with open("diceRolls","r") as file:
        diceRolls = int(file.readline())
except:
    print("diceRolls not found")

# ---------------------------------------------------------------
# main loop
# ---------------------------------------------------------------

while True:
    RollA = random.randint(1,6)
    RollB = random.randint(1,6)
    RollTot = RollA + RollB # roll dice
    ChanceChestCard = random.randint(1,16)
    diceRolls += 1
    iterations += 1

    # player A logic

    if (RollA == RollB) and (playerApos != -1): # Update the doubles counter
        playerAdoubles += 1
        if (playerAdoubles == 3):
            playerApos = -1
            playerAturns += 1
            playerAspaceLandingCounts[playerApos] += 1
    else:
        playerAdoubles = 0
        playerAturns += 1

    if (playerApos == -1) and (playerAdoubles == 0): # if player A in jail
        if (playerAhasChance):
            playerAhasChance = False
            playerApos = 10
        elif (playerAhasChest):
            playerAhasChest = False
            playerApos = 10
        else:
            playerApayedBailCount += 1           
            playerApos = 10

    if playerApos != -1: # if player A not in jail
        playerApos += RollTot
        if playerApos >= 40:
            playerAgoPasses += 1
        playerApos %= 40
        playerAspaceLandingCounts[playerApos] += 1
        if (playerApos == 7) or (playerApos == 22) or (playerApos == 36): # if player A lands on chance
            if ChanceChestCard == 1: # get out of jail free
                playerAhasChance = True
            elif ChanceChestCard == 2: # advance to GO
                playerApos = 0
                playerAgoPasses += 1
                playerAspaceLandingCounts[playerApos] += 1
            elif ChanceChestCard == 3: # go to jail
                playerApos = -1
                playerAjailFails = 0
                playerAdoubles = 0
                playerAspaceLandingCounts[playerApos] += 1
            elif ChanceChestCard == 9: # go back 3 spaces
                playerApos -= 3
                playerAspaceLandingCounts[playerApos] += 1
            elif ChanceChestCard == 10: # go to kings cross (rail-1)
                if (playerApos > 5):
                    playerAgoPasses += 1
                playerApos = 5
                playerAspaceLandingCounts[playerApos] += 1
            elif ChanceChestCard == 11: # go to pall mall (pink-1)
                if (playerApos > 11):
                    playerAgoPasses += 1
                playerApos = 11
                playerAspaceLandingCounts[playerApos] += 1
            elif ChanceChestCard == 12: # go to trafalgar square (red-3)
                if (playerApos > 24):
                    playerAgoPasses += 1
                playerApos = 24
                playerAspaceLandingCounts[playerApos] += 1
            elif ChanceChestCard == 13: # go to mayfair (dblue-2)
                playerApos = 39
                playerAspaceLandingCounts[playerApos] += 1
            elif (ChanceChestCard == 14) or (ChanceChestCard == 15): # Advance to nearest railway
                playerApos += 10 - ((playerApos - 5) % 10)
                if playerApos == 45:
                    playerAgoPasses += 1
                    playerApos %= 40
                playerAspaceLandingCounts[playerApos] += 1
            elif (ChanceChestCard == 16): # Advance to nearest utility
                if (playerApos == 7) or (playerApos == 36):
                    if (playerApos == 36):
                        playerAgoPasses += 1
                    playerApos = 12
                    playerAspaceLandingCounts[playerApos] += 1
                elif (playerApos == 22):
                    playerApos = 27
                    playerAspaceLandingCounts[playerApos] += 1
        if (playerApos == 2) or (playerApos == 17) or (playerApos == 32): # if player A lands on chest
            if ChanceChestCard == 1: # get out of jail free
                playerAhasChance = True
            elif ChanceChestCard == 2: # advance to GO
                playerApos = 0
                playerAgoPasses += 1
                playerAspaceLandingCounts[playerApos] += 1
            elif ChanceChestCard == 3: # go to jail
                playerApos = -1
                playerAjailFails = 0
                playerAdoubles = 0
                playerAspaceLandingCounts[playerApos] += 1

    # player B logic

    if (RollA == RollB) and (playerBpos != -1): # Update the doubles counter
        playerBdoubles += 1
        if (playerBdoubles == 3):
            playerBpos = -1
            playerBturns += 1
            playerBspaceLandingCounts[playerBpos] += 1
    else:
        playerBdoubles = 0
        playerBturns += 1

    if (playerBpos == -1) and (playerBdoubles == 0): # if player B in jail
        if (playerBjailFails < 2): # if 1st or 2nd turn in jail, attempt to roll doubles
            if (RollA == RollB):
                playerBjailFails = 0
                playerBpos = 10
            else:
                playerBjailFails += 1
                playerBspaceLandingCounts[playerBpos] += 1 # landing on jail (not just visiting)
        elif (playerBjailFails == 2): # if 3rd roll in jail, use GOOJ cards, attempt to roll
            if (playerBhasChance):
                playerBjailFails = 0
                playerBhasChance = False
                playerBpos = 10
            elif (playerBhasChest):
                playerBjailFails = 0
                playerBhasChest = False
                playerBpos = 10
            else:
                playerBjailFails = 0
                playerBpos = 10
                if (RollA != RollB):
                    playerBpayedBailCount += 1 # failed to roll out of jail, have to pay the cost




    if playerBpos != -1: # if player A not in jail
        playerBpos += RollTot
        if playerBpos >= 40:
            playerBgoPasses += 1
        playerBpos %= 40
        playerBspaceLandingCounts[playerBpos] += 1
        if (playerBpos == 7) or (playerBpos == 22) or (playerBpos == 36): # if player B lands on chance
            if ChanceChestCard == 1: # get out of jail free
                playerBhasChance = True
            elif ChanceChestCard == 2: # advance to GO
                playerBpos = 0
                playerBgoPasses += 1
                playerBspaceLandingCounts[playerBpos] += 1
            elif ChanceChestCard == 3: # go to jail
                playerBpos = -1
                playerBjailFails = 0
                playerBdoubles = 0
                playerBspaceLandingCounts[playerBpos] += 1
            elif ChanceChestCard == 9: # go back 3 spaces
                playerBpos -= 3
                playerBspaceLandingCounts[playerBpos] += 1
            elif ChanceChestCard == 10: # go to kings cross (rail-1)
                if (playerBpos > 5):
                    playerBgoPasses += 1
                playerBpos = 5
                playerBspaceLandingCounts[playerBpos] += 1
            elif ChanceChestCard == 11: # go to pall mall (pink-1)
                if (playerBpos > 11):
                    playerBgoPasses += 1
                playerBpos = 11
                playerBspaceLandingCounts[playerBpos] += 1
            elif ChanceChestCard == 12: # go to trafalgar square (red-3)
                if (playerBpos > 24):
                    playerBgoPasses += 1
                playerBpos = 24
                playerBspaceLandingCounts[playerBpos] += 1
            elif ChanceChestCard == 13: # go to mayfair (dblue-2)
                playerBpos = 39
                playerBspaceLandingCounts[playerBpos] += 1
            elif (ChanceChestCard == 14) or (ChanceChestCard == 15): # Advance to nearest railway
                playerBpos += 10 - ((playerBpos - 5) % 10)
                if playerBpos == 45:
                    playerBgoPasses += 1
                    playerBpos %= 40
                playerBspaceLandingCounts[playerBpos] += 1
            elif (ChanceChestCard == 16): # Advance to nearest utility
                if (playerBpos == 7) or (playerBpos == 36):
                    if (playerBpos == 36):
                        playerBgoPasses += 1
                    playerBpos = 12
                    playerBspaceLandingCounts[playerBpos] += 1
                elif (playerBpos == 22):
                    playerBpos = 27
                    playerBspaceLandingCounts[playerBpos] += 1
        if (playerBpos == 2) or (playerBpos == 17) or (playerBpos == 32): # if player B lands on chest
            if ChanceChestCard == 1: # get out of jail free
                playerBhasChance = True
            elif ChanceChestCard == 2: # advance to GO
                playerBpos = 0
                playerBgoPasses += 1
                playerBspaceLandingCounts[playerBpos] += 1
            elif ChanceChestCard == 3: # go to jail
                playerBpos = -1
                playerBjailFails = 0
                playerBdoubles = 0
                playerBspaceLandingCounts[playerBpos] += 1

    # show statistics to the user

    # Update data
    if (playerAturns > 0 and playerAgoPasses > 0 and playerBturns > 0 and playerBgoPasses > 0 and iterations % interval >= interval - 101): # I add the constraint that it has to be within 101 iterations where we plan to calculate a benchmark otherwise we do a bunch of divisions for absolutely no reason
        data[iterations % 101][0] = [x / diceRolls for x in playerAspaceLandingCounts]
        data[iterations % 101][1] = [x / playerAturns for x in playerAspaceLandingCounts]
        data[iterations % 101][2] = [x / playerAgoPasses for x in playerAspaceLandingCounts]

        data[iterations % 101][3] = [x / diceRolls for x in playerBspaceLandingCounts]
        data[iterations % 101][4] = [x / playerBturns for x in playerBspaceLandingCounts]
        data[iterations % 101][5] = [x / playerBgoPasses for x in playerBspaceLandingCounts]

    
    # Decide if the benchmark is calculable

    if not (fullReadyForBenchmark): 
        if ((iterations % 101) != 100): # if I let diceRolls = 100, the next step will fail as it will try to access index 101 which is out of range. We can wait another iteration
            if (data[(iterations % 101)+1][0][-1] != 0): # if the next one has been filled in, that means that a full 101 values have been recorded, and we are fully ready to calculate the benchmark. We also use the jail space because it is the most likely space on the board to end up on
                fullReadyForBenchmark = True

    
    if (iterations % interval == 0):
        if not CONSTANTINTERVAL:
            interval = math.ceil(interval * intervalIncreaseRate)
        if (playerAgoPasses > 0 and playerAturns and playerBgoPasses > 0 and playerBturns > 0):

            # Calculate our benchmark

            if fullReadyForBenchmark:
                benchmark = 0
                for i in range(1,101):
                    p = i + iterations
                    p %= 101
                    q = p + 1
                    q %= 101

                    for space in range(41):
                        for statistic in range(6):
                            currentdifference = abs(data[p][statistic][space] - data[q][statistic][space])
                            if (currentdifference > benchmark):
                                benchmark = currentdifference
                benchmarkstring = f"BlueMushroom64's benchmark of data stability: {benchmark}"

            
            if (benchmark < lowesteverbenchmark):
                lowesteverbenchmark = benchmark

            # Save our results:

            with open("AspaceLandings","w") as file:
                for i in range(41):
                    file.write(str(playerAspaceLandingCounts[i])+"\n")

            with open("Aotherstats","w") as file:
                file.write(str(playerAgoPasses) + "\n") 
                file.write(str(playerApos) + "\n") 
                file.write(str(playerAhasChance) + "\n") 
                file.write(str(playerAhasChest) + "\n") 
                file.write(str(playerAjailFails) + "\n") 
                file.write(str(playerAdoubles) + "\n") 
                file.write(str(playerApayedBailCount) + "\n") 
                file.write(str(playerAturns) + "\n") 

            with open("BspaceLandings","w") as file:
                for i in range(41):
                    file.write(str(playerBspaceLandingCounts[i])+"\n")

            with open("Botherstats","w") as file:
                file.write(str(playerBgoPasses) + "\n") 
                file.write(str(playerBpos) + "\n") 
                file.write(str(playerBhasChance) + "\n") 
                file.write(str(playerBhasChest) + "\n") 
                file.write(str(playerBjailFails) + "\n") 
                file.write(str(playerBdoubles) + "\n") 
                file.write(str(playerBpayedBailCount) + "\n") 
                file.write(str(playerBturns) + "\n") 

            with open("diceRolls","w") as file:
                file.write(str(diceRolls))            

            # Generate output table

            o = [[f.format(x) for x in row] for row in data[iterations % 101]]
            af = f"{'A Turns: ' + str(playerAturns):^18}|{'A laps: ' + str(playerAgoPasses):^17}|{'A bails: ' + str(playerApayedBailCount):^18}"
            bf = f"{'B Turns: ' + str(playerBturns):^18}|{'B laps: ' + str(playerBgoPasses):^17}|{'B bails: ' + str(playerBpayedBailCount):^18}"
            iterationspersecondstring = "Iterations per second: " + str(iterations / (time.perf_counter() - startTime))
            print("+-------------------------------------------------------+   +-------------------------------------------------------+")
            print("|               Results for Player A:                   |   |               Results for Player B:                   |")
            print("+----------+--------------+--------------+--------------+   +----------+--------------+--------------+--------------+")
            print("|  Space:  |   per roll:  |   per turn:  |   per lap:   |   |  Space:  |   per roll:  |   per turn:  |   per lap:   |")
            print("+----------+--------------+--------------+--------------+   +----------+--------------+--------------+--------------+")
            print("|       GO | "+ o[0][0]+" | "+ o[1][0]+" | "+ o[2][0]+" |   |       GO | "+ o[3][0]+" | "+ o[4][0]+" | "+ o[5][0]+" |")
            print("|  Brown-1 | "+ o[0][1]+" | "+ o[1][1]+" | "+ o[2][1]+" |   |  Brown-1 | "+ o[3][1]+" | "+ o[4][1]+" | "+ o[5][1]+" |")
            print("|  Chest-1 | "+ o[0][2]+" | "+ o[1][2]+" | "+ o[2][2]+" |   |  Chest-1 | "+ o[3][2]+" | "+ o[4][2]+" | "+ o[5][2]+" |")
            print("|  Brown-2 | "+ o[0][3]+" | "+ o[1][3]+" | "+ o[2][3]+" |   |  Brown-2 | "+ o[3][3]+" | "+ o[4][3]+" | "+ o[5][3]+" |")
            print("|  Inc.TAX | "+ o[0][4]+" | "+ o[1][4]+" | "+ o[2][4]+" |   |  Inc.TAX | "+ o[3][4]+" | "+ o[4][4]+" | "+ o[5][4]+" |")
            print("|   Rail-1 | "+ o[0][5]+" | "+ o[1][5]+" | "+ o[2][5]+" |   |   Rail-1 | "+ o[3][5]+" | "+ o[4][5]+" | "+ o[5][5]+" |")
            print("|  LBlue-1 | "+ o[0][6]+" | "+ o[1][6]+" | "+ o[2][6]+" |   |  LBlue-1 | "+ o[3][6]+" | "+ o[4][6]+" | "+ o[5][6]+" |")
            print("| Chance-1 | "+ o[0][7]+" | "+ o[1][7]+" | "+ o[2][7]+" |   | Chance-1 | "+ o[3][7]+" | "+ o[4][7]+" | "+ o[5][7]+" |")
            print("|  LBlue-2 | "+ o[0][8]+" | "+ o[1][8]+" | "+ o[2][8]+" |   |  LBlue-2 | "+ o[3][8]+" | "+ o[4][8]+" | "+ o[5][8]+" |")
            print("|  LBlue-3 | "+ o[0][9]+" | "+ o[1][9]+" | "+ o[2][9]+" |   |  LBlue-3 | "+ o[3][9]+" | "+ o[4][9]+" | "+ o[5][9]+" |")
            print("| Jst.Vstn | "+o[0][10]+" | "+o[1][10]+" | "+o[2][10]+" |   | Jst.Vstn | "+o[3][10]+" | "+o[4][10]+" | "+o[5][10]+" |")
            print("|   Pink-1 | "+o[0][11]+" | "+o[1][11]+" | "+o[2][11]+" |   |   Pink-1 | "+o[3][11]+" | "+o[4][11]+" | "+o[5][11]+" |")
            print("|   Util-1 | "+o[0][12]+" | "+o[1][12]+" | "+o[2][12]+" |   |   Util-1 | "+o[3][12]+" | "+o[4][12]+" | "+o[5][12]+" |")
            print("|   Pink-2 | "+o[0][13]+" | "+o[1][13]+" | "+o[2][13]+" |   |   Pink-2 | "+o[3][13]+" | "+o[4][13]+" | "+o[5][13]+" |")
            print("|   Pink-3 | "+o[0][14]+" | "+o[1][14]+" | "+o[2][14]+" |   |   Pink-3 | "+o[3][14]+" | "+o[4][14]+" | "+o[5][14]+" |")
            print("|   Rail-2 | "+o[0][15]+" | "+o[1][15]+" | "+o[2][15]+" |   |   Rail-2 | "+o[3][15]+" | "+o[4][15]+" | "+o[5][15]+" |")
            print("| Orange-1 | "+o[0][16]+" | "+o[1][16]+" | "+o[2][16]+" |   | Orange-1 | "+o[3][16]+" | "+o[4][16]+" | "+o[5][16]+" |")
            print("|  Chest-2 | "+o[0][17]+" | "+o[1][17]+" | "+o[2][17]+" |   |  Chest-2 | "+o[3][17]+" | "+o[4][17]+" | "+o[5][17]+" |")
            print("| Orange-2 | "+o[0][18]+" | "+o[1][18]+" | "+o[2][18]+" |   | Orange-2 | "+o[3][18]+" | "+o[4][18]+" | "+o[5][18]+" |")
            print("| Orange-3 | "+o[0][19]+" | "+o[1][19]+" | "+o[2][19]+" |   | Orange-3 | "+o[3][19]+" | "+o[4][19]+" | "+o[5][19]+" |")
            print("| Fr.Prkng | "+o[0][20]+" | "+o[1][20]+" | "+o[2][20]+" |   | Fr.Prkng | "+o[3][20]+" | "+o[4][20]+" | "+o[5][20]+" |")
            print("|    Red-1 | "+o[0][21]+" | "+o[1][21]+" | "+o[2][21]+" |   |    Red-1 | "+o[3][21]+" | "+o[4][21]+" | "+o[5][21]+" |")
            print("| Chance-2 | "+o[0][22]+" | "+o[1][22]+" | "+o[2][22]+" |   | Chance-2 | "+o[3][22]+" | "+o[4][22]+" | "+o[5][22]+" |")
            print("|    Red-2 | "+o[0][23]+" | "+o[1][23]+" | "+o[2][23]+" |   |    Red-2 | "+o[3][23]+" | "+o[4][23]+" | "+o[5][23]+" |")
            print("|    Red-3 | "+o[0][24]+" | "+o[1][24]+" | "+o[2][24]+" |   |    Red-3 | "+o[3][24]+" | "+o[4][24]+" | "+o[5][24]+" |")
            print("|   Rail-3 | "+o[0][25]+" | "+o[1][25]+" | "+o[2][25]+" |   |   Rail-3 | "+o[3][25]+" | "+o[4][25]+" | "+o[5][25]+" |")
            print("| Yellow-1 | "+o[0][26]+" | "+o[1][26]+" | "+o[2][26]+" |   | Yellow-1 | "+o[3][26]+" | "+o[4][26]+" | "+o[5][26]+" |")
            print("|   Util-2 | "+o[0][27]+" | "+o[1][27]+" | "+o[2][27]+" |   |   Util-2 | "+o[3][27]+" | "+o[4][27]+" | "+o[5][27]+" |")
            print("| Yellow-2 | "+o[0][28]+" | "+o[1][28]+" | "+o[2][28]+" |   | Yellow-2 | "+o[3][28]+" | "+o[4][28]+" | "+o[5][28]+" |")
            print("| Yellow-3 | "+o[0][29]+" | "+o[1][29]+" | "+o[2][29]+" |   | Yellow-3 | "+o[3][29]+" | "+o[4][29]+" | "+o[5][29]+" |")
            print("| GOTOJAIL | "+o[0][30]+" | "+o[1][30]+" | "+o[2][30]+" |   | GOTOJAIL | "+o[3][30]+" | "+o[4][30]+" | "+o[5][30]+" |")
            print("|  Green-1 | "+o[0][31]+" | "+o[1][31]+" | "+o[2][31]+" |   |  Green-1 | "+o[3][31]+" | "+o[4][31]+" | "+o[5][31]+" |")
            print("|  Chest-3 | "+o[0][32]+" | "+o[1][32]+" | "+o[2][32]+" |   |  Chest-3 | "+o[3][32]+" | "+o[4][32]+" | "+o[5][32]+" |")
            print("|  Green-2 | "+o[0][33]+" | "+o[1][33]+" | "+o[2][33]+" |   |  Green-2 | "+o[3][33]+" | "+o[4][33]+" | "+o[5][33]+" |")
            print("|  Green-3 | "+o[0][34]+" | "+o[1][34]+" | "+o[2][34]+" |   |  Green-3 | "+o[3][34]+" | "+o[4][34]+" | "+o[5][34]+" |")
            print("|   Rail-4 | "+o[0][35]+" | "+o[1][35]+" | "+o[2][35]+" |   |   Rail-4 | "+o[3][35]+" | "+o[4][35]+" | "+o[5][35]+" |")
            print("| Chance-3 | "+o[0][36]+" | "+o[1][36]+" | "+o[2][36]+" |   | Chance-3 | "+o[3][36]+" | "+o[4][36]+" | "+o[5][36]+" |")
            print("|  DBlue-1 | "+o[0][37]+" | "+o[1][37]+" | "+o[2][37]+" |   |  DBlue-1 | "+o[3][37]+" | "+o[4][37]+" | "+o[5][37]+" |")
            print("|  Spr.TAX | "+o[0][38]+" | "+o[1][38]+" | "+o[2][38]+" |   |  Spr.TAX | "+o[3][38]+" | "+o[4][38]+" | "+o[5][38]+" |")
            print("|  DBlue-2 | "+o[0][39]+" | "+o[1][39]+" | "+o[2][39]+" |   |  DBlue-2 | "+o[3][39]+" | "+o[4][39]+" | "+o[5][39]+" |")
            print("|     JAIL | "+o[0][40]+" | "+o[1][40]+" | "+o[2][40]+" |   |     JAIL | "+o[3][40]+" | "+o[4][40]+" | "+o[5][40]+" |")                        
            print("+----------+--------------+--------------+--------------+   +----------+--------------+--------------+--------------+")
            print("|"                        + af +                       "|   |"                      + bf +                         "|")
            print("+-------------------------------------------------------+---+-------------------------------------------------------+")
            print("| Dice Rolls: "+ f"{diceRolls:<}{benchmarkstring:>{101 - len(str(diceRolls))}}"                                  +" |")
            print("+-------------------------------------------------------------------------------------------------------------------+")
            print("| Iterations: "+ f"{iterations:<}{iterationspersecondstring:>{101 - len(str(iterations))}}"                      +" |")
            print("+-------------------------------------------------------------------------------------------------------------------+")
            