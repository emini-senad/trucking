class Truck:
    def __init__(self, truck_id, brand, model, driver_name):
        self.truck_id = truck_id
        self.brand = brand
        self.model = model
        self.driver_name = driver_name
        self.trailer = None

    def assign_trailer(self, trailer):
        self.trailer = trailer

    def __str__(self):
        return f"{self.brand} {self.model} driven by {self.driver_name}"


class Trailer:
    def __init__(self, trailer_id, type, capacity_tons):
        self.trailer_id = trailer_id
        self.type = type
        self.capacity_tons = capacity_tons

    def __str__(self):
        return f"{self.type} trailer with {self.capacity_tons} tons capacity"