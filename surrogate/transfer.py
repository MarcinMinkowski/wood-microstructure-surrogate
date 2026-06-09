import torch
from torch import nn
import train
from model import CNN
from dataset import ImageDataset
from torch.utils.data import DataLoader, random_split
import copy

if __name__ == "__main__":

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
    #data_u_map = "./LocalDistVolumeDispU"
    #data_v_map = "./LocalDistVolumeDispV"
    #data_dist_path = "./LocalDistVolume"

    test_path = "./TestLocalDistTransfer"

    device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")

    learning_rate = 2e-4
    N_epochs = 1000
    train_batch_size = 1
    val_batch_size = 1
    patience = 20

    model = CNN()
    model.to(device)
    model.load_state_dict(torch.load("weights_pretrain.pt", map_location=device))

    frozen_layers = set(["conv5b","up6","conv6","up7","conv7","up8","conv8","up9","conv9"])

    for name, params in model.named_parameters():
        if any(prefix for prefix in frozen_layers if name.startswith(prefix)):
            params.requires_grad = False
        print(name, params.requires_grad)

    #dataset = ImageDataset(data_nodist_path, data_u_map, data_v_map, data_dist_path, False)

    #training, val, test = random_split(dataset, [0.8,0.1,0.1])

    training = ImageDataset(nodist_train_path, u_map_train_path, v_map_train_path, dist_train_path, False)
    val = ImageDataset(nodist_val_path, u_map_val_path, v_map_val_path, dist_val_path, False)
    test = ImageDataset(nodist_test_path, u_map_test_path, v_map_test_path, dist_test_path, False)

    train_dataloader = DataLoader(dataset = training, batch_size = train_batch_size, shuffle = True, collate_fn = train.custom_collate, num_workers=7)
    val_dataloader = DataLoader(dataset = val, batch_size = val_batch_size, shuffle = False, collate_fn = train.custom_collate)

    loss_fn = nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr = learning_rate)

    best_val_loss = float('inf')
    best_model_weights = None

    loss_curve = open("loss_curves_transfer.dat","w")

    loss_curve.write("#epoch training_loss validation_loss\n")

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

    loss_curve.close()

    model.load_state_dict(best_model_weights)

    torch.save(model.state_dict(), 'weights_transfer.pt')

    test_loss = train.test_loop(test, model, loss_fn, device, test_path)

    with open("losses_transfer.dat","w") as f:
        f.write("Training set loss: " + str(best_train_loss) + "\n")
        f.write("Validation set loss: " + str(best_val_loss) + "\n")
        f.write("Test set loss: " + str(test_loss))

