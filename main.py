#Ask for today's temperature
temperature=int(input("What is today's temperature(in celcius)?"))

#Decide between a jacket or t-shirt
if temperature < 20:
    outfit="jacket"
    print("Wear a", outfit)
else:
    outfit="t-shirt"
    print("Wear a", outfit)

#Ask whether it is raining
raining=input("Is it raining today(yes/no)?")
if raining == "yes":
    print("Bring an umbrella")

#Ask for the wind speed
windspeed=int(input("What is the wind speed in km/h?"))

#Decide whether a wind breaker is needed
if windspeed < 30:
    windbreaker="no"
    print("You don't have to wear a windbreaker over the", outfit)
else:
    windbreaker="Yes"
    print("You have to wear a windbreaker over the", outfit)

#Ask whether there are puddles on the road
puddle=input("Are there puddles on the road(yes/no)?")

#Decide between boots and sneakers
if puddle == "yes":
    shoes="boots"
    print("Wear", shoes)
else:
    shoes="sneakers"
    print("Wear", shoes)

#Print the final outfits
print("Temperature-", temperature)
print("Outfit chosen-", outfit)
print("Is it raining?", raining)
print("Windbreaker needed?", windbreaker)
print("Shoes chosen-", shoes)

