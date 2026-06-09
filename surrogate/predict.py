from model import CNN
from dataset import ImageDataset
import torch
from torch import nn
import os
from torchvision.transforms import ToPILImage

data_nodist_path = "./Dataset/val/volImgBackBone"
data_u_map = "./Dataset/val/LocalDistVolumeDispU"
data_v_map = "./Dataset/val/LocalDistVolumeDispV"

predict_path = "./PredictLocalDist"

data_dist_path = "./Dataset/val/LocalDistVolume"
#data_dist_path = ""

device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")

model = CNN()
model.to(device)
model.load_state_dict(torch.load("weights_transfer.pt", map_location=device))

loss_fn = nn.MSELoss()

data_nodist = os.listdir(data_nodist_path)

transform = ToPILImage()

dataset = ImageDataset(data_nodist_path, data_u_map, data_v_map, data_dist_path, False)

pred_loss = 0.0
num_samples = len(dataset)
for i, sample in enumerate(dataset):
    pred = model(torch.unsqueeze(sample[0],0).to(device),torch.unsqueeze(sample[1],0).to(device),torch.unsqueeze(sample[2],0).to(device))
    if data_dist_path:
       pred_loss += loss_fn(pred, torch.unsqueeze(sample[3],0).to(device)).item()  
        
    img = transform(torch.squeeze(pred))
    file_out = os.path.join(predict_path,str(sample[4]))
    img.save(file_out)

if data_dist_path:
    pred_loss /= num_samples
    with open("loss_predict.dat","w") as f:
        f.write(f"Prediction loss: {pred_loss}")
