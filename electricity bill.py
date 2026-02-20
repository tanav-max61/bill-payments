#tae an input from the user for the number of units consumed
units = int(input("Enter the number of units consumed: "))

#check the conditions for the units used
#then check the prices of units and surcharge accordingly
#surcharge u=is the tax value
if(units < 50):
    amount = units * 2.60
    surcharge = 25

    #check for units > 100
elif (units <= 100):
    amount = 130 + ((units - 50) * 3.25)
    surcharge = 35
    
    #check for units > or = 100
elif (units <= 200):
    amount = 130 + 162.50 + ((units - 100) * 5.26)
    surcharge = 75

    #calculate and display how much does the bill cost
    #when units consumed are grated then 200
total = amount + surcharge
print("/nElectricity Bill %.2f" % total)
    