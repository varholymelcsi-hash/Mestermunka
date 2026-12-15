telephely = "Kozpont_Switch0" 
vlanok = {10: "Szerverek", 20: "Vezetoseg", 30: "Iroda_IT", 40: "Vendeg_WiFi"} 
 
print("--- GENERALT CISCO IOS KONFIGURACIO ---") 
print("enable") 
print("configure terminal") 
print("hostname " + telephely) 
 
for vlan_id, nev in vlanok.items(): 
    print("vlan " + str(vlan_id)) 
    print(" name " + nev) 
    print("exit") 
 
print("end") 
print("write memory") 