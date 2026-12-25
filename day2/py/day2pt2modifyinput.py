


with open("day2input_modified.txt", "w", encoding="utf-8") as file:
    # So we print r 
    # Dictionary {'v': 117, 'g': 271, 'r': 260, 'b': 189, 'o': 235}
    for x in range(260):
        print("r", file=file, sep="")

    for x in range(117):
            print("v", file=file, sep="")

    for x in range(189):
            print("b", file=file, sep="")

    for x in range(271):
                print("g", file=file, sep="")

    for x in range(235):
                    print("o", file=file, sep="")