def get_zone(zip_code):
    zip_code = int(zip_code)
    if 1 <= zip_code <= 6999:
        return 1
    elif 7000 <= zip_code <= 19999:
        return 2
    elif 20000 <= zip_code <= 35999:
        return 3
    elif 36000 <= zip_code <= 62999:
        return 4
    elif 63000 <= zip_code <= 84999:
        return 5
    elif 85000 <= zip_code <= 99999:
        return 6
    else:
        return -1

def get_package_type(package_type, zone):
    if package_type == "Post_Card":
        return .2 + (0.03 * zone)
    elif package_type == "Large_Post_Card":
        return .37 + (0.03 * zone)
    elif package_type == "Envelope":
        return .37 + (0.04 * zone)
    elif package_type == "Large_Envelope":
        return .6 + (0.05 * zone)
    elif package_type == "Package":
        return 2.95 + (0.25 * zone)
    elif package_type == "Large_Package":
        return 3.95 + (0.35 * zone)

def define_package_type(length, height, width):
    size = length + 2 * height + 2 * width  
    if (3.5 <= length <= 4.25) and (3.5 <= height <= 6) and (.007 <= width <= 0.016):
        return "Post_Card"
    elif (4.25 <= length <= 6) and (6 <= height <= 11.5) and (0.007 <= width <= 0.016):
        return "Large_Post_Card"
    elif (3.5 <= length <= 6.125) and (5 <= height <= 11.5) and (0.016 <= width <= .25):
        return "Envelope"
    elif (6.125 <= length <= 24) and (11 <= height <= 18) and (.25 <= width <= .5):
        return "Large_Envelope"
    elif size <= 84:
        return "Package"
    elif size <= 130:
        return "Large_Package"
    else:
        return None  

def main():
    data = input("Enter start zip, end zip, length, height, width (separated by commas): ")
    parts = [p.strip() for p in data.split(",")]

    if len(parts) != 5:
        print("UNMAILABLE")
        return

    try:
        start_zone = get_zone(parts[0])
        end_zone = get_zone(parts[1])
        length = float(parts[2])
        height = float(parts[3])
        width = float(parts[4])
    except ValueError:
        print("UNMAILABLE")
        return

    package_type = define_package_type(length, height, width)

    if start_zone == -1 or end_zone == -1 or package_type is None:
        print("UNMAILABLE")
        return

    zones = abs(start_zone - end_zone)
    cost = get_package_type(package_type, zones)

    print(f"Type: {package_type}")
    print(f"Cost: ${cost:.2f}")

main()




    

