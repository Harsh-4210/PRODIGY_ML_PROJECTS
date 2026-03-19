from torchvision import datasets, transforms
from torch.utils.data import DataLoader

def get_dataloaders(data_path, batch_size=32):
    transform = transforms.Compose([
        transforms.Grayscale(num_output_channels=1),
        transforms.Resize((128, 128)),
        transforms.ToTensor(),
    ])

    train_data = datasets.ImageFolder(data_path, transform=transform)

    loader = DataLoader(train_data, batch_size=batch_size, shuffle=True)

    return loader, train_data.class_to_idx
