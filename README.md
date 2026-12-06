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
3. you may choose to open the file to change how often it prints. By default it prints every 3.5 million iterations. You can change if that number remains constant, the starting number and the factor it increases by in the code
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
|       GO | 0.0330120536 | 0.0393336109 | 0.1766233527 |   |       GO | 0.0323459405 | 0.0383943112 | 0.1765035971 |  
|  Brown-1 | 0.0232375070 | 0.0276873129 | 0.1243269033 |   |  Brown-1 | 0.0227724748 | 0.0270307022 | 0.1242636220 |  
|  Chest-1 | 0.0231865730 | 0.0276266254 | 0.1240543926 |   |  Chest-1 | 0.0227180432 | 0.0269660924 | 0.1239666025 |  
|  Brown-2 | 0.0229821127 | 0.0273830126 | 0.1229604754 |   |  Brown-2 | 0.0225223351 | 0.0267337888 | 0.1228986728 |  
|  Inc.TAX | 0.0251263560 | 0.0299378620 | 0.1344327524 |   |  Inc.TAX | 0.0246346181 | 0.0292410478 | 0.1344248656 |  
|   Rail-1 | 0.0319532013 | 0.0380719963 | 0.1709582083 |   |   Rail-1 | 0.0313509103 | 0.0372132201 | 0.1710739695 |  
|  LBlue-1 | 0.0245507390 | 0.0292520188 | 0.1313530469 |   |  LBlue-1 | 0.0240596954 | 0.0285586203 | 0.1312876583 |  
| Chance-1 | 0.0250281131 | 0.0298208064 | 0.1339071265 |   | Chance-1 | 0.0245339384 | 0.0291215420 | 0.1338754820 |  
|  LBlue-2 | 0.0251368999 | 0.0299504251 | 0.1344891655 |   |  LBlue-2 | 0.0246396053 | 0.0292469676 | 0.1344520797 |  
|  LBlue-3 | 0.0248691237 | 0.0296313718 | 0.1330564908 |   |  LBlue-3 | 0.0243780080 | 0.0289364541 | 0.1330246093 |  
| Jst.Vstn | 0.0244632454 | 0.0291477709 | 0.1308849329 |   | Jst.Vstn | 0.0239747807 | 0.0284578273 | 0.1308243001 |  
|   Pink-1 | 0.0289144194 | 0.0344513109 | 0.1546999094 |   |   Pink-1 | 0.0283761271 | 0.0336821819 | 0.1548413317 |  
|   Util-1 | 0.0272816088 | 0.0325058294 | 0.1459639339 |   |   Util-1 | 0.0272972015 | 0.0324015079 | 0.1489539081 |  
|   Pink-2 | 0.0239777441 | 0.0285692998 | 0.1282873706 |   |   Pink-2 | 0.0232860341 | 0.0276402919 | 0.1270659845 |  
|   Pink-3 | 0.0241256749 | 0.0287455582 | 0.1290788403 |   |   Pink-3 | 0.0240013438 | 0.0284893575 | 0.1309692487 |  
|   Rail-2 | 0.0281750787 | 0.0335703921 | 0.1507442380 |   |   Rail-2 | 0.0272128716 | 0.0323014092 | 0.1484937414 |  
| Orange-1 | 0.0258280293 | 0.0307739005 | 0.1381868933 |   | Orange-1 | 0.0254807652 | 0.0302454160 | 0.1390420759 |  
|  Chest-2 | 0.0266327442 | 0.0317327122 | 0.1424923341 |   |  Chest-2 | 0.0255028953 | 0.0302716842 | 0.1391628342 |  
| Orange-2 | 0.0267745679 | 0.0319016940 | 0.1432511289 |   | Orange-2 | 0.0264226667 | 0.0313634438 | 0.1441817937 |  
| Orange-3 | 0.0284811826 | 0.0339351125 | 0.1523819759 |   | Orange-3 | 0.0275668445 | 0.0327215715 | 0.1504252819 |  
| Fr.Prkng | 0.0268052219 | 0.0319382181 | 0.1434151361 |   | Fr.Prkng | 0.0266331149 | 0.0316132437 | 0.1453301560 |  
|    Red-1 | 0.0264843920 | 0.0315559516 | 0.1416986098 |   |    Red-1 | 0.0257494960 | 0.0305643968 | 0.1405084718 |  
| Chance-2 | 0.0262748062 | 0.0313062318 | 0.1405772696 |   | Chance-2 | 0.0262797129 | 0.0311937590 | 0.1434017309 |  
|    Red-2 | 0.0259256226 | 0.0308901822 | 0.1387090437 |   |    Red-2 | 0.0253731429 | 0.0301176695 | 0.1384548086 |  
|    Red-3 | 0.0302420664 | 0.0360331921 | 0.1618031771 |   |    Red-3 | 0.0296156267 | 0.0351534557 | 0.1616049668 |  
|   Rail-3 | 0.0285215731 | 0.0339832375 | 0.1525980761 |   |   Rail-3 | 0.0279612298 | 0.0331897030 | 0.1525773426 |  
| Yellow-1 | 0.0251245753 | 0.0299357404 | 0.1344232252 |   | Yellow-1 | 0.0245737729 | 0.0291688252 | 0.1340928490 |  
|   Util-2 | 0.0265074650 | 0.0315834430 | 0.1418220568 |   |   Util-2 | 0.0259838568 | 0.0308425808 | 0.1417873194 |  
| Yellow-2 | 0.0245085966 | 0.0292018065 | 0.1311275741 |   | Yellow-2 | 0.0240121472 | 0.0285021810 | 0.1310281998 |  
| Yellow-3 | 0.0241777741 | 0.0288076339 | 0.1293575845 |   | Yellow-3 | 0.0236935901 | 0.0281240569 | 0.1292899148 |  
| GOTOJAIL | 0.0247193037 | 0.0294528624 | 0.1322549136 |   | GOTOJAIL | 0.0242418248 | 0.0287748061 | 0.1322814926 |  
|  Green-1 | 0.0251172299 | 0.0299269885 | 0.1343839257 |   |  Green-1 | 0.0246190305 | 0.0292225455 | 0.1343398084 |  
|  Chest-3 | 0.0252929677 | 0.0301363787 | 0.1353241700 |   |  Chest-3 | 0.0247836595 | 0.0294179585 | 0.1352381469 |  
|  Green-2 | 0.0269050704 | 0.0320571868 | 0.1439493524 |   |  Green-2 | 0.0263659710 | 0.0312961466 | 0.1438724198 |  
|  Green-3 | 0.0253909526 | 0.0302531270 | 0.1358484157 |   |  Green-3 | 0.0248765575 | 0.0295282275 | 0.1357450679 |  
|   Rail-4 | 0.0254030524 | 0.0302675437 | 0.1359131525 |   |   Rail-4 | 0.0248939984 | 0.0295489297 | 0.1358402384 |  
| Chance-3 | 0.0250763081 | 0.0298782304 | 0.1341649828 |   | Chance-3 | 0.0245713883 | 0.0291659946 | 0.1340798365 |  
|  DBlue-1 | 0.0247939962 | 0.0295418580 | 0.1326545387 |   |  DBlue-1 | 0.0242997540 | 0.0288435675 | 0.1325975975 |  
|  Spr.TAX | 0.0242953903 | 0.0289477728 | 0.1299868632 |   |  Spr.TAX | 0.0238101452 | 0.0282624066 | 0.1299259260 |  
|  DBlue-2 | 0.0285914265 | 0.0340664673 | 0.1529718104 |   |  DBlue-2 | 0.0280600953 | 0.0333070554 | 0.1531168265 |  
|     JAIL | 0.0132321736 | 0.0157660342 | 0.0707956822 |   |     JAIL | 0.0327682026 | 0.0388955321 | 0.1788077746 |  
+----------+--------------+--------------+--------------+   +----------+--------------+--------------+--------------+  
|A Turns: 1802347764|A laps: 401378662|A bails: 16506124 |   |B Turns: 1809184132|B laps: 393546532| B bails: 7901680 |  
+-------------------------------------------------------+---+-------------------------------------------------------+  
| Dice Rolls: 2147483648                        BlueMushroom64's benchmark of data stability: 9.458583041799251e-09 |  
+-------------------------------------------------------------------------------------------------------------------+  
| Iterations: 2147483648                                                  Iterations per second: 346321.24243087554 |  
+-------------------------------------------------------------------------------------------------------------------+  
```

## contact

any issues or queries best place to reach me is on the discord @bluemushroom64 I am generally chronically online so you shouldn't wait too long for a response from me and my DMs are always open :3
