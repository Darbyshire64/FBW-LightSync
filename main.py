from SimConnect import SimConnect, AircraftRequests


# Initalize The Connection To The Sim
sim = SimConnect()
aq = AircraftRequests(sim, _time=2000)

# Quit if a Connection to the Sim Cannot Be Established
if aq is None:
    print("Sim: Not Connected")
    exit()

print("Sim: Connected")

dome_light_state = aq.get("LIGHT_CABIN")
print(f"Dome Light On/Off: {dome_light_state}")