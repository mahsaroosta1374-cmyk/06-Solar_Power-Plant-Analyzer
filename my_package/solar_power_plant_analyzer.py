import csv

class SolarRecord():
    def __init__(self, date, energy_generated, sunlight_hours, temperature, weather):
        self.date = date
        self.energy_generated = energy_generated
        self.sunlight_hours = sunlight_hours
        self.temperature = temperature
        self.weather = weather
        
    def __str__(self):
        return f"Date: {self.date}, Energy_generated: {self.energy_generated}, Sunlight_hours: {self.sunlight_hours}, Temperature: {self.temperature}, Weather: {self.weather}"
    
class SolarPlant():
    def __init__(self):
        self.records = []
        
    def add_record(self, record):
        for existing_record in self.records:
            if existing_record.date == record.date:
                print("This date is already existed!")
                return
        if record.energy_generated < 0:
                print("The generated energy can not be negative!")
                return
        if record.sunlight_hours < 0 or record.sunlight_hours > 24:
                print("The sunlight hours must be in the range of 0-24")
                return
        if record.temperature < -40 or record.temperature > 70:
                print("The temperature must be in the range of -40-70")
                return
        self.records.append(record)
        self.save_record()
    
    def remove_record(self, date):
        for record in self.records:
            if record.date == date:
                self.records.remove(record)
                self.save_record()
                print("The record was successfully removed!")
                return
        print("The date was not found! Please make sure enter the date correctly.")
    
    def show_all_records(self):
        if not self.records:
            print("There is no record!")
            return
        for existing_record in self.records:
            print(f"# {existing_record}")
    
    def search_by_date(self, date):
        for existing_record in self.records:
            if existing_record.date == date:
                return (existing_record)
        return None
    
    def edit_record(self, date, new_energy_generated, new_sunlight_hours, new_temperature, new_weather):
        for existing_record in self.records:
            if existing_record.date == date:
                if new_energy_generated < 0:
                        print("The generated energy can not be negative!")
                        return
                if new_sunlight_hours < 0 or new_sunlight_hours > 24:
                        print("The sunlight hours must be in the range of 0-24")
                        return
                if new_temperature < -40 or new_temperature > 70:
                        print("The temperature must be in the range of -40-70")
                        return
                existing_record.energy_generated = new_energy_generated
                existing_record.sunlight_hours = new_sunlight_hours
                existing_record.temperature = new_temperature
                existing_record.weather = new_weather
                self.save_record()
                return
        print("The date was not found! Please make sure enter the date correctly.")
    
    def statistics(self):
        
        total_days = len(self.records)
        if total_days == 0:
            print("There is no record!")
            return
        
        highest = self.records[0].energy_generated
        lowest = self.records[0].energy_generated
        energy = 0
        temp = 0
        sunlight_hr = 0
        
        for existing_record in self.records:
            energy += existing_record.energy_generated
            
            if existing_record.energy_generated > highest:
                highest = existing_record.energy_generated
            
            if existing_record.energy_generated < lowest:
                lowest = existing_record.energy_generated
            
            temp += existing_record.temperature
            sunlight_hr += existing_record.sunlight_hours
            
        avg_energy = energy / total_days
        avg_temperature = temp / total_days
        avg_sunlight_hr = sunlight_hr / total_days
        
        print(f"Total Days: {total_days}")
        print(f"Average Energy: {avg_energy:.2f} kW")
        print(f"Highest Energy: {highest:.2f} kW")
        print(f"Lowest Energy: {lowest:.2f} kW")
        print(f"Average Temperature: {avg_temperature:.1f} C")
        print(f"Average Sunlight Hours: {avg_sunlight_hr:.1f} h")
        return
    
    def best_production_day(self):
        
        if len(self.records) == 0:
            print("There is no record!")
            return
        highest = self.records[0].energy_generated
        date = self.records[0].date
        
        for existing_record in self.records:
            if existing_record.energy_generated > highest:
                highest = existing_record.energy_generated
                date = existing_record.date
        print("Best Production Day:")
        print(f"{date}")
        print(f"{highest} kWh")
        return
    
    def sunny_days_only(self):
        found = False
        count = 0
        for existing_record in self.records:
            if existing_record.weather == "sunny":
                found = True
                count += 1
                print(existing_record.date)
                print(f"Total Sunny Days: {count}")
        if not found:
            print("There is no sunny day!")
        return
    
    def days_above_average(self):
        energy = 0
        
        total_days = len(self.records)
        if total_days == 0:
            print("There is no record!")
            return
        
        for existing_record in self.records:
            energy += existing_record.energy_generated
        avg_energy = energy / total_days
         
        for existing_record in self.records:
            if existing_record.energy_generated > avg_energy:
                date = existing_record.date
                print(date)
                print(existing_record.energy_generated)
        return
    
    def save_record(self):
        fieldnames = ("Date", "Energy_generated", "Sunlight_hours", "Temperature", "Weather")
        with open("solar power plant analyzer.csv", mode = "w", newline = "") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for existing_record in self.records:
                record_dict = {"Date": existing_record.date, "Energy_generated": existing_record.energy_generated, "Sunlight_hours": existing_record.sunlight_hours, "Temperature": existing_record.temperature, "Weather": existing_record.weather}
                writer.writerow(record_dict)
    
    def load_record(self):
        self.records = []
        try:
            with open("solar power plant analyzer.csv", mode = "r", newline = "") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    record = SolarRecord(row["Date"], float(row["Energy_generated"]), float(row["Sunlight_hours"]), float(row["Temperature"]), row["Weather"])
                    self.records.append(record)
        except FileNotFoundError:
            pass

if __name__ == "__main__":
    print("You should use me as a package")