data = {
        "north" : "10,20,30,40",
        "south" : "50,60,70,80",
        "west"  : "90,100,110,120",
        "east"  : "130,140,150,160"
}


zone = input("Enter the zone: ")

if zone in data:
    print("Found!")
    print("Sales: ", list(data[zone]))