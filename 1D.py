import pandas as rb
csv_text = """ patient_id,age,village,dosha_type,weight_kg,height_cm,blood_pressure_systolic,blood_pressure_diastolic,visits,consultation_fee
P001,21,abc,kapha,56,150,110,80,4,400
P002,55,qwe,vata,55,167,120,70,3,400
P003,24,bnm,kapha,76,170,140,90,4,400
P004,34,mnb,vata,64,145,130,100,5,400
P005,76,abc,pitta,54,170,120,90,4,400
P006,33,abc,vata,77,169,130,100,2,400
P007,32,lkj,pitta,80,150,120,90,5,400
P008,66,hgf,kapha,86,144,140,100,3,400
P009,23,poi,pitta,46,150,140,100,4,400
P010,19,yui,vata,46,167,130,90,2,400
P011,45,lkj,pitta,76,163,120,80,3,400
P012,32,dfg,vata,55,150,110,90,5,400
P013,29,xcv,kapha,75,157,120,100,1,400
P014,34,vgy,vata,65,159,120,90,4,400
P015,26,wdv,vata,56,160,110,80,2,400
P015,26,wdv,vata,56,160,110,80,2,400
P016,54,ggf,kapha,54,165,110,90,3,400
P017,23,hdd,vata,63,170,120,90,4,400
P017,23,hdd,vata,63,170,120,90,4,400
P018,42,yug,kapha,66,180,110,90,2,400
P019,32,ghu,None,56,160,110,100,5,400
P020,34,None,pitta,54,170,110,80,3,400
P021,23,hdg,pitta,54,180,120,90,2,400
P022,53,ghg,vata,55,159,110,90,3,400
P023,35,abc,kapha,75,146,110,70,6,400
P024,44,abc,vata,86,168,120,80,3,400
P025,27,hjg,pitta,56,175,120,90,4,400
P026,25,kxs,kapha,46,187,130,100,5,400
P027,34,cxj,vata,74,None,120,90,3,400
P028,45,gfx,pitta,50,165,130,100,5,400
"""

with open("healthcare_dataset.csv", "w") as f:
  f.write(csv_text)
df = rb.read_csv("healthcare_dataset.csv")
df