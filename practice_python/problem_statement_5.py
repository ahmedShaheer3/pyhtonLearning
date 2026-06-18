# Q5: Vigisea Ship Logger
# Since you work on Vigisea — write a Ship class that:

# Has name, imo_number, status ("docked", "at_sea", "inspection")
# depart() method — changes status to "at_sea", raises ValueError if already at sea
# dock() method — changes status to "docked", raises ValueError if already docked
# @property is_available — returns True only if status is "docked"
# A @classmethod from_dict(data) — creates Ship from a dictionary
# __repr__ showing Ship(name='Vigisea', imo='IMO123', status='docked')

class Ship:
    def __init__(self, name, imo_number, status="docked"):
        self.name = name
        self.imo_number = imo_number
        self.status = status

    def depart(self):
        if self.status == "at_sea":
            raise ValueError("Ship is already at sea!")
        self.status = "at_sea"

    def dock(self):
        if self.status == "docked":
            raise ValueError("Ship is already docked!")
        self.status = "docked"

    @property
    def is_available(self):
        return self.status == "docked"
 # The main reason for @classmethod is creating instances in DIFFERENT ways:
 # in this new instance is being made of Ship class but with different data or we can do some busines logs with data and then create instance
    @classmethod
    def from_dict(cls, data):
            # Business logic 1 — validate required fields
        if "name" not in data or "imo" not in data:
            raise ValueError("Missing required fields: name, imo")

        # Business logic 2 — transform/clean data
        name = data["name"].strip().upper()        # clean whitespace, uppercase
        imo = data["imo"].replace(" ", "")         # remove spaces from IMO
        status = data.get("status", "docked")      # default status if missing

        # Business logic 3 — validate business rules
        if not imo.startswith("IMO"):
            raise ValueError(f"Invalid IMO number: {imo}")

        # Now create the instance with clean validated data
        return cls(name, imo, status)

    def __repr__(self):
        return f"Ship(name='{self.name}', imo='{self.imo_number}', status='{self.status}')"


# Test
ship = Ship("Vigisea", "IMO123")
print(ship)                # Ship(name='Vigisea', imo='IMO123', status='docked')
print(ship.is_available)   # True
ship.depart()
print(ship.status)         # at_sea
print(ship.is_available)   # False

try:
    ship.depart()          # ValueError: Ship is already at sea!
except ValueError as e:
    print(e)

ship2 = Ship.from_dict({"name": "Ocean", "imo": "IMO456", "status": "docked"})
print(ship2)               # Ship(name='Ocean', imo='IMO456', status='docked')