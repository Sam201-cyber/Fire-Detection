
import torch
print("CUDA available:", torch.cuda.is_available())
print("Device being used:", torch.device("cuda" if torch.cuda.is_available() else "cpu"))
