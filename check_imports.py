import sys
print("python:", sys.version)

import numpy
import pandas
import gym
import torch
import pandapower
import simbench
import pettingzoo
import scipy
import matplotlib

print("numpy:", numpy.__version__)
print("pandas:", pandas.__version__)
print("gym:", gym.__version__)
print("torch:", torch.__version__)
print("cuda available:", torch.cuda.is_available())
print("cuda:", torch.version.cuda)
print("gpu:", torch.cuda.get_device_name(0) if torch.cuda.is_available() else "No CUDA")
print("pandapower:", pandapower.__version__)
print("simbench:", simbench.__version__)
print("pettingzoo:", pettingzoo.__version__)
print("scipy:", scipy.__version__)
print("matplotlib:", matplotlib.__version__)
print("all core imports ok")