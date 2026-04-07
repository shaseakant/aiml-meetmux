import numpy as np
data_point = np.array([10, 20, 30, 40])
mat = data_point.reshape(2, 2)
print("Data Reshaped into 2x2 Matrix:\n", mat)
processed_data = data_point * 2
print("Scaled Data (All values doubled):", processed_data)