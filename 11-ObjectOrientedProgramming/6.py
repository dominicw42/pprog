class Phone:
    def __init__(self, brand, battery_level=50, is_locked=True):
        self.brand = brand
        self.battery_level = battery_level
        self.is_locked = is_locked

    def unlock(self):
        self.is_locked = False

    def lock(self):
        self.is_locked = True

    def charge(self, amount):
        self.battery_level = min(100, self.battery_level + amount)

    def show_properties(self):
        print(
            f"Phone: {self.brand}, Battery: {self.battery_level}%, "
            f"Locked: {self.is_locked}"
        )


my_phone = Phone("Pixel 9", battery_level=65, is_locked=True)
my_phone.show_properties()
my_phone.unlock()
my_phone.charge(20)
my_phone.show_properties()
my_phone.lock()
my_phone.show_properties()
