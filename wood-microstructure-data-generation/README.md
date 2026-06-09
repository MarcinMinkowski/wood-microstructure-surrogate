# Data generation code for birch mircostructures

To run the data_generation_birch.py, the Matlab engine package needs to be installed on Python.

This can be installed, for example, with the command: python -m pip install matlabengine.

### data_generation_birch.py

This file contains Python code for birch microstructure data generation. The parameters used to generate microstructures are defined in parameters.json file. Parameters that can be defined at the moment are seed and size_volume. The code saves the generated microstructures to folders named SaveBirch_i. The parameters used to generate the structure are saved in the same folder where the data is, so you can see which parameters were used to generate the data.

The code needs Matlab running in the background to work!

To generate birch microstructures, set the desired parameter sets in the parameters.json file and run the code with the command:

`python data_generation_birch.py`



### Birch_function.m

This file can be found in the matlab_codes folder. This is the same as MainBirch.m, but inside a function that takes the save folder name, size, and random seed as input. The Python code uses this function to generate the microstructures. Later, we can add more parameters to it and make it faster by, e.g., removing parts that are not necessary for the data generation.