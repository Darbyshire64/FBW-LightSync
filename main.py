from SimConnect import SimConnect, AircraftRequests


# Initalize The Connection To The Sim
sim = SimConnect()
aq = AircraftRequests(sim, _time=2000)

# Quit if a Connection to the Sim Cannot Be Established
if aq is None:
    print("Sim: Not Connected")
    exit()
print("Sim: Connected")


def get_domelight_state():
    return aq.get("LIGHT_CABIN")

domelight = get_domelight_state()
print("Domelight")

