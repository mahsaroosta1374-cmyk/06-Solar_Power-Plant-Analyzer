from my_package.solar_power_plant_analyzer import SolarRecord, SolarPlant

plant = SolarPlant()
plant.load_record()

while True:
    print("\n ========== Solar Power Plant ==========")
    print("1. Add New Record")
    print("2. Remove Record")
    print("3. Show all Records")
    print("4. Search")
    print("5. Edit")
    print("6. Statistics")
    print("7. Show the Best Production Day")
    print("8. Show Sunny Days")
    print("9. Show Days Above Average")
    print("10. Exit")
    
    choice = input("PLease Enter Your Choice: ")
    
    if choice == "1":
        date = input("Please Enter Date (YYYY-MM-DD): ")
        energy_generated = float(input("Please Enter Generated Energy (kWh): "))
        sunlight_hours = float(input("Please Enter Sunlight Hours (h): "))
        temperature = float(input("Please Enter Temperature (°C): "))
        weather = input("Please Enter Weather: ")
        record = SolarRecord(date, energy_generated, sunlight_hours, temperature, weather)
        plant.add_record(record)
    
    elif choice == "2":
        date = input("Please Enter Date (YYYY-MM-DD): ")
        plant.remove_record(date)
    
    elif choice == "3":
        plant.show_all_records()
    
    elif choice == "4":
        date = input("Please Enter Date (YYYY-MM-DD): ")
        record = plant.search_by_date(date)
        if record == None:
            print("This Date was not Found!")
        else:
            print(record)
    
    elif choice == "5":
        date = input("Please Enter Date (YYYY-MM-DD): ")
        record = plant.search_by_date(date)
        if record == None:
            print("This Date was not Found!")
        else:
            new_energy_generated = float(input("Please Enter New Generated Energy (kWh): "))
            new_sunlight_hours = float(input("Please Enter New Sunlight Hours (h): "))
            new_temperature = float(input("Please Enter New Temperature (°C): "))
            new_weather = input("Please Enter New Weather: ")
            plant.edit_record(date, new_energy_generated, new_sunlight_hours, new_temperature, new_weather)
    
    elif choice == "6":
        plant.statistics()
    
    elif choice == "7":
        plant.best_production_day()
    
    elif choice == "8":
        plant.sunny_days_only()
    
    elif choice == "9":
        plant.days_above_average()
    
    elif choice == "10":
        print("Goodbye!")
        
    else:
        print("Invalid Choice! Please Try Again.")