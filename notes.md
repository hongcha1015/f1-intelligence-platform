**After extracting *laps* from a *session***

groupby("Column name")
↓
Split into piles based on elements in *column name*
you can split with ["group1", "subgroup1"] so it will group by "group1"s and then by "subgroup1"s within the initial groups
It will be like:
(VER, SOFT)
(VER, MEDIUM)
(VER, HARD)

(NOR, SOFT)
(NOR, MEDIUM)
(NOR, HARD)

(LEC, SOFT)
(LEC, MEDIUM)
(LEC, HARD)
...

If we then use ["LapTime"].mean():
(VER, SOFT)
↓
Average all VER laps on SOFT

(VER, MEDIUM)
↓
Average all VER laps on MEDIUM

(NOR, HARD)
↓
Average all NOR laps on HARD

Then we use .sort_values("LapTime") we get:
VER SOFT      1:23.5
NOR SOFT      1:23.7
NOR MEDIUM    1:24.0
VER MEDIUM    1:24.1
LEC HARD      1:24.9
...

* if we want to sort WITHIN each subgroup then we ened to isolate the subgroup first, eg:
ver_soft = laps[
    (laps["Driver"] == "VER") &
    (laps["Compound"] == "SOFT")
]
then do ver_soft.sort_values("LapTime") to get sorted lap times for all verstappen on soft compound

mean()/min()/max()/count()
↓
Create summaries (can get information for the whole laps set, or a driver or a driver AND a specific compound, based on the grouping)


sort_values()
↓
Rank things