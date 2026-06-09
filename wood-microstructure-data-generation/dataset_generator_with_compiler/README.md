
# Data Generation Code for Birch Microstructures Using MATLAB Compiler

This version of the wood microstructure data generator does not require MATLAB to be running in the background. It uses the MATLAB Compiler to create a Python package from MATLAB functions. However, the correct version of the MATLAB Runtime needs to be installed for it to work. Additionally, this version of the data generator allows more parameters to be changed to generate a wider variety of data samples. More information is provided below.

### How to Install birch_data_generation_pythonPackage

#### 1. Install MATLAB Runtime
The built Python package uses MATLAB functions from version R2023b. This is the MATLAB Runtime version that needs to be installed. You can download it from MathWorks website: https://www.mathworks.com/products/compiler/mcr/index.html

#### 2. Install Python Package to the Environment
**Method 1: Using pip**
1. Open a terminal or command prompt.
2. Change to the directory containing the `birch_data_generation_pythonPackage`.
3. Run the command:
   ```sh
   pip install .
   ```

**Method 2: Using setup.py**
1. Open a terminal or command prompt.
2. Change to the directory containing the `birch_data_generation_pythonPackage`.
3. Run the command:
   ```sh
   python setup.py install
   ```


### data_generation_birch_main.py

This file contains Python code for birch microstructure data generation. The code saves the generated microstructures to folders named `SaveBirch_i`. The parameters used to generate the structure are saved in the same folder as the data, so you can see which parameters were used to generate the data.

The parameters used to generate microstructures are defined in the `parameters.json` file. All parameters have default values defined in the MATLAB function, meaning that the JSON file does not need to contain a value for every parameter. The parameters and their default values are listed below.

#### Parameters and Default Values

- **sizeVolume**: `[500, 1200, 300]`
- **random_seed**: `42`
- **saveSlice**: `1`
- **cellR**: `14.5`
- **cellLength**: `2341`
- **cellLengthVariance**: `581`
- **rayCellLength**: `62`
- **rayCell_variance**: `15`
- **rayCellNum**: `11.33`
- **rayCellNumStd**: `3.39`
- **vesselLength**: `780`
- **vesselLengthVariance**: `195`
- **raywHeight**: `42`
- **raySpace**: `20`
- **isExistVessel**: `1`
- **isExistRayCell**: `1`
- **cellWallThick**: `2`

To generate birch microstructures, set the desired parameter sets in the `parameters.json` file and run the code with the command:
```sh
python data_generation_birch_main.py
```

### codes_for_building_compiler Folder

This folder contains MATLAB codes for building the Python package from MATLAB functions. The main files are explained below:

#### Birch_function_params.m

This file is similar to the latest `Birch_function.m` but includes more parameters as arguments to the MATLAB function. It also includes default values for each parameter. This is the main function used in the Python code.

#### build_compiler.m

Running this script builds the Python package from `Birch_function_params.m` and its helper functions. If changes are made to `Birch_function_params.m`, this script needs to be run to generate a new Python package. The new package will be saved in a folder named `birch_data_generation_pythonPackage`. After this, the Python package needs to be reinstalled in the Python environment.

