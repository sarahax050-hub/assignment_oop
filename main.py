#delivery address class:
class delivery_address:

    def __init__(self, city, street, buildingnumber):
        self.city = city
        self.street = street
        self.buildingnumber = buildingnumber   # __init__ is to work automatically when new object is added

    def get_full_address(self):
        return f"{self.buildingnumber} {self.street}, {self.city}"

address1 = delivery_address("Cairo", "Tahrir Street", 15)

#shipment class:

class Shipment:

    def __init__(self, trackingCode, description, weight, deliveryfee, destination):
        self.__trackingCode = trackingCode    #private, read only
        self.set_description(description)     #private, read and write (set is for validation)
        self.set_weight(weight)               #private, read and write
        self.__deliveryfee = deliveryfee      #public getter and private setter
        self.set_destination(destination)     #public, read and write

    # trackingCode, getter only:
    def get_tracking_code(self):
        return self.__trackingCode

    # description, getter and setter:
    def get_description(self):
        return self.__description

    def set_description(self, value):
        if value != "":
            self.__description = value
        else:
            print("Invalid Description")

    # weight, getter and setter
    def get_weight(self):
        return self.__weight

    def set_weight(self, value):
        if value > 0:
            self.__weight = value
        else:
            print("Invalid Weight")

    # deliveryfee, getter only
    def get_delivery_fee(self):
        return self.__deliveryfee

    # destination, getter and setter(public)
    def get_destination(self):
        return self.__destination

    def set_destination(self, value):
        self.__destination = value

    # estimated cost
    def get_estimated_cost(self):
        return self.__deliveryfee + (self.__weight * 5)

    #update delivery fee
    def update_deliveryfee(self, newfee):
        if newfee > 0:
            self.__deliveryfee = newfee

    #print shipment
    def PrintShipment(self):
        print("Tracking code:", self.get_tracking_code())
        print("Description:", self.get_description())
        print("Weight:", self.get_weight(), "KG")
        print("Delivery fee:", self.get_delivery_fee(), "EGP")
        print("Destination:", self.get_destination().get_full_address())
        print("Estimated cost:", self.get_estimated_cost(), "EGP")

shipment = Shipment("SH-101", "laptop", 3, 100, address1)

#delivery center class:
class deliverycenter:

    def __init__(self):
        self.__shipments = [None] * 10

    #indexer(getter)
    def __getitem__(self, index):
        if 0 <= index < 10:
            return self.__shipments[index]
        return None

    #indexer(setter)
    def __setitem__(self, index, shipment):
        if 0 <= index < 10:
            self.__shipments[index] = shipment

    #add shipment:
    def addshipment(self, shipment):
        for i in range(10):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True

        return False

center = deliverycenter()

address = delivery_address("Cairo", "Tahrir Street", 15)
shipment = Shipment("SH-101", "laptop", 3, 100, address)

result = center.addshipment(shipment)

print(result)
center[0].PrintShipment()
print(center[15])

#main:س
def main():

    center = deliverycenter()

    for i in range(3):
        print(f"\nEnter shipment{i + 1} data")

        #entering info:
        trackingcode = input("Tracking code: ")
        description = input("Description: ")
        weight = float(input("Weight: "))
        deliveryfee = float(input("Delivery fee: "))
        city = input("city: ")
        street = input("Street: ")
        buildingnumber = int(input("Building number: "))

        address = delivery_address(city, street, buildingnumber)

        shipment = Shipment(
            trackingcode,
            description,
            weight,
            deliveryfee,
            address)

        result = center.addshipment(shipment)  #result either true or false

        if result:
            print("\nShipment added successfully.")
        else:
            print("Delivery center is full.")

    print("\n--- All  the shipments")

    for i in range(10):                        #the 10 of the first private list in delivery center class
        if center[i] is not None:
            center[i].PrintShipment()          #if there is a shipment, even if it's less than 10

    searchcode = input("\nEnter a tracking code to search: ")

    found = False                              #assuming that we didn't find a shipment

    for i in range(10):                        #looping to see if there's a shipment
        if center[i] is not None:
            if center[i].get_tracking_code() == searchcode:   #comparing the already existing shipment code with the input(searchcode)
                print("Shipment found:", searchcode, "-", center[i].get_description())
                found = True
                break                          #shipment is found so breaking the loop

    if not found:
        print("Shipment not found.")           #looped through the list and found nothing


main()
