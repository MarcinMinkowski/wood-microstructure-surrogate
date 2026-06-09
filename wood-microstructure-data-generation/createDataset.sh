#!/bin/bash

for a in $(seq 0 19)
do
	cd SaveBirch_$a
	for dir in volImgBackBone LocalDistVolume LocalDistVolumeDispU LocalDistVolumeDispV
	do
		cd $dir
		for f in *
		do
			cp $f ../../Dataset/$dir/str"$a"_$f
		done
		cd ..
	done
	cd ..
done
