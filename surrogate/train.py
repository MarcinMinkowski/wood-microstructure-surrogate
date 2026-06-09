from dataset import ImageDataset
from model import CNN
import random
import torch
from torch import nn
from torch.utils.data import DataLoader, random_split
from torchvision.transforms import ToPILImage
import copy

def custom_collate(data):
    max_h = 0
    max_w = 0
    for item in data:
        if item[0].size()[1] > max_h:
            max_h = item[0].size()[1]
        if item[0].size()[2] > max_w:
            max_w = item[0].size()[2]

    X1 = torch.zeros(len(data),1,max_h,max_w)
    X2 = torch.zeros(len(data),1,max_h,max_w)
    X3 = torch.zeros(len(data),1,max_h,max_w)
    y = torch.zeros(len(data),1,max_h,max_w)
    file_name = []

    for i, item in enumerate(data):
        sh = item[0].size()[1]
        sw = item[0].size()[2]
        X1[i]=torch.cat([torch.cat([item[0],torch.zeros(1,max_h-sh,sw)],axis=1),torch.zeros(1,max_h,max_w-sw)],axis=2)
        X2[i]=torch.cat([torch.cat([item[1],torch.zeros(1,max_h-sh,sw)],axis=1),torch.zeros(1,max_h,max_w-sw)],axis=2)
        X3[i]=torch.cat([torch.cat([item[2],torch.zeros(1,max_h-sh,sw)],axis=1),torch.zeros(1,max_h,max_w-sw)],axis=2)
        y[i]=torch.cat([torch.cat([item[3],torch.zeros(1,max_h-sh,sw)],axis=1),torch.zeros(1,max_h,max_w-sw)],axis=2)
        file_name.append(item[4])

    return X1, X2, X3, y, file_name

def train_loop(dataloader, model, loss_fn, optimizer, train_batch_size, device):
    size = len(dataloader.dataset)
    num_batches = len(dataloader)
    total_loss = 0.0
    for batch, (X1, X2, X3, y, file_name) in enumerate(dataloader):
        X1 = X1.to(device)
        X2 = X2.to(device)
        X3 = X3.to(device)
        y = y.to(device)

        pred = model(X1,X2,X3)
        loss = loss_fn(pred,y)

        loss.backward()
        optimizer.step()
        optimizer.zero_grad()

        loss, current = loss.item(), batch * train_batch_size + len(X1)
        total_loss = total_loss + loss
        print(f"loss: {loss:>7f} [{current:>5d}/{size:>5d}]")
    total_loss = total_loss/num_batches
    return total_loss

def val_loop(dataloader, model, loss_fn, device):
    num_batches = len(dataloader)
    val_loss = 0.0
    with torch.no_grad():
        for (X1, X2, X3, y, file_name) in dataloader:
            X1 = X1.to(device)
            X2 = X2.to(device)
            X3 = X3.to(device)
            y = y.to(device)

            pred = model(X1,X2,X3)
            val_loss += loss_fn(pred, y).item()
    val_loss /= num_batches
    print(f"Validation error: {val_loss:>8f} \n")
    return val_loss

def test_loop(dataset, model, loss_fn, device, test_path):
    transform = ToPILImage()
    num_samples = len(dataset)
    test_loss = 0.0
    
    for i, sample in enumerate(dataset):
        pred = model(torch.unsqueeze(sample[0],0).to(device),torch.unsqueeze(sample[1],0).to(device),torch.unsqueeze(sample[2],0).to(device))
        test_loss += loss_fn(pred, torch.unsqueeze(sample[3],0).to(device)).item()

        img = transform(torch.squeeze(pred))
        #file_out = "./TestLocalDist/" + str(sample[4])
        file_out = test_path +  "/" + str(sample[4])
        img.save(file_out)

    test_loss /= num_samples
    return test_loss


if __name__ == "__main__":

    device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")

    train_dir = "./Dataset/train"
    val_dir = "./Dataset/val"
    test_dir = "./Dataset/test"

    nodist_dir = "/volImgBackBone"
    u_map_dir = "/LocalDistVolumeDispU"
    v_map_dir = "/LocalDistVolumeDispV"
    dist_dir = "/LocalDistVolume"

    nodist_train_path = train_dir + nodist_dir
    u_map_train_path = train_dir + u_map_dir
    v_map_train_path = train_dir + v_map_dir
    dist_train_path = train_dir + dist_dir

    nodist_val_path = val_dir + nodist_dir
    u_map_val_path = val_dir + u_map_dir
    v_map_val_path = val_dir + v_map_dir
    dist_val_path = val_dir + dist_dir

    nodist_test_path = test_dir + nodist_dir
    u_map_test_path = test_dir + u_map_dir
    v_map_test_path = test_dir + v_map_dir
    dist_test_path = test_dir + dist_dir

    #data_nodist_path = "./volImgBackBone"
    #data_nodist_path = "./pretrain/ref"
    #data_u_map = "./LocalDistVolumeDispU"
    #data_u_map = "./pretrain/disU"
    #data_v_map = "./LocalDistVolumeDispV"
    #data_v_map = "./pretrain/disV"
    #data_dist_path = "./LocalDistVolume"
    #data_dist_path = "./pretrain/def"
    
    test_path = "./TestLocalDist"

    learning_rate = 2e-4
    N_epochs = 1000
    train_batch_size = 2
    val_batch_size = 2
    patience = 20

    model = CNN()
    model.to(device)

    #dataset = ImageDataset(data_nodist_path, data_u_map, data_v_map, data_dist_path, False)
    training = ImageDataset(nodist_train_path, u_map_train_path, v_map_train_path, dist_train_path, False)
    val = ImageDataset(nodist_val_path, u_map_val_path, v_map_val_path, dist_val_path, False)
    test = ImageDataset(nodist_test_path, u_map_test_path, v_map_test_path, dist_test_path, False)

    #training, val, test = random_split(dataset, [0.8,0.1,0.1])

    train_dataloader = DataLoader(dataset = training, batch_size = train_batch_size, shuffle = True, collate_fn = custom_collate, num_workers=7)
    val_dataloader = DataLoader(dataset = val, batch_size = val_batch_size, shuffle = False, collate_fn = custom_collate)

    loss_fn = nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr = learning_rate)

    best_val_loss = float('inf')
    best_model_weights = None

    loss_curve = open("loss_curves_noPretrain.dat","w")

    loss_curve.write("#epoch training_loss validation_loss\n")

    for epoch in range(N_epochs):
        print(f"Epoch {epoch+1}\n-------------------------------")
        train_loss = train_loop(train_dataloader, model, loss_fn, optimizer, train_batch_size, device)
        val_loss = val_loop(val_dataloader, model, loss_fn, device)

        loss_curve.write(str(epoch+1) + " " + str(train_loss) + " " + str(val_loss) + "\n")

        if val_loss < best_val_loss:
            best_val_loss = val_loss
            best_train_loss = train_loss
            best_model_weights = copy.deepcopy(model.state_dict())
            patience_curr = patience
        else:
            patience_curr -= 1
            if patience_curr == 0:
                break

    loss_curve.close()

    model.load_state_dict(best_model_weights)

    torch.save(model.state_dict(), 'weights_noPretrain.pt')

    test_loss = test_loop(test, model, loss_fn, device, test_path)

    with open("losses_noPretrain.dat","w") as f:
        f.write("Training set loss: " + str(best_train_loss) + "\n")
        f.write("Validation set loss: " + str(best_val_loss) + "\n")
        f.write("Test set loss: " + str(test_loss))
