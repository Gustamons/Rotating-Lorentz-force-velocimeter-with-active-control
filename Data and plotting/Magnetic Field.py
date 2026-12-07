import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import numpy as np
import pandas as pd

def model1 (fx, fa, fb):
    return fa*np.cos(3*fx*np.pi/180) + fb*np.cos(3*fx*np.pi/180)**3

def model2 (fx, fa):
    return fa * np.cos(3*fx*np.pi/180)

def model3 (fx, fa, fb):
    return fa * np.exp(fb*fx)

file = "ML_python.csv"

df = pd.read_csv(file, delimiter=",")
# print(df.columns)
#Radiālais ML
B_vajais_list = list(df[df["B_vajais"].notna()]["B_vajais"])
d_vajais_list = list(df[df["d_vajais"].notna()]["d_vajais"])
dB_vajais_list = list(df[df["dB_vajais"].notna()]["dB_vajais"])
dB_vajais_list = [abs(i) for i in dB_vajais_list]
B_stiprais_list = np.array(df[df["B_stiprais"].notna()]["B_stiprais"])
d_stiprais_list = np.array(df[df["d_stiprais"].notna()]["d_stiprais"])
dB_stiprais_list = list(df[df["dB_stiprais"].notna()]["dB_stiprais"])
dB_stiprais_list = [abs(i) for i in dB_stiprais_list]
# B_sim_r_list = list(df[df["B_sim_r"].notna()]["B_sim_r"])
# d_sim_r_list = list(df[df["d_sim_r"].notna()]["d_sim_r"])

print(d_stiprais_list)
print(B_stiprais_list)
params, covariance = curve_fit(model3, d_stiprais_list, B_stiprais_list, p0=[200, 0.2])

a, b = params 
print(a, b)

# a_guess_r = 180
# b_guess_r = -0.1
x_plot_r = np.linspace(0, 36, 360)
y_plot_r = model3(x_plot_r, a, b)
plt.plot(x_plot_r, y_plot_r, color="orange", label="Fit")
# plt.plot(d_sim_r_list, B_sim_r_list, color="orange", label="COMSOL")
plt.errorbar(
    d_stiprais_list, B_stiprais_list,
    fmt='o',
    capsize=4,
    color = "green",
    label="Data",
    yerr = dB_stiprais_list,
    xerr = 0.2
)
# plt.errorbar(
#     d_vajais_list, B_vajais_list,
#     fmt='o',
#     capsize=4,
#     color = "green",
#     label="B_weak",
#     yerr = dB_vajais_list,
#     xerr = 0.2
# )
# plt.title("Radiālais ML atkarībā no attāluma līdz multipola virsmai")

plt.text(
    0.18, 0.75,
    fr'$B = {a:.0f}\cdot \exp({b:.3f} \cdot d)$ [mT]',
    transform=plt.gca().transAxes,
    verticalalignment='top'
)

plt.title("(a)")
plt.legend(loc="upper right")
plt.xlabel("d, mm")
plt.ylabel("B, mT")
plt.grid()
plt.show()
# Azimutālais ML
B_exp_0_list = list(df[df["B_exp_0"].notna()]["B_exp_0"])
Angle_exp_0_list = list(df[df["Angle_exp_0"].notna()]["Angle_exp_0"])
Angle_error_exp_0_const = (Angle_exp_0_list[1]-Angle_exp_0_list[0])/2
Error_exp_0_list = list(df[df["dB_exp_0"].notna()]["dB_exp_0"])
# Angle_sim_0_list = list(df[df["Angle_sim_0"].notna()]["Angle_sim_0"])
# B_sim_0_list = list(df[df["B_sim_0"].notna()]["B_sim_0"])

a_guess_0 = 500
b_guess_0 = -340
x_plot_0 = np.linspace(0, 360, 360)
y_plot_0 = model1(x_plot_0, a_guess_0, b_guess_0)

# plt.scatter(Angle_exp_0_list, B_exp_0_list, s=2)
plt.figure(figsize=(6,4))
plt.plot(x_plot_0, y_plot_0, color="orange", label="Fit")
# plt.plot(Angle_sim_0_list, B_sim_0_list, color="orange", label="COMSOL")
plt.errorbar(
    Angle_exp_0_list, B_exp_0_list,
    fmt='o',
    capsize=4,
    color = "green",
    # label="Dati",
    label= "Data",
    yerr = Error_exp_0_list,
    xerr = Angle_error_exp_0_const
)
# plt.title("Azimutālais ML atkarībā no azimuta leņķa pie multipola virsmas")
plt.title("(b)")
plt.legend(loc="upper right")
# plt.xlabel("Leņķis, grādi")
plt.xlabel("Angle, degrees")
plt.ylabel("B, mT")
plt.grid()
plt.show()

B_exp_15_list = list(df[df["B_exp_15"].notna()]["B_exp_15"])
Angle_exp_15_list = list(df[df["Angle_exp_15"].notna()]["Angle_exp_15"])
Angle_error_exp_15_const = (Angle_exp_15_list[1]-Angle_exp_15_list[0])/2
Error_exp_15_list = list(df[df["dB_exp_15"].notna()]["dB_exp_15"])
# Angle_sim_15_list = list(df[df["Angle_sim_15"].notna()]["Angle_sim_15"])
# B_sim_15_list = list(df[df["B_sim_15"].notna()]["B_sim_15"])

a_guess_15 = 37
x_plot_15 = np.linspace(0, 360, 360)
y_plot_15 = model2(x_plot_15, a_guess_15)
# plt.scatter(Angle_exp_15_list, B_exp_15_list, s=2)

plt.figure(figsize=(6,4))
plt.plot(x_plot_15, y_plot_15, color="orange", label="Fit")
# plt.plot(Angle_sim_15_list, B_sim_15_list, color="orange", label="COMSOL")
plt.errorbar(
    Angle_exp_15_list, B_exp_15_list,
    fmt='o',
    capsize=4,
    color = "green",
    # label="Dati",
    label = "Data",
    yerr = Error_exp_15_list,
    xerr = Angle_error_exp_15_const
    
)
# plt.title("Azimutālais ML atkarībā no azimuta leņķa 15 mm nost no multipola virsmas")
plt.title("(c)")
plt.legend(loc="upper right")
# plt.xlabel("Leņķis, grādi")
plt.xlabel("Angle, degrees")
plt.ylabel("B, mT")
plt.grid()
plt.show()