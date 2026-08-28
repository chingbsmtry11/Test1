import pandas as rb
csv_text = """patient_id,age,village,dosha_type,blood_pressure_systolic
P001,30,abc,vata,120
P002,45,qwe,kapha,110
P003,23,zxc,vata,130
P004,46,xyz,pitta,110
P005,56,mnb,vata,120
P005,29,zxc,vata,150
P006,34,abc,pitta,140
P007,70,poi,kapha,100
P008,37,lkj,vata,120
P009,45,bnm,vata,130
P010,54,zxc,kapha,110
P011,33,iop,pitta,100
P012,56,vbn,pitta,110
P013,34,ght,kapha,140
P014,45,hyt,pitta,150
P015,12,jhs,vata,100
"""
with open("patient_id.csv", "w") as f:
    f.write(csv_text)

df = rb.read_csv("patient_id.csv")
df