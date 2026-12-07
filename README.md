# Another Monopoly Simulator
Simulates and tracks 2 players who move around a board. One player pays the jail bill immediately, another attempts to roll. Tracks the amount of times the player lands on each space, passes GO and how many times the jail bill is payed.

Player A attempts to pay the jail bill immediately. When they are in jail. They will first use any chance/community get out of jail cards they have, then pay the bail. This means Player A lands on the in-jail spot once every time they go to jail

Player B attempts to roll to escape. Before their 3rd roll, they will use any chance/community get out of jail cards they have, otherwise they will roll. This means Player B can land on the in-jail spot up to three times every time they go to jail.

Note the difference between "JUST VISITING" and "JAIL"


## what is BlueMushroom64's benchmark of data stability?

we calculate every value in the main table as seen here for 101 iterations.

We then find the value that had the largest difference between 2 consecutive iterations

that is our benchmark


## how to use?

1. download the python
2. download the file
3. you may choose to open the file to change how often it prints. By default it prints every 5 million iterations. You can change if that number remains constant, the starting number and the factor it increases by in the code
4. run the python
5. behold your beautiful results
6. want to leave? the program stores the saved information every print statement. The files are created in the same folder as you place the python file and will be re-opened when you re-run the python file
7. profit
8. win monopoly because you're a nerd (someone had to say it)

## example result:

