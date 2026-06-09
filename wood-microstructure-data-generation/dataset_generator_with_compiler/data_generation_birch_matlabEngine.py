import matlab.engine
import json
from utils import load_params, write_params


# Loads parameters from json file
#def load_params(json_file):
    #with open(json_file, 'r') as file:
        #data = json.load(file)
    #return data['Dataset_params']

#Writes used params to folder
#def write_params(params, folder):
    #with open(folder+"/parameters.json", 'w') as file:
        #json.dump(params, file, indent=4)  




def main():
    # Load parameters from JSON file
    dataset_params_list, json_params_list = load_params('parameters.json')

    #Starts matlab engine
    eng = matlab.engine.start_matlab()

    #Sets path to matlab files
    s = eng.genpath('codes_for_building_compiler/')
    eng.addpath(s, nargout=0)

   # Runs birch microstructure code using each parameter set defined in parameters.json
    for i, params in enumerate(dataset_params_list ):

        #Forlder name where the dataset is saved
        save_folder_name = "SaveBirch_" +str(i) + "/"

        # Parameters are converted to fit the matlab code
        #size_volume = matlab.double(params['sizeVolume'])
        #seed = params['random_seed']
        #slice = params['slice']

        #Starts the dataset generation
        eng.Birch_function_params(save_folder_name , params)

        # Writes parameters used to generate dataset to the same folder where the generated data is
        write_params(json_params_list[i], save_folder_name )


    eng.quit()

if __name__ == "__main__":
    main()
