
%Run this to build the Python function with Matlab compiler in case changes
%are needed to be make in the Birch_function_params.m code.

mainFile = 'Birch_function_params.m';
additionalFiles = {'localDistort.m', 'middleLamella.m', 'plot_distortionMap.m', 'rayCell_shrinking.m', 'rayCellGenerate.m'};
opts = compiler.build.PythonPackageOptions(mainFile, ...
    'PackageName', 'birch_data_generation', ...
    'AdditionalFiles', additionalFiles, ...
    'Verbose', 'on');
buildResults = compiler.build.pythonPackage(opts);