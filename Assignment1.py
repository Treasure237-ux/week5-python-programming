# Base Class
class Smartphone:
    def __init__(self, brand, model, battery_life,):
        self.brand = brand
        self.model = model
        self.battery_life = battery_life  # in hours
        self.is_on = False
    
    def power_on(self):
        if self.is_on == False:
            self.is_on = True
            print(f"{self.brand} {self.model} is now ON.")
        else:
            print(f"{self.brand} {self.model} is already ON.")

    def power_off(self):
        if self.is_on == True:
            self.is_on = False
            print(f"{self.brand} {self.model} is now OFF.")
        else:
            print(f"{self.brand} {self.model} is already OFF.")

    def use_battery(self, hours):
        if self.battery_life > 0:
            self.battery_life -= hours
            print(f"{self.model} battery used for {hours}h, remaining: {self.battery_life}h")
        else:
            print(f"{self.model} battery is dead! Please charge.")

    def charge(self, hours):
        self.battery_life += hours
        print(f"{self.model} charged for {hours}h. Battery life: {self.battery_life}h")

# Inherited Class: GamingSmartphone
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, battery_life, gpu_power):
        super().__init__(brand, model, battery_life)
        self.gpu_power = gpu_power
    
    def play_game(self, game_name, hours):
        if self.is_on == True:
            print(f"Playing {game_name} on {self.model} with GPU power {self.gpu_power}")
            self.use_battery(hours * 2)  # gaming drains faster
        else:
            print(f"Cannot play, {self.model} is OFF.")

# Inherited Class: CameraSmartphone
class CameraSmartphone(Smartphone):
    def __init__(self, brand, model, battery_life, camera_megapixels):
        super().__init__(brand, model, battery_life)
        self.camera_megapixels = camera_megapixels
    
    def take_photo(self):
        if self.is_on == True:
            print(f"📸 Photo taken with {self.camera_megapixels}MP camera on {self.model}")
            self.use_battery(1)
        else:
            print(f"Cannot take photo, {self.model} is OFF.")

# Demonstration
phone1 = GamingSmartphone("Asus", "ROG Phone 7", 10, "High")
phone2 = CameraSmartphone("Samsung", "Galaxy S23", 12, 108)

phone1.power_on()
phone1.play_game("Call of Duty", 2)

phone2.power_on()
phone2.take_photo()
phone2.use_battery(3)