```
+-------------------------------------------------------+   +-------------------------------------------------------+
|               Results for Player A:                   |   |               Results for Player B:                   |
+----------+--------------+--------------+--------------+   +----------+--------------+--------------+--------------+
|  Space:  |   per roll:  |   per turn:  |   per lap:   |   |  Space:  |   per roll:  |   per turn:  |   per lap:   |
+----------+--------------+--------------+--------------+   +----------+--------------+--------------+--------------+
|       GO | 0.0330105912 | 0.0393313553 | 0.1766136989 |   |       GO | 0.0323466474 | 0.0383947294 | 0.1765040875 |
|  Brown-1 | 0.0232397114 | 0.0276895782 | 0.1243374095 |   |  Brown-1 | 0.0227759002 | 0.0270344718 | 0.1242799428 |
|  Chest-1 | 0.0231877749 | 0.0276276970 | 0.1240595378 |   |  Chest-1 | 0.0227230507 | 0.0269717406 | 0.1239915616 |
|  Brown-2 | 0.0229834551 | 0.0273842548 | 0.1229663837 |   |  Brown-2 | 0.0225254732 | 0.0267372206 | 0.1229134519 |
|  Inc.TAX | 0.0251290963 | 0.0299407366 | 0.1344460212 |   |  Inc.TAX | 0.0246303535 | 0.0292356653 | 0.1343990309 |
|   Rail-1 | 0.0319525841 | 0.0380707643 | 0.1709531352 |   |   Rail-1 | 0.0313501780 | 0.0372119431 | 0.1710667104 |
|  LBlue-1 | 0.0245483543 | 0.0292487959 | 0.1313389276 |   |  LBlue-1 | 0.0240618386 | 0.0285608512 | 0.1312968486 |
| Chance-1 | 0.0250313275 | 0.0298242473 | 0.1339229374 |   | Chance-1 | 0.0245374257 | 0.0291253622 | 0.1338919574 |
|  LBlue-2 | 0.0251413083 | 0.0299552869 | 0.1345113579 |   |  LBlue-2 | 0.0246447655 | 0.0292527720 | 0.1344776720 |
|  LBlue-3 | 0.0248679265 | 0.0296295588 | 0.1330487072 |   |  LBlue-3 | 0.0243756634 | 0.0289333540 | 0.1330092782 |
| Jst.Vstn | 0.0244617417 | 0.0291455990 | 0.1308755318 |   | Jst.Vstn | 0.0239780672 | 0.0284614165 | 0.1308397382 |
|   Pink-1 | 0.0289096409 | 0.0344451680 | 0.1546727408 |   |   Pink-1 | 0.0283735590 | 0.0336787644 | 0.1548243647 |
|   Util-1 | 0.0272819412 | 0.0325058014 | 0.1459642004 |   |   Util-1 | 0.0272973119 | 0.0324012838 | 0.1489516692 |
|   Pink-2 | 0.0239779740 | 0.0285692010 | 0.1282872715 |   |   Pink-2 | 0.0232854440 | 0.0276392886 | 0.1270603411 |
|   Pink-3 | 0.0241288517 | 0.0287489683 | 0.1290944993 |   |   Pink-3 | 0.0240021393 | 0.0284899894 | 0.1309710908 |
|   Rail-2 | 0.0281800455 | 0.0335758719 | 0.1507692496 |   |   Rail-2 | 0.0272157848 | 0.0323045131 | 0.1485068052 |
| Orange-1 | 0.0258284126 | 0.0307739558 | 0.1381875128 |   | Orange-1 | 0.0254748452 | 0.0302380576 | 0.1390071200 |
|  Chest-2 | 0.0266352192 | 0.0317352471 | 0.1425040998 |   |  Chest-2 | 0.0255059146 | 0.0302749363 | 0.1391766551 |
| Orange-2 | 0.0267713066 | 0.0318973921 | 0.1432321964 |   | Orange-2 | 0.0264199910 | 0.0313599241 | 0.1441644432 |
| Orange-3 | 0.0284761701 | 0.0339286975 | 0.1523535793 |   | Orange-3 | 0.0275704990 | 0.0327255507 | 0.1504423536 |
| Fr.Prkng | 0.0267979731 | 0.0319291647 | 0.1433748679 |   | Fr.Prkng | 0.0266314596 | 0.0316109325 | 0.1453183517 |
|    Red-1 | 0.0264837346 | 0.0315547567 | 0.1416936247 |   |    Red-1 | 0.0257477061 | 0.0305619373 | 0.1404960247 |
| Chance-2 | 0.0262742441 | 0.0313051536 | 0.1405728059 |   | Chance-2 | 0.0262807969 | 0.0311947038 | 0.1434049105 |
|    Red-2 | 0.0259283559 | 0.0308930358 | 0.1387222302 |   |    Red-2 | 0.0253688639 | 0.0301122602 | 0.1384288182 |
|    Red-3 | 0.0302493962 | 0.0360414554 | 0.1618407173 |   |    Red-3 | 0.0296178935 | 0.0351557610 | 0.1616142531 |
|   Rail-3 | 0.0285208412 | 0.0339819221 | 0.1525925795 |   |   Rail-3 | 0.0279611695 | 0.0331892676 | 0.1525741027 |
| Yellow-1 | 0.0251202831 | 0.0299302359 | 0.1343988688 |   | Yellow-1 | 0.0245723719 | 0.0291668425 | 0.1340826463 |
|   Util-2 | 0.0265048534 | 0.0315799193 | 0.1418066149 |   |   Util-2 | 0.0259865614 | 0.0308454530 | 0.1417993727 |
| Yellow-2 | 0.0245094597 | 0.0292024539 | 0.1311308334 |   | Yellow-2 | 0.0240076790 | 0.0284965650 | 0.1310013192 |
| Yellow-3 | 0.0241782673 | 0.0288078459 | 0.1293588836 |   | Yellow-3 | 0.0236962234 | 0.0281268743 | 0.1293018174 |
| GOTOJAIL | 0.0247224207 | 0.0294561920 | 0.1322702199 |   | GOTOJAIL | 0.0242381761 | 0.0287701597 | 0.1322590591 |
|  Green-1 | 0.0251175225 | 0.0299269466 | 0.1343840987 |   |  Green-1 | 0.0246211328 | 0.0292247205 | 0.1343487168 |
|  Chest-3 | 0.0252913254 | 0.0301340288 | 0.1353139817 |   |  Chest-3 | 0.0247882654 | 0.0294231031 | 0.1352606997 |
|  Green-2 | 0.0269082468 | 0.0320605532 | 0.1439648554 |   |  Green-2 | 0.0263677673 | 0.0312979356 | 0.1438794767 |
|  Green-3 | 0.0253888022 | 0.0302501702 | 0.1358355034 |   |  Green-3 | 0.0248763394 | 0.0295276449 | 0.1357412882 |
|   Rail-4 | 0.0254018341 | 0.0302656974 | 0.1359052269 |   |   Rail-4 | 0.0248894377 | 0.0295431923 | 0.1358127610 |
| Chance-3 | 0.0250764240 | 0.0298779788 | 0.1341642134 |   | Chance-3 | 0.0245720712 | 0.0291664856 | 0.1340810055 |
|  DBlue-1 | 0.0247971937 | 0.0295452823 | 0.1326702716 |   |  DBlue-1 | 0.0243020589 | 0.0288459872 | 0.1326076450 |
|  Spr.TAX | 0.0242945028 | 0.0289463378 | 0.1299807682 |   |  Spr.TAX | 0.0238089956 | 0.0282607323 | 0.1299171747 |
|  DBlue-2 | 0.0285891984 | 0.0340633681 | 0.1529583050 |   |  DBlue-2 | 0.0280546191 | 0.0333001901 | 0.1530840240 |
|     JAIL | 0.0132306704 | 0.0157640375 | 0.0707869066 |   |     JAIL | 0.0327621320 | 0.0388879001 | 0.1787712386 |
+----------+--------------+--------------+--------------+   +----------+--------------+--------------+--------------+
|A Turns: 8468481769|A laps: 1885906177|A bails: 77533579 |   |B Turns: 8500585304|B laps: 1849122457|B bails: 37105392 |
+-------------------------------------------------------+---+-------------------------------------------------------+
| Dice Rolls: 10090000000                      BlueMushroom64's benchmark of data stability: 3.7197523949927813e-09 |
+-------------------------------------------------------------------------------------------------------------------+
| Iterations: 7715000000                                                  Iterations per second: 332348.80206156353 |
+-------------------------------------------------------------------------------------------------------------------+
```

## contact

any issues or queries best place to reach me is on the discord @bluemushroom64 I am generally chronically online so you shouldn't wait too long for a response from me and my DMs are always open :3
