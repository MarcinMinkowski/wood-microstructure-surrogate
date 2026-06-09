import train
from dataset import ImageDataset
from model import CNN
import random
import torch
from torch import nn
from torch.utils.data import DataLoader, random_split, Subset
from torchvision.transforms import ToPILImage
from sklearn.model_selection import KFold
import numpy as np
import copy

if __name__ == "__main__":

    device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")

    data_nodist_path = "../../volImgBackBone"
    data_u_map = "../../LocalDistVolumeDispU"
    data_v_map = "../../LocalDistVolumeDispV"
    data_dist_path = "../../LocalDistVolume"
    
    test_path = "./TestLocalDist"

    learning_rate = 1e-4
    N_epochs = 1000
    train_batch_size = 4
    val_batch_size = 4
    patience = 20
    n_splits = 5

    model = CNN()
    model.to(device)

    dataset = ImageDataset(data_nodist_path, data_u_map, data_v_map, data_dist_path, False, device)
    kfold = KFold(n_splits=n_splits, shuffle=True, random_state=1)

    initial_weights = copy.deepcopy(model.state_dict())

    train_losses = np.zeros(n_splits)
    val_losses = np.zeros(n_splits)
    test_losses = np.zeros(n_splits)


    for fold, (train_index, test_index) in enumerate(kfold.split(dataset)):

        training = Subset(dataset, train_index)
        training, val = random_split(training, [0.9,0.1])
        test = Subset(dataset, test_index)

        train_dataloader = DataLoader(dataset = training, batch_size = train_batch_size, shuffle = True, collate_fn = train.custom_collate, num_workers=7)
        val_dataloader = DataLoader(dataset = val, batch_size = val_batch_size, shuffle = False, collate_fn = train.custom_collate, num_workers=7)

        loss_fn = nn.MSELoss()
        optimizer = torch.optim.Adam(model.parameters(), lr = learning_rate)

        best_val_loss = float('inf')
        best_model_weights = None

        loss_curve = open("loss_curves_noPretrain_fold" + str(fold+1) + ".dat","w")

        loss_curve.write("#epoch training_loss validation_loss\n")

        print(f"Training on fold {fold+1}\n-------------------------------")

        for epoch in range(N_epochs):
            print(f"Epoch {epoch+1}\n-------------------------------")
            train_loss = train.train_loop(train_dataloader, model, loss_fn, optimizer, train_batch_size, device)
            val_loss = train.val_loop(val_dataloader, model, loss_fn, device)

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

        train_losses[fold] = best_train_loss
        val_losses[fold] = best_val_loss

        loss_curve.close()

        model.load_state_dict(best_model_weights)

        torch.save(model.state_dict(), "weights_noPretrain_fold" + str(fold+1) + ".pt")

        test_losses[fold] = train.test_loop(test, model, loss_fn, device, test_path)

        model.load_state_dict(initial_weights)

    with open("losses_noPretrain.dat","w") as f:
        f.write("#fold training_loss validation_loss test_loss\n")
        for i in range(n_splits):
            f.write(str(i+1) + " " + str(train_losses[i]) + " " + str(val_losses[i]) + " " + str(test_losses[i]) + "\n")
        f.write("mean " + str(train_losses.mean()) + " " + str(val_losses.mean()) + " " + str(test_losses.mean()) + "\n")
        f.write("std " + str(train_losses.std()) + " " + str(val_losses.std()) + " " + str(test_losses.std()) + "\n")
