# This is the Base class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def info(self):
        return f"{self.brand} {self.model}"

# Derived class (Smartphone inherits from Base class; Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, camera_mp):
        super().__init__(brand, model)  # Call parent constructor
        self.storage = storage
        self.camera_mp = camera_mp

    def take_photo(self):
        return f"Taking a photo with {self.camera_mp}MP camera!"

    def storage_info(self):
        return f"Storage available: {self.storage}GB"


# Create objects
phone1 = Smartphone("Apple", "iPhone 15", 256, 48)
phone2 = Smartphone("Samsung", "Galaxy S24", 512, 108)

# Use methods
print(phone1.info())
print(phone1.take_photo())
print(phone1.storage_info())

print(phone2.info())
print(phone2.take_photo())
print(phone2.storage_info())
