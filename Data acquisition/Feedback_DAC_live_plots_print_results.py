import numpy as np
import pandas as pd
import serial
import time
import matplotlib.pyplot as plt

PORT = 'COM4'      # change as needed
BAUD = 115200

ser = serial.Serial(PORT, BAUD, timeout=1)
time.sleep(2)  # wait for Arduino reset

disc_marker_count = 6
sample_time = 1000 #ms
start_kumul = 5000 # ~Pēc cik ms sākt uzņemt kumul grafiku
end_kumul = 15000
end_kumul = 15000 - int(sample_time/2) #Bodgy risinajums
now_PWM = 127 # 128 - 1 = 127, lai varetu divide and conquer! 
delta_PWM = 64 #127 + (64 + 32 + 16 + 8 + 4 + 2 + 1) = 254...

RPM_char = [191, 385, 558, 737, 916, 1095, 1273]
P_char = [0.369, 0.456, 0.549, 0.649, 0.756, 0.870, 1.008]

pulsu_sk_multi = [0]
pulsu_sk_disks = [0]
RPM_kumul_multi = []
RPM_kumul_disks = []
RPM_momen_multi = []
RPM_momen_disks = []
RPM_multi_list = []
RPM_disks_list = []
I_list_temp = []
I_list = []
P_list = []
                             
times_kumul = []
times_momen = [0]
times_ref = 0
pulsu_sk_multi_ref = 0
pulsu_sk_disks_ref = 0
ms_Counter = 0
multi_count_last = 0

