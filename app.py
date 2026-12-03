from datetime import datetime

bins = [
    {"id": 101, "area": "Main Street", "level": 92},
    {"id": 102, "area": "School Road", "level": 65},
    {"id": 103, "area": "Market Area", "level": 85},
    {"id": 104, "area": "Bus Stand", "level": 40},
    {"id": 105, "area": "Park Street", "level": 30},
    {"id": 106, "area": "Village Center", "level": 55}
]

requests = []

def display_bins():

    print("\nSMART WASTE MANAGEMENT SYSTEM")

    for bin in bins:

        print("\nBin ID:", bin["id"])
        print("Area:", bin["area"])
        print("Waste Level:", bin["level"], "%")

        if bin["level"] >= 80:
            print("ALERT: Garbage Collection Required")
        else:
            print("Status: Normal")


def pickup_request():

    name = input("Enter Name: ")
    area = input("Enter Area: ")
    waste = input("Enter Waste Type: ")

    requests.append({
        "name": name,
        "area": area,
        "waste": waste,
        "time": datetime.now()
    })

    print("\nPickup Request Submitted Successfully!")


display_bins()

pickup_request()