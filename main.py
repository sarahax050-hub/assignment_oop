import copy
#delivery address class:
class delivery_address:

    def __init__(self, city, street, buildingnumber):
        self.city = city
        self.street = street
        self.buildingnumber = buildingnumber   # __init__ is to work automatically when new object is added

    def get_full_address(self):
        return f"{self.city}, {self.street}, {self.buildingnumber}"

#shipment class:

class Shipment:

    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address):
        self.__trackingCode = tracking_code                #private, read only
        self.set_description(description)                 #private, read and write(set is for validation)
        self.set_weight(weight)                           #private, read and write
        self.__delivery_fee = (delivery_fee)                #public getter and private setter
        self.set_destination(destination)                #public, read and write
        self.set_delivery_address(delivery_address)       #private, read and write

    # trackingCode, getter only:
    def get_tracking_code(self):
        return self.__trackingCode

    # description, getter and setter:
    def get_description(self):
        return self.__description

    def set_description(self, value):
        if value.strip() == "":
            raise ValueError("Description cannot be empty")
        self.__description = value

    # weight, getter and setter
    def get_weight(self):
        return self.__weight

    def set_weight(self, value):
        if value <= 0:
            raise ValueError("weight must be positive")
        self.__weight = value

    # delivery fee, getter and private setter:
    def get_delivery_fee(self):
        return self.__delivery_fee

    def __set_delivery_fee(self, value):
        if value <= 0:
            raise ValueError("Delivery fee must be greater than 0.")
        self.__delivery_fee = value

    # destination, getter and public setter:
    def get_destination(self):
        return self.__destination

    def set_destination(self, value):
        if value.strip() == "":
            raise ValueError("Destination cannot be empty.")
        self.__destination = value

    def get_delivery_address(self):
        return self.__delivery_address

    def set_delivery_address(self, value):
        self.__delivery_address = value

    #estimated cost
    def get_estimated_cost(self):
        return self.get_delivery_fee() + self.get_weight() * 5

    #update delivery fee
    def update_delivery_fee(self, newfee):
        if newfee > 0:
            self.__set_delivery_fee(newfee)

    #print shipment
    def PrintShipment(self):
        print("Tracking code:", self.get_tracking_code())
        print("Description:", self.get_description())
        print("Weight:", self.get_weight(), "KG")
        print("Delivery fee:", self.get_delivery_fee(), "EGP")
        print("Destination:", self.get_destination())
        print("Delivery Address:", self.get_delivery_address().get_full_address())
        print("Estimated cost:", self.get_estimated_cost(), "EGP")

#child classes:
class StandardShipment(Shipment):
    pass

class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination,delivery_address, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination, delivery_address)
        self.set_extra_fee(extra_fee)

    #extra fee getter and setter:
    def get_extra_fee(self):
        return self.__extra_fee

    def set_extra_fee(self, value):
        if value < 0:
            raise ValueError("Extra fee must be >= 0.")
        self.__extra_fee = value

    #overriding with estimated cost
    def get_estimated_cost(self):
        return super().get_estimated_cost() + self.get_extra_fee()

    def PrintShipment(self):
        print("Tracking code:", self.get_tracking_code())
        print("Description:", self.get_description())
        print("Weight:", self.get_weight(), "KG")
        print("Delivery fee:", self.get_delivery_fee(), "EGP")
        print("Extra fee:", self.get_extra_fee(), "EGP")
        print("Destination:", self.get_destination())
        print("Delivery Address:", self.get_delivery_address().get_full_address())
        print("Estimated cost:", self.get_estimated_cost(), "EGP")

