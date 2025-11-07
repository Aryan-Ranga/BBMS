from datetime import datetime, timedelta

class BloodBank:
    def __init__(self):
        self.blood_inventory = {}
        self.donor_id_counter = 1000
        self.donors = {}

    def add_blood_stock(self, name, contact, blood_type, units):
        donor_id = self.donor_id_counter
        self.donor_id_counter += 1
        self.donors[donor_id] = {
            'name': name,
            'blood_type': blood_type,
            'contact': contact
        }
        print(f"\nDonor registered successfully. Donor ID: {donor_id}")
        

        expiration_date = datetime.now() + timedelta(days=42)
        if blood_type in self.blood_inventory:
            self.blood_inventory[blood_type].append((units, expiration_date))
        else:
            self.blood_inventory[blood_type] = [(units, expiration_date)]
        print(f"\n{units} units of {blood_type} blood added successfully.")
        print(f"Expiration date: {expiration_date.strftime('%Y-%m-%d')}")

    def remove_blood_stock(self, blood_type, units):
        if blood_type in self.blood_inventory:
            self.blood_inventory[blood_type].sort(key=lambda x: x[1])
            total_removed = 0
            new_batches = []
            for stock_units, exp_date in self.blood_inventory[blood_type]:
                if total_removed < units:
                    if stock_units + total_removed <= units:
                        total_removed += stock_units
                    else:
                        remaining = stock_units - (units - total_removed)
                        new_batches.append((remaining, exp_date))
                        total_removed = units
                else:
                    new_batches.append((stock_units, exp_date))
            if total_removed == units:
                self.blood_inventory[blood_type] = new_batches
                print(f"{units} units of {blood_type} blood removed successfully.")
            else:
                print(f"Only {total_removed} units of {blood_type} blood were available and removed.")
                self.blood_inventory[blood_type] = new_batches
        else:
            print(f"No {blood_type} blood units in inventory.")

    def view_inventory(self):
        if not self.blood_inventory:
            print("Blood inventory is empty.")
            return
            
        date_str = input("Enter current date (DD-MM-YYYY): ")
        try:
            current_date = datetime.strptime(date_str,"%d-%m-%Y")
            print("\nBlood Inventory (showing only valid units):")
            
            for blood_type, batches in self.blood_inventory.items():
                valid_units = 0
                for units, exp_date in batches:
                    if exp_date > current_date:
                        valid_units += units
                if valid_units > 0:
                    print(f"\nBlood Type: {blood_type}")
                    print(f"Total Valid Units: {valid_units}")
                    print("Batch Details:")
                    for units, exp_date in batches:
                        if exp_date > current_date:
                            days_left = (exp_date - current_date).days
                            print(f"- {units} units, expires on {exp_date.strftime("%d-%m-%Y")} ({days_left} days left)")
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD format.")

    def view_donors(self):
        if not self.donors:
            print("No donors registered.")
        else:
            print("\nRegistered Donors:")
            for donor_id, info in self.donors.items():
                print(f"ID: {donor_id}, Name: {info['name']}, Blood Type: {info['blood_type']}, Contact: {info['contact']}")

def main():
    blood_bank = BloodBank()
    
    while True:
        print("\nBlood Bank Management System")
        print("1. Add Blood Stock")
        print("2. Remove Blood Stock")
        print("3. View Blood Inventory")
        print("4. View Donors")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == '1':
            print("\nDonor Registration Required:")
            name = input("Enter donor name: ")
            contact = input("Enter donor contact number: ")
            blood_type = input("Enter blood type: ")
            units = int(input("Enter units: "))
            blood_bank.add_blood_stock(name, contact, blood_type, units)
        
        elif choice == '2':
            blood_type = input("Enter blood type: ")
            units = int(input("Enter units: "))
            blood_bank.remove_blood_stock(blood_type, units)
        
        elif choice == '3':
            blood_bank.view_inventory()
        
        elif choice == '4':
            blood_bank.view_donors()
        
        elif choice == '5':
            print("Thank you for using Blood Bank Management System!")
            break
        
        else:
            print("Invalid choice. Please try again.")
main()