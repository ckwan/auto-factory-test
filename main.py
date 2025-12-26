def sort(width, height, length, mass):
    volume = width * height * length

    bulky = volume >= 1000000 or max(width, height, length) >= 150
    heavy = mass >= 20

    if bulky and heavy:
        return "REJECTED"
    if bulky or heavy:
        return "SPECIAL"

    return "STANDARD"


if __name__ == "__main__":
    print("\n minimum test cases: \n")
    print(sort(50, 50, 50, 10)) #STANDARD below threshold
    print(sort(200, 50, 50 , 10)) #SPECIAL bulky
    print(sort(200, 200, 200, 25)) #REJECTED bulky and heavy
    print("\n edge cases: \n")
    #edge cases
    print(sort(100, 100, 100, 19.99)) #SPECIAL bulky
    print(sort(150, 100, 50, 10)) #SPECIAL bulky
    print(sort(100, 100, 100, 20)) #REJECTED bulky and heavy