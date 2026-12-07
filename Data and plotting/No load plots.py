import numpy as np
import matplotlib.pyplot as plt
I_list = [0.0253, 0.0284, 0.0320, 0.0354, 0.0388, 0.0424, 0.0461, 0.0500, 0.0540, 0.0580, 0.0622, 0.0666, 0.0711, 0.0757, 0.0815]
P_list = [0.304, 0.341, 0.384, 0.425, 0.466, 0.509, 0.553, 0.600, 0.648, 0.696, 0.747, 0.799, 0.853, 0.909, 0.978]
RPM_list = [57.1, 132.5, 233.8, 318.8, 418.3, 492.9, 575.8, 656.7, 743.8, 827.9, 910.0, 990.4, 1074.2, 1155.4, 1239.6]

RPM_char = [191, 385, 558, 737, 916, 1095, 1273]
P_char = [0.369, 0.456, 0.549, 0.649, 0.756, 0.870, 1.008]

# Algorithm find (15.09.)
P_sept_algo = [1.7928480000000002, 0.45064800000000005, 0.9811919999999998, 0.6773279999999999, 0.8163600000000001, 0.7398480000000001, 0.7768079999999999, 0.7603800000000001]
RPM_sept_algo = [1342.2222222222222, 714.4444444444445, 1021.1111111111111, 861.1111111111111, 949.8944561715366, 903.3333333333334, 932.2222222222222, 915.4538384623932]
# Sweep find (15.09):
P_sept_sweep = [0.20742000000000002, 0.21166800000000002, 0.229884, 0.26910000000000006, 0.315276, 0.3972840000000001, 0.517416, 0.6515880000000001, 0.8241480000000001, 1.0291679999999999, 1.2718320000000003, 1.530348, 1.8635039999999998]
RPM_sept_sweep = [92.22222222222223, 333.3333333333333, 430.0, 512.2222222222222, 576.6666666666666, 655.5555555555555, 740.0, 841.1111111111111, 943.2285301633152, 1041.111111111111, 1142.0953227419177, 1242.0842128652373, 1334.4444444444443]

# Sweep plot
plt.figure(figsize=(6,4))
plt.plot(RPM_list, P_list, label="No-load")
# plt.scatter(RPM_char, P_char)
plt.plot(RPM_sept_sweep, P_sept_sweep, label="Aluminum disc load", color="orange")
plt.grid()
plt.ylim(0, 2)
plt.xlim(0,1400)
plt.title("(a)")
plt.xlabel("n, RPM")
plt.ylabel("P, W")
plt.legend(loc="upper left")
plt.show()

# Alorithm plot
plt.figure(figsize=(6,4))
plt.scatter(RPM_list, P_list, label="No-load")
# plt.scatter(RPM_char, P_char)
plt.scatter(RPM_sept_algo, P_sept_algo, label="Aluminum disc load", color="orange")
plt.grid()
plt.ylim(0, 2)
plt.xlim(0,1400)
plt.title("(b)")
plt.xlabel("n, RPM")
plt.ylabel("P, W")
plt.legend(loc="upper left")
plt.show()
