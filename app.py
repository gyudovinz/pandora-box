import random

necklaces = ["gold chain", "pearl necklace", "butterfly pendant", "star choker", "crystal locket"]
bracelets = ["gold bangle", "beaded bracelet", "charm bracelet", "pearl bracelet", "tennis bracelet"]
rings = ["signet ring", "pearl ring", "stackable band", "flower ring", "crystal ring"]
earrings = ["gold hoops", "pearl studs", "drop earrings", "crystal dangles", "star studs"]

print('Welcome to Pandora Box!')
print('Your jewelry outfit generator!')
print('')

choice = input('Would you like a random outfit or manual pick? (random/manual): ')

if choice == 'random':
    necklace = random.choice(necklaces)
    bracelet = random.choice(bracelets)
    ring = random.choice(rings)
    earring = random.choice(earrings)

    print("")
    print(" Here is your Pandora's Box outfit! ")
    print("Necklace  : " + necklace)
    print("Bracelet  : " + bracelet)
    print("Ring      : " + ring)
    print("Earrings  : " + earring)

elif choice == 'manual':
    print("")
    print("Please choose your necklace:")
    for i in range(len(necklaces)):
        print(str(i + 1) + ". " + necklaces[i])
    necklace = necklaces[int(input("Enter the number: ")) - 1]

    print("")
    print("Please choose your bracelet:")
    for i in range(len(bracelets)):
        print(str(i + 1) + ". " + bracelets[i])
    bracelet = bracelets[int(input("Enter the number: ")) - 1]

    print("")
    print("Please choose your ring:")
    for i in range(len(rings)):
        print(str(i + 1) + ". " + rings[i])
    ring = rings[int(input("Enter the number: ")) - 1]

    print("")
    print("Please choose your earrings:")
    for i in range(len(earrings)):
        print(str(i + 1) + ". " + earrings[i])
    earring = earrings[int(input("Enter the number: ")) - 1]

    print("")
    print(" Here is your Pandora's Box outfit! ")
    print("Necklace  : " + necklace)
    print("Bracelet  : " + bracelet)
    print("Ring      : " + ring)
    print("Earrings  : " + earring)

else:
    print(' ')
    print("Invalid choice. Please restart the program and choose either 'random' or 'manual'.")