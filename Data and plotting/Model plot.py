import numpy as np
import matplotlib.pyplot as plt

R=150
r=26.1


dc_list = [0, 3, 6, 9]
d_list = np.linspace(0,21,100)
fig, ax = plt.subplots(figsize=(6,4))
color_list= ["brown", "orange", "green", "blue"]
for i in range(0, len(dc_list)):
    k_temp_list = [(R-dc_list[i])/(r+i_d+dc_list[i]) for i_d in d_list]
    dc_item = dc_list[i]
    plt.plot(d_list, k_temp_list, linestyle="dashed", c=color_list[i], label=fr"Coupling model ($\delta$ = {dc_item} mm)")

plt.grid()
plt.ylim(2.3, 5.9)
plt.legend()
plt.title("Mathematical model")
plt.xlabel("d, mm")
plt.ylabel("n / N")
plt.show()
plt.show()
