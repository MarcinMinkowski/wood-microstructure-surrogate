import pandas as pd
import numpy as np
import os
import torch
from torch import nn
from PIL import Image
from torch.utils.data import Dataset
from torchvision.transforms import ToTensor

class ImageDataset(Dataset):
    def __init__(self, dir_nodist, dir_u_map, dir_v_map, dir_dist, padded):
        self.rows = 900
        self.columns = 1600

        self.padded = padded

        self.data_dir_nodist = dir_nodist
        self.data_dir_u_map = dir_u_map
        self.data_dir_v_map = dir_v_map
        self.data_dir_dist = dir_dist

        self.images_nodist = sorted(self.getfiles(dir_nodist,True))
        self.u_maps = sorted(self.getfiles(dir_u_map,True))
        self.v_maps = sorted(self.getfiles(dir_v_map,True))
        if dir_dist:
            self.images_dist = sorted(self.getfiles(dir_dist,True))
        self.files = sorted(self.getfiles(dir_nodist,False))

    def __len__(self):
        return len(self.images_nodist)

    def __getitem__(self, index):
        image_nodist = Image.open(self.images_nodist[index])
        image_nodist = ToTensor()(image_nodist)
        if self.padded == True:
            image_nodist = self.zeropadding(image_nodist)

        u_map = pd.read_csv(self.u_maps[index], header=None)
        u_map = torch.tensor(u_map.to_numpy().astype(np.float32))
        u_map = torch.unsqueeze(u_map,0)
        if self.padded == True:
            u_map = self.zeropadding(u_map)

        v_map = pd.read_csv(self.v_maps[index], header=None)
        v_map = torch.tensor(v_map.to_numpy().astype(np.float32))
        v_map = torch.unsqueeze(v_map,0)
        if self.padded == True:
            v_map = self.zeropadding(v_map)

        if self.data_dir_dist:
            image_dist = Image.open(self.images_dist[index])
            image_dist = ToTensor()(image_dist)
            if self.padded == True:
                image_dist = self.zeropadding(image_dist)
        else:
            image_dist = None

        return image_nodist, u_map, v_map, image_dist, self.files[index]

    def zeropadding(self, unpadded):
        lsize = unpadded.size()
        sh = lsize[1]
        sw = lsize[2]
        zeroPad = nn.ZeroPad2d((self.columns-sw,0,self.rows-sh,0))
        padded = zeroPad(unpadded)
        return padded

    def getfiles(self, path, is_top):
        if is_top == True:
            list = [val for sublist in [[os.path.join(root,file) for file in files] for (root,dirs,files) in os.walk(path)] for val in sublist]
        else:
            list = [val for sublist in [[os.path.join(root[len(path)+1:],file) for file in files] for (root,dirs,files) in os.walk(path)] for val in sublist]
        return list
