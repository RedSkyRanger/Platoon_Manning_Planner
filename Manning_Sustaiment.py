print("\n")
print("========================================================================")
print("=====> Hello, and Welcome to Your Personal Sustainment Calculator <=====")
print("========================================================================")
print("\n")




print("========================================================================")
print("===================> Input Your Platoon Manning <=======================")
print("\n")

#----------------
# input variables
#----------------
print("------------------------------------------------------------------------")
nameOf_TrainingOp = input("> Name of Training Operation: ") # input name of the training operation
print("------------------------------------------------------------------------")
nameOf_Platoon = input("> Name of Platoon: ") # input Name of Platoon



#----------(BEGIN) This section Covers the PL----------#
print("------------------------------------------------------------------------")
nameOf_Pl = input("> Name & Rank of Platoon Leader: ") # input name of platoon leader

question1_Pl = input(f">> Will {nameOf_Pl} be with the {nameOf_Platoon} during the whole deration of {nameOf_TrainingOp}? (yes/no) ") # confirms if Pl will be with Platoon the whole time
yes_Pl = question1_Pl.strip().lower() == "yes"
no_Pl = question1_Pl.strip().lower() == "no"

if yes_Pl:
    print(f">>> Confirmed that {nameOf_Pl} will be with {nameOf_Platoon} the whole time during the training event.")

elif no_Pl:
    print(f">>> Sence {nameOf_Pl} will not be with {nameOf_Platoon} the whole time, the PSG must be ready to take over as PL during his/her abssence")

else:
    print(f">>> You must enter a valid response (yes/no)")
#----------(END) This section Covered the PL------------#




#----------(BEGIN) This section Covers the PSG----------#
# Need to turn this into a while True loop:
print("------------------------------------------------------------------------")
nameOf_Psg = input("> Name & Rank of PSG: ") # Name of platoon PSG

question1_Psg = input(f">> Will {nameOf_Psg} be with the {nameOf_Platoon} during the whole duration of {nameOf_TrainingOp}? (yes/no) ")
yes_Psg = question1_Psg.strip().lower() == "yes"
no_Psg = question1_Psg.strip().lower() == "no"

if yes_Psg:
    print(f">>> Confirmed that {nameOf_Psg} will be with {nameOf_Platoon} the whole time during the training event.")

elif no_Psg:
    print(f">>> Sence {nameOf_Psg} will not be with {nameOf_Platoon} the whole time, the WSL must be ready to take over as PL during his/her abssence")

else:
    print(f">>> You must enter a valid response (yes/no)")
#----------(end) This section Covered the PSG-----------#


#----------(Begin) This section Covers the RTO-----------#
print("------------------------------------------------------------------------")
nameOf_Rto = input("> Name & Rank of RTO: ") # input Name of Platoon RTO 

question1_Rto = input(f">> Will {nameOf_Rto} be with the {nameOf_Platoon} during the whole duration of {nameOf_TrainingOp}? (yes/no) ")
yes_Rto = question1_Rto.strip().lower() == "yes"
no_Rto = question1_Rto.strip().lower() == "no"

if yes_Rto:
    print(f">>> Confirmed that {nameOf_Rto} will be with {nameOf_Platoon} the whole time during the training event.")

elif no_Rto:
    print(f">>> Sence {nameOf_Rto} will not be with {nameOf_Platoon} the whole time, a RFL must be ready to take over as RTO during his/her abssence")

else:
    print(f">>> You must enter a valid response (yes/no)")









print("========================================================================")
print("========================> Operation summary <===========================")
print("========================================================================")
print("\n")

print("========================================================================")
print("=========================> Platoon Manning <============================")
print()

print(f"*> Name of Training Operation------------------------------------------->: {nameOf_TrainingOp}")
print(f"*> Platoon Conducting the Operation------------------------------------->: {nameOf_Platoon}")
print(f"*> Name & Rank of PL---------------------------------------------------->: {nameOf_Pl}")
print(f"*> Name & Rank of PSG--------------------------------------------------->: {nameOf_Psg}")
print(f"*> Name & Rank of RTO--------------------------------------------------->: {nameOf_Rto}")



