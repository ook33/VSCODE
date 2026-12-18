muscles = "traps biceps delts biceps biceps lats lats calves traps traps calves delts calves delts biceps lats biceps calves biceps triceps triceps lats triceps biceps traps lats calves delts triceps calves triceps calves delts triceps delts calves calves lats lats traps calves delts biceps traps biceps delts delts biceps biceps calves triceps calves calves calves triceps lats calves calves calves biceps"

muscles_list = muscles.split(" ")
points = 0
print(muscles_list)
for muscle in muscles_list:
    if muscle == "lats":
        points += 6
    if muscle == "traps":
        points += 5
    if muscle == "delts":
        points += 4
    if muscle == "biceps":
        points += 3
    if muscle == "triceps":
        points += 2
    if muscle == "calves":
        points += 1

print(points)