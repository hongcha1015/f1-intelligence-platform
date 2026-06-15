import fastf1

session = fastf1.get_session(2024, "Monza", "R")
session.load()

laps = session.laps
print(laps.columns)
print(laps["Driver"].unique())

## group by each driver and compare their values
##    table  sort subtables  choose column  do operation
#print(laps.groupby("Driver")["LapTime"].count())
#driver_grouped_laps = laps.groupby("Driver")
#print(laps.groupby("Driver")["LapTime"].mean().sort_values())
#print(driver_grouped_laps["LapTime"].min())
#print(laps.groupby("Compound")["TyreLife"].mean())

## group within a group
#print(laps.groupby(["Driver", "Compound"])["LapTime"].mean())

## extracting drivers and comparing with themselves (within their own grouped table!)
ver = laps[laps["Driver"] == "VER"]
ver.sort_values("LapTime")
print(ver[["LapNumber", "LapTime", "Compound"]].sort_values("LapTime"))