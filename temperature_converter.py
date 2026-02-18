def convert_to_fahrenheit(celcius): # celcius to fahrenheit
    fahrenheit = (celcius *9/5) + 32
    return fahrenheit
def convert_to_celsius(fahrenheit): #fahrenheit to celcius
    celcius = (fahrenheit - 32) *5/9
    return celcius
def convert_to_kelvin(celcius): #celcius to kelvin
    kelvin = celcius + 273.15
    return kelvin
def convert_from_kelvin(kelvin):#kelvin to celcius
    celcius = kelvin-273.15
    return celcius
def convert_from_fahrenheit(fahrenheit): #fahrenheit to kelvin
    kelvin = (fahrenheit -32) *5/9 + 273.15
    return kelvin
def from_kelvin_fahrenheit(kelvin): #kelvin to fahrenheit
    fahrenheit = (kelvin -273.15) *9/5 + 32
    return fahrenheit
print('===============================================')
print('                TEMPERATURE CONVERTER')
print('===============================================')
while True:
    print('1. Convert from fahrenheit to celcius\n2. Convert from celcius to fahrenheit\n3. Convert from celcius to kelvin \n4. Convert from kelvin to celcius \n5. Convert from fahrenheit to kelvin \n6. Convert from kelvin to fahrenheit')
    print('7. Exit')
    print(----------------------------------------------)
    try:
        choice = int(input('Enter your choice (1-7)'))
        if choice ==7:
            print('Programmed by Hussein Ddamulira.\nExiting...........')
            break
        elif choice ==1:
            temp = float(input('Enter temperature in in fahrenheit: '))
            result = convert_to_celsius(temp)
            print(f'{temp}°F = {result:.2f}°C')
            print(--------------------------------------)
        elif choice ==2:
            temp = float(input('Enter temperature in celcius: '))
            result = convert_to_fahrenheit(temp)
            print(f'{temp}°C = {result:.2f}°F')
            print(--------------------------------------)
        elif choice ==3:
            temp = float(input('Enter temperature in celcius: '))
            result = convert_to_kelvin(temp)
            print(f'{temp}°C = {result:.2f}°K')
            print(--------------------------------------)
        elif choice ==4:
            temp = float(input('Enter temperature in kelvin'))
            result = convert_from_kelvin(temp)
            print(f'{temp}°K = {result:.2f}°C')
            print(--------------------------------------)
        elif choice ==5:
            temp = float(input('Enter temperature in fahrenheit: '))
            result = convert_from_fahrenheit(temp)
            print(f'{temp}°F = {result:.2f}°K')
            print(--------------------------------------)
        elif choice ==6:
            temp = float(input('Enter temperature in kelvin: '))
            result = from_kelvin_fahrenheit(temp)
            print(f'{temp}°K = {result:.2f}°F')
            print(--------------------------------------)
        else:
            print('Invalid choice')
        input('Press enter to continue......')
    except ValueError:
        print('Error occured due to an invalid input by the user.')
            