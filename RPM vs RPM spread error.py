import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

R_disks = 150 #mm
R_multipols = 26.1 #mm
sakas_2_faze = 1357
sakas_3_faze = 2171
# Visu punktu d -> inf limits
def model (fd, fdc):
    return (R_disks - fdc)/(R_multipols + fd + fdc)

edge1 = 0 #No pieredzes, lai nav mazi RPM un liela kļūda
edge2 = 1273 #Saistīts ar np.interp(), ka algoritms izmanto raksturīgo līkni, kas iet līdz 1273, pēc kuras notiek numpy īpatnības(gan jau)
df = pd.read_csv("21_07_Feedback_dati.csv", sep=",")
k_inf_list = []
b_list = []
d_list = df["d"].unique()
slope_error_list = []
intercept_error_list = []
# std_list = []
for i_d in d_list:
    df_feedback = df[df["d"] == i_d]
    df_feedback = df_feedback[df_feedback["RPM_multi"] > edge1]
    df_feedback = df_feedback[df_feedback["RPM_multi"] < edge2] #600 no pieredzes(?), 1273 no ta, ka algoritms taisa np.interp() un var būt problēmas, ja punkti ir virs 1273.
    
    
    #Uzplotot filtretos punktus
    fig, ax = plt.subplots(figsize=(6,4))
    
    RPM_multi_feedback = df_feedback["RPM_multi"].tolist()
    RPM_disks_feedback = df_feedback["RPM_disks"].tolist()
    plt.scatter(RPM_disks_feedback, RPM_multi_feedback)
    # a, b = np.polyfit(RPM_disks_feedback, RPM_multi_feedback, 1)
    (p, cov) = np.polyfit(
    RPM_disks_feedback,
    RPM_multi_feedback,
    1,
    cov=True
    )
    
    a, b = p
    
    slope_error = np.sqrt(cov[0, 0])
    slope_error_list.append(slope_error)
    intercept_error = np.sqrt(cov[1, 1])
    intercept_error_list.append(intercept_error)
    
    print("Slope:", a, "+/-", slope_error)
    print("Intercept:", b, "+/-", intercept_error)
    k_inf_list.append(a)
    b_list.append(b)
    # residuals = [float(a*RPM_disks_feedback[i]+b - RPM_multi_feedback[i]) for i in range(0, len(RPM_multi_feedback))]
    # print(residuals)
    # std_list.append(np.std(residuals))
    print("d, mm", i_d)
    print("Model expects (dc=2.61mm):", model(i_d, 2.61))
    # print("Slope:", a)
    # print("Intercept:", b)
    # print("Standart deviation:", std_list[-1])
    print("\n")
    plt.xlabel("RPM_disc")
    plt.ylabel("RPM_multi")
    
    




    plt.xlim(0, 350)
    plt.ylim(0, 1300)
    plt.title("(a)")
    plt.grid()
    plt.show()
(dc_fit), cov = curve_fit(model, d_list, k_inf_list, p0=[1])
print("dc_fit =", dc_fit)

x_list = np.linspace(0,21,100)
y_list = [(R_disks-dc_fit)/(R_multipols+i_x+dc_fit) for i_x in x_list]
two_value = 3.3
y_list_2 = [(R_disks-two_value)/(R_multipols+i_x+two_value) for i_x in x_list]
plt.plot(x_list, y_list, color="brown", linestyle="dashed", label=fr"Coupling model fit ($\delta$ = {dc_fit.item():.1f} mm)")
plt.plot(x_list, y_list_2, color="orange", linestyle="dashed", label=fr"Coupling model fit ($\delta$ = {two_value} mm)")

# plt.scatter(d_list, k_inf_list, color="green")
plt.errorbar(
    d_list, k_inf_list,
    fmt='o',
    capsize=4,
    color = "green",
    # label="Dati",
    label= "Data",
    yerr = slope_error_list,
    xerr = 0.5
)

plt.xlim(-1, 22)
plt.ylim(2.3, 5.9)
plt.xticks(np.arange(0, 22 + 1, 2))
plt.legend()
plt.grid()
plt.title("(b)")
plt.xlabel("d, mm")
plt.ylabel("n / N")
plt.show()

plt.errorbar(
    d_list, b_list,
    fmt='o',
    capsize=4,
    color = "green",
    # label="Dati",
    label= "Data",
    yerr = intercept_error_list,
    xerr = 0.5
)
plt.xlim(-1, 22)
plt.ylim(0, 160)
plt.legend()
plt.grid()
plt.title("Experimental intercepts")
plt.xlabel("d, mm")
plt.ylabel("m, intercept")
plt.show()

##############################################
#Solo distance
edge1 = 0 #No pieredzes, lai nav mazi RPM un liela kļūda
edge2 = 1273 #Saistīts ar np.interp(), ka algoritms izmanto raksturīgo līkni, kas iet līdz 1273, pēc kuras notiek numpy īpatnības(gan jau)

df_feedback = pd.read_csv("21_07_Feedback_dati.csv", sep=",")
print(df_feedback["d"].unique())
df_feedback = df_feedback[df_feedback["RPM_multi"] > edge1]
df_feedback = df_feedback[df_feedback["RPM_multi"] < edge2] #600 no pieredzes(?), 1273 no ta, ka algoritms taisa np.interp() un var būt problēmas, ja punkti ir virs 1273.
df_feedback = df_feedback[df_feedback["d"] == 18.3]

#Uzplotot filtretos punktus
fig, ax = plt.subplots(figsize=(6,4))

RPM_multi_feedback = df_feedback["RPM_multi"]
RPM_disks_feedback = df_feedback["RPM_disks"]
plt.scatter(RPM_disks_feedback, RPM_multi_feedback, label="Data")
a, b = np.polyfit(RPM_disks_feedback, RPM_multi_feedback, 1)
plt.plot([40, 340], [a*40+b, a*340+b], color="orange", linestyle = "dashed", label="Fit")
print("Slope:", a)
print("Intercept:", b)
plt.text(
    0.60, 0.55,
    f'y = {a:.3f}x + {b:.3f}',
    transform=plt.gca().transAxes,
    verticalalignment='top'
)

plt.xlabel("N, RPM")
plt.ylabel("n, RPM")
plt.xlim(0, 350)
plt.ylim(0, 1300)
plt.title("(b)")
plt.grid()
plt.legend(loc="upper left")
plt.show()


