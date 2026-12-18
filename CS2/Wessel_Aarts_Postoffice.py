"""
Flower Box:

Name: W. Aarts
Description: A post office program that determines the mail type and the cost to send it.
    User enters a start zip, end zip, length, height and width separated by commas.
    The program finds the zone of each zip, picks the package type from the size,
    and prints the type and cost. Bad input prints UNMAILABLE.
Date: 12/8/26
Log: Untested version 1: 12/15/26

     Repairs: 12/16/26
"""


def get_zone(zip_code):
    """
    Description: Finds which zone a zip code is in.
    Parameters: zip_code, the zip code as text
    Returns: zone number 1 to 6, or -1 if the zip is not in a zone
    """
    zip_code = int(zip_code)                     # text to number, bad text causes aluerror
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
        return -1                                # outside all zones


def get_package_type(package_type, zone):
    """
    Description: Works out the cost from the package type and number of zones traveled.
    Parameters: package_type, the type name; zone, how many zones the mail crosses
    Returns: the cost as a number
    """
    if package_type == "Post_Card":
        return .2 + (0.03 * zone)                # base price + price per zone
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
    """
    Description: Picks the package type from the size.
    Parameters: length, height, width in inches
    Returns: the type name, or None if too big to mail
    """
    size = length + 2 * height + 2 * width       # length + girth, used for packages
    if (3.5 <= length <= 4.25) and (3.5 <= height <= 6) and (.007 <= width <= 0.016):
        return "Post_Card"
    elif (4.25 <= length <= 6) and (6 <= height <= 11.5) and (0.007 <= width <= 0.016):
        return "Large_Post_Card"
    elif (3.5 <= length <= 6.125) and (5 <= height <= 11.5) and (0.016 <= width <= .25):
        return "Envelope"
    elif (6.125 <= length <= 24) and (11 <= height <= 18) and (.25 <= width <= .5):
        return "Large_Envelope"
    elif size <= 84:                             # anything not flat mail is a package
        return "Package"
    elif size <= 130:
        return "Large_Package"
    else:
        return None                              # over 130 is too big


def main():
    """
    Description: Gets the input, checks it, and prints the type and cost.
    Parameters: none
    Returns:
    """
    data = input("Enter start zip, end zip, length, height, width (separated by commas): ")
    parts = [p.strip() for p in data.split(",")]     # split at commas and remove spaces

    if len(parts) != 5:                          # needs exactly 5 values
        print("UNMAILABLE")
        return

    try:
        start_zone = get_zone(parts[0])
        end_zone = get_zone(parts[1])
        length = float(parts[2])                 # float so decimals work
        height = float(parts[3])
        width = float(parts[4])
    except ValueError:                           # letters or bad numbers end up here
        print("UNMAILABLE")
        return

    package_type = define_package_type(length, height, width)

    if start_zone == -1 or end_zone == -1 or package_type is None:
        print("UNMAILABLE")
        return

    zones = abs(start_zone - end_zone)           # abs so direction does not matter
    cost = get_package_type(package_type, zones)

    print(f"Type: {package_type}")
    print(f"Cost: ${cost:.2f}")                  # 2 decimal places for money/ 20 cents


main()