class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination, delivery_address)
        self.set_destination_country(destination_country)
        self.set_customs_fee(customs_fee)

    #destination country getter and setter:
    def get_destination_country(self):
        return self.__destination_country

    def set_destination_country(self, value):
        if value.strip()== "":
            raise ValueError("Destination country cannot be empty")
        self.__destination_country= value

    def get_customs_fee(self):
        return self.__customs_fee

    def set_customs_fee(self, value):
        if value < 0:
            raise ValueError("Customs fee must be >= 0")
        self.__customs_fee= value

    #override with estimated cost:
    def get_estimated_cost(self):
        return super().get_estimated_cost() + self.get_customs_fee()

    def PrintShipment(self):
        print("\nInternational Shipment")
        print("Tracking Code:", self.get_tracking_code())
        print("Description:", self.get_description())
        print("Weight:", self.get_weight(), "KG")
        print("Delivery Fee:", self.get_delivery_fee(), "EGP")
        print("Destination:", self.get_destination())
        print("Delivery Address:", self.get_delivery_address().get_full_address())
        print("Destination Country:", self.get_destination_country())
        print("Customs Fee:", self.get_customs_fee(), "EGP")
        print("Estimated Cost:", self.get_estimated_cost(), "EGP")

#delivery center class:
class deliverycenter:
    def __init__(self, center_name):
        self.center_name = center_name
        self.__shipments = [None] * 20

    #indexer(getter)
    def __getitem__(self, index):
        if 0 <= index < 20:
            return self.__shipments[index]
        return None

    #indexer(setter)
    def __setitem__(self, index, shipment):
        if 0 <= index < 20:
            self.__shipments[index] = shipment

    #add shipment:
    def add_shipment(self, shipment):
        for i in range(20):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    #search shipment:
    def search_shipment(self, tracking_code):
        for i in range(20):
            if (self.__shipments[i] is not None and
                    self.__shipments[i].get_tracking_code() == tracking_code):
                return self.__shipments[i]
        return None

    #remove shipment:
    def remove_shipment(self, tracking_code):
        for i in range(20):
            if (self.__shipments[i] is not None and
                self.__shipments[i].get_tracking_code() == tracking_code):
                self.__shipments[i] = None
                return True
        return False

    #print all shipments:
    def print_all_shipments(self):
        print("\n" + "=" * 40)
        print("Delivery Center :", self.center_name)
        print("=" * 40)

        for i in range(20):
            if self.__shipments[i] is not None:
                self.__shipments[i].PrintShipment()
                print("-" * 40)

#main:س
def main():
    center = deliverycenter(input("Enter delivery center name: "))
    print("\nStandard shipment:")

    s1 = StandardShipment(
        input("Tracking code: "),
        input("Description: "),
        float(input("Weight: ")),
        float(input("Delivery fee: ")),
        input("Destination: "),
        delivery_address(
            input("City: "),
            input("Street: "),
            int(input("Building number: "))
        )
    )

    print("\nExpress shipment:")

    s2 = ExpressShipment(
        input("Tracking code: "),
        input("Description: "),
        float(input("Weight: ")),
        float(input("Delivery fee: ")),
        input("Destination: "),
        delivery_address(
            input("City: "),
            input("Street: "),
            int(input("Building number: "))
        ),
        float(input("Extra fee: "))
    )

    print("\nInternational shipment:")

    s3 = InternationalShipment(
        input("Tracking code: "),
        input("Description: "),
        float(input("Weight: ")),
        float(input("Delivery fee: ")),
        input("Destination: "),
        delivery_address(
            input("City: "),
            input("Street: "),
            int(input("Building number: "))
        ),
        input("Destination country: "),
        float(input("Customs fee: "))
    )

    #add shipments
    for s in (s1, s2, s3):
        if center.add_shipment(s):
            print("\nShipment added successfully.")
        else:
            print("Delivery center is full.")

    #print all shipments
    center.print_all_shipments()

    #search shipment
    search_code = input("\nEnter a tracking code to search: ")

    found = center.search_shipment(search_code)

    if found is not None:
        print("\nShipment found:")
        found.PrintShipment()
    else:
        print("Shipment not found.")

    #remove shipment
    remove_code = input("\nEnter a tracking code to remove: ")

    if center.remove_shipment(remove_code):
        print("Shipment removed")
    else:
        print("Shipment not found")

    #print remaining shipments
    center.print_all_shipments()

    #delivery address copy:
    print("\nAddress copy demonstration:")

    address1 = delivery_address("Berlin", "Orland Street", 3)
    address2 = copy.copy(address1)

    address2.street = "Sonne Street"

    print("Original Address:", address1.get_full_address())
    print("Copied Address  :", address2.get_full_address())

main()