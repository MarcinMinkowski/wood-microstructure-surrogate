import json
import random

list_samples = []

number_slices = 100

#sample1 = {"size_volume": [500,1200,300], "random_seed": 1, "slice": 70}
#sample2 = {"size_volume": [700,900,300], "random_seed": 2, "slice": 100}
#sample3 = {"size_volume": [600,800,300], "random_seed": 3, "slice": 150}

#list_samples.append(sample1)
#list_samples.append(sample2)
#list_samples.append(sample3)

for n in range(number_slices):
    sizeX = random.randint(5,10)*100
    sizeY = random.randint(5,10)*100
    slice = random.randint(1,300)
    sample = {"size_volume": [sizeX,sizeY,300], "random_seed": n, "slice": slice}
    list_samples.append(sample)

dataset_params = {"Dataset_params": list_samples}

with open("dataset_parameters.json","w") as file:
    json.dump(dataset_params, file, indent=4)
