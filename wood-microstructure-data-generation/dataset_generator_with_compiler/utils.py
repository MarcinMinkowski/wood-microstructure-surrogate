import json
import numpy as np
import matlab



# Loads parameters from json file and converts the values to be used in matlab function
def load_params(json_file):
    # Load JSON data
    with open(json_file, 'r') as file:
        data = json.load(file)

    # Extract the list of parameter sets
    json_params_list = data.get('Dataset_params', [])

    # Ensure the structure is a list of dictionaries
    if not isinstance(json_params_list, list) or not all(isinstance(entry, dict) for entry in json_params_list):
        raise ValueError("Dataset_params should be a list of dictionaries.")

    # Convert the parameters to MATLAB-compatible types
    processed_params_list = []
    for json_params in json_params_list:
        matlab_params = {}
        for key, value in json_params.items():
            if isinstance(value, list):
                # Convert lists to NumPy arrays (MATLAB-compatible double format)
                matlab_params[key] =  matlab.double(value) # np.array(value, dtype=np.float64)
            elif isinstance(value, (int, float)):
                # Convert numbers to float64
                matlab_params[key] = matlab.double(value) #float(value)
            else:
                # Leave other types (e.g., boolean) as-is
                matlab_params[key] = value

        processed_params_list.append(matlab_params)

    return processed_params_list, json_params_list


#Writes used params to folder
def write_params(params, folder):
    with open(folder+"/parameters.json", 'w') as file:
        json.dump(params, file, indent=4)  
