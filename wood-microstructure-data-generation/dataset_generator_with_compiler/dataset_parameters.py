import json
import random

list_samples = []

number_slices = 100

for n in range(number_slices):
    sizeX = random.randint(5,10)*100
    sizeY = random.randint(5,10)*100
    saveSlice = random.randint(1,300)
    
    cellR = round(random.uniform(10,20),3)
    cellLength = random.randint(2100,2500)
    cellLengthVariance = random.randint(530,630)

    rayCellLength = random.randint(50,70)
    rayCell_variance = random.randint(13,17)

    rayCellNum = round(random.uniform(9,13),3)
    rayCellNumStd = round(random.uniform(2,4),3)

    vesselLength = random.randint(700,900)
    vesselLengthVariance = random.randint(180,220)

    raywHeight = random.randint(38,46)
    raySpace = random.randint(18,22)

    isExistVessel = random.randint(0,1)
    isExistRayCell = random.randint(0,1)

    sample = {"sizeVolume": [sizeX,sizeY,300], "random_seed": n, "saveSlice": saveSlice, "cellR": cellR, "cellLength": cellLength, "rayCellLength": rayCellLength, "rayCell_variance": rayCell_variance, "rayCellNum": rayCellNum, "rayCellNumStd": rayCellNumStd, "vesselLength": vesselLength, "vesselLengthVariance": vesselLengthVariance, "raywHeight": raywHeight, "raySpace": raySpace, "isExistVessel": isExistVessel, "isExistRayCell": isExistRayCell}
    list_samples.append(sample)

dataset_params = {"Dataset_params": list_samples}

with open("dataset_parameters.json","w") as file:
    json.dump(dataset_params, file, indent=4)