try:
    while True:  # run indefinitely until Ctrl+C
        
        #Laikam Arduino sūta datus formātā "Laiks;Kumul count\n"
        line = ser.readline().decode(errors='ignore').strip()
        print(line)
        parts = line.split(";")
        if len(parts) != 6:
            print("Too few parts,", parts)
            continue
        time_millis, time_begin, multi_count_str, disks_count_str, test_PWM_str, I_curr_str = line.split(";")
        raw_multi_count = int(multi_count_str)
        multi_count = raw_multi_count - multi_count_last
        disks_count = int(disks_count_str)
        timestamp = int(time_millis) - int(time_begin)
        test_PWM = int(test_PWM_str)
        I_curr = float(I_curr_str)

        if type(timestamp) == int:
            if timestamp <= start_kumul:
                pulsu_sk_multi.append(multi_count)
                pulsu_sk_disks.append(disks_count)
                times_momen.append(timestamp)
                
                delta_pulsu_sk_multi = pulsu_sk_multi[-1] - pulsu_sk_multi[-2]
                delta_pulsu_sk_disks = pulsu_sk_disks[-1] - pulsu_sk_disks[-2]
                
                #Šis ir 6 markeri/rotācijā (izmantoju magnētus, nevis markerus)
                RPM_momen_multi.append(10*delta_pulsu_sk_multi/(sample_time/1000))
                #1 markers uz fiziskā alumīnija diska
                RPM_momen_disks.append((60/disc_marker_count)*delta_pulsu_sk_disks/(sample_time/1000))
                print(1)
            else:
                if times_ref == 0:
                    pulsu_sk_multi.append(multi_count)
                    pulsu_sk_disks.append(disks_count)
                    times_momen.append(timestamp)
          
                    #Uztaisam references, pēc kurām rēķina kumul
                    pulsu_sk_multi_ref = pulsu_sk_multi[-1] #Piemēram, 10.sekundes pulsu skaits
                    pulsu_sk_disks_ref = pulsu_sk_disks[-1]
                    times_ref = times_momen[-1]*sample_time/1000
                    
                    delta_pulsu_sk_multi = pulsu_sk_multi[-1] - pulsu_sk_multi[-2]
                    delta_pulsu_sk_disks = pulsu_sk_disks[-1] - pulsu_sk_disks[-2]
                    
                    #Šis ir 6 markeri/rotācijā (izmantoju magnētus, nevis markerus)
                    RPM_momen_multi.append(10*delta_pulsu_sk_multi/(sample_time/1000))
                    #1 markers uz fiziskā alumīnija diska
                    RPM_momen_disks.append((60/disc_marker_count)*delta_pulsu_sk_disks/(sample_time/1000))
                    I_list_temp.append(I_curr)
                    print(2)
                else:
                    pulsu_sk_multi.append(multi_count)
                    pulsu_sk_disks.append(disks_count)
                    times_momen.append(timestamp)
                    times_kumul.append(timestamp)
                    
                    delta_kumul_pulsu_sk_multi = pulsu_sk_multi[-1] - pulsu_sk_multi_ref
                    delta_kumul_pulsu_sk_disks = pulsu_sk_disks[-1] - pulsu_sk_disks_ref                    
                    delta_kumul_times = timestamp-times_ref
                    # print("delta_kumul_pulsu_sk_multi:", delta_kumul_pulsu_sk_multi)
                    # print("timestamp:", timestamp)
                    RPM_kumul_multi.append(10*delta_kumul_pulsu_sk_multi/((timestamp-times_ref)/1000))
                    # print("RPM_kumul_multi:", RPM_kumul_multi[-1])
                    RPM_kumul_disks.append((60/disc_marker_count)*delta_kumul_pulsu_sk_disks/((timestamp-times_ref)/1000))
                                      
                    delta_pulsu_sk_multi = pulsu_sk_multi[-1] - pulsu_sk_multi[-2]
                    delta_pulsu_sk_disks = pulsu_sk_disks[-1] - pulsu_sk_disks[-2]
                    
                    #Šis ir 6 markeri/rotācijā (izmantoju magnētus, nevis markerus)
                    RPM_momen_multi.append(10*delta_pulsu_sk_multi/(sample_time/1000))
                    #1 markers uz fiziskā alumīnija diska
                    RPM_momen_disks.append((60/disc_marker_count)*delta_pulsu_sk_disks/(sample_time/1000))
                    I_list_temp.append(I_curr)
                    print(3)
                if timestamp >= end_kumul:
                    ms_Counter += end_kumul
                    multi_count_last = raw_multi_count
                    I_list.append(float(np.mean(I_list_temp))/1000)
                    P_list.append(12*I_list[-1])
                    RPM_multi_list.append(RPM_kumul_multi[-1])
                    RPM_disks_list.append(RPM_kumul_disks[-1])
                    
                    pulsu_sk_multi = [pulsu_sk_multi[-1]]
                    pulsu_sk_disks = [pulsu_sk_disks[-1]]
                    RPM_kumul_multi = []
                    RPM_kumul_disks = []
                    RPM_momen_multi = []
                    RPM_momen_disks = []
                    I_list_temp = []
                                       
                    times_ref = 0
                    times_kumul = []
                    times_momen = [0]
                    pulsu_sk_multi_ref = pulsu_sk_multi[-1]
                    pulsu_sk_disks_ref = pulsu_sk_disks[-1]
                    print(f"Test PWM: {test_PWM}, RPM_multi_kumul = {RPM_multi_list[-1]}, RPM_disks_kumul = {RPM_disks_list[-1]} I_kumul = {I_list[-1]}, P_kumul = {P_list[-1]}")
                    print(f"timestamp: {timestamp}")
                    print(4)
                    if delta_PWM == 0:
                        print("PWM_step = 0!")
                        break
                    if  RPM_multi_list[-1] < min(RPM_char) or RPM_multi_list[-1] > max(RPM_char):
                        print("RPM outside charecteristic curve range")
                        
                    P_curve = np.interp(RPM_multi_list[-1], RPM_char, P_char)
                    error = P_list[-1] - P_curve
                    now_PWM += delta_PWM*(-np.sign(error)) #Kad pozitivs, tad atrodas virs charecteristic curve, vajag atnemt! Otradi ir otradi.

                    if delta_PWM == 1:
                        delta_PWM = 0
                    else:
                        delta_PWM = int(delta_PWM/2)
                        print(delta_PWM)
                    
                    print("now_PWM:", now_PWM)
                    ser.write(f"{now_PWM}\n".encode())     
                    ack = ser.readline().decode().strip()
                    print("Arduino reply:", ack)
            
            fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(8,8))
            
            ax1.plot(times_momen[1:], RPM_momen_multi)
            ax1.set_title("Momentānais RPM multipolam")
            ax1.set_xlabel("t, ms")
            ax1.set_ylabel("RPM multipolam")
            
            ax2.plot(times_kumul, RPM_kumul_multi)
            ax2.set_title("Kumulatīvais RPM multipolam")
            ax2.set_xlabel("t, s")
            ax2.set_ylabel("RPM multipolam")
            
            ax3.plot(times_momen[1:], RPM_momen_disks)
            ax3.set_title("Momentānais RPM diskam")
            ax3.set_xlabel("t, s")
            ax3.set_ylabel("RPM diskam")
            
            ax4.plot(times_kumul, RPM_kumul_disks)
            ax4.set_title("Kumulatīvais RPM diskam")
            ax4.set_xlabel("t, s")
            ax4.set_ylabel("RPM diskam")

            plt.tight_layout()
            plt.show()
            
            
except KeyboardInterrupt:
    print("\nProgram stopped by user")
except Exception as e:
    print("Error:", e)

finally:
    ser.close()
    print("Serial port closed")
    print("I_list: ", I_list)
    print("P_list:", P_list)
    print("RPM_multi_list:", RPM_multi_list)
    print("RPM_disks_list:", RPM_disks_list)
    plt.scatter(RPM_multi_list, P_list)
    plt.xlabel("RPM_multi")
    plt.ylabel("P, W")
    plt.grid()
    plt.show()

