# import all the required libarries , in pytorch cat_dog classifier
import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets
from torchvision import transforms
from torch.utils.data import DataLoader
from torchvision import models
from torchvision.models import resnet18, ResNet18_Weights

# now select device
device = "cuda" if torch.cuda.is_available() else "cpu"
print(device)
# it is some thing new 
train_transform = transforms.Compose([
      transforms.Resize((224,224)),
      transforms.RandomHorizontalFlip(),
      transforms.RandomRotation(20),
      transforms.ToTensor(),
])

train_dataset  = datasets.ImageFolder(root="dataset/train",transform=train_transform)

train_loader = DataLoader(train_dataset,batch_size=32,shuffle=True)

model = resnet18(weights=ResNet18_Weights.DEFAULT)

for param in model.parameters():
      param.requires_grad = False
model.fc = nn.Linear(
      model.fc.in_features,
      2
)

model = model.to(device)
loss_fn = nn.CrossEntropyLoss()

optimizer = optim.Adam(
      model.fc.parameters(),
      lr=0.001
)

epochs = 5

# training loop
for epoch in range(epochs):
      model.train()
      
      running_loss = 0
      for images, lables in train_loader:
            images = images.to(device)
            lables = lables.to(device)
            
            optimizer.zero_grad()
            
            outputs = model(images)
            
            loss = loss_fn(outputs,lables)
            loss.backward()
            optimizer.step()
            
            running_loss +=loss.item()
      print(f"epoch {epoch+1}/{epochs}, loss : {running_loss:.4f}")
      
torch.save(model.state_dict(),"model/cat_dog_model.pth")
print("model save ")