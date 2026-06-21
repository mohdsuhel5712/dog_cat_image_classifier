import torch
import torch.nn as nn
from PIL import Image
from torchvision import transforms
from torchvision import models

# Device
device = "cuda" if torch.cuda.is_available() else "cpu"

# Model
model = models.resnet18(weights=None)

model.fc = nn.Linear(
    model.fc.in_features,
    2
)

# Load trained weights
model.load_state_dict(
    torch.load(
        "model/cat_dog_model.pth",
        map_location=device
    )
)

model.to(device)
model.eval()

# Classes
classes = [
    "cat",
    "dog"
]

# Transform
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor()
])

# Prediction Function
def predict_image(image_path):

    image = Image.open(image_path)

    image = image.convert("RGB")

    image = transform(image)

    image = image.unsqueeze(0)

    image = image.to(device)

    with torch.no_grad():

        output = model(image)

        probs = torch.softmax(
            output,
            dim=1
        )

        confidence, pred = torch.max(
            probs,
            1
        )

    return (
        classes[pred.item()],
        round(confidence.item() * 100, 2)
    )