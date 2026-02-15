age = int(input("What is your age? Please type a number."))
if age >= 10 and age <= 20:
    opi = input("What is your favourite game? Your options are : Fortnite, Minecraft or Roblox.")
    gg = "Fortnite"
    gg = "Minecraft"
    bg = "Roblox"
    if opi == "Fortnite" or opi == "Minecraft":
        print("You are allowed to enter.")
    elif opi == "Roblox" :
        print("You are clearly an Ipad kid and too young. Stop lying and get a life.")
    else:
        print("Please enter a suitable option.")
else:
    print("Nothing personal but you may not enter.")