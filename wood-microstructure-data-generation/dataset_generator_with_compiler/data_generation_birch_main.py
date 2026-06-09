
# It is important that birch_data_generation is imported before matlab!!!
import birch_data_generation
import matlab
from utils import load_params, write_params


#birch_data_generation.initialize_runtime(['-nojvm'])

#Initializes the matlab package
birch_data_gen = birch_data_generation.initialize()  

def main():
    
    dataset_params_list, json_params_list = load_params('example_birch_differentParameters.json')# Load parameters from JSON file
    print(dataset_params_list)
   # Run each test
   
    for i, params in enumerate(dataset_params_list ):
        save_folder_name = "SaveBirch_" +str(i) + "/"

        # Matlab function for generating wood microstructure with given params.
        birch_data_gen.Birch_function_params(save_folder_name,params )

        #Generate dataset
        write_params(json_params_list[i], save_folder_name )


if __name__ == "__main__":
    main()
