# Railway Ticket Booking System

class Train:
    def __init__(self, train_no, name, source, destination, seats):
        self.train_no = train_no
        self.name = name
        self.source = source
        self.destination = destination
        self.seats = seats

    def display_info(self):
        print(f"{self.train_no} - {self.name} | {self.source} → {self.destination} | Seats Available: {self.seats}")


class RailwaySystem:
    def __init__(self):
        self.trains = []
        self.bookings = {}

    def add_train(self, train):
        self.trains.append(train)

    def show_trains(self):
        print("\nAvailable Trains:")
        for train in self.trains:
            train.display_info()

    def book_ticket(self, train_no, passenger_name):
        for train in self.trains:
            if train.train_no == train_no:
                if train.seats > 0:
                    train.seats -= 1
                    self.bookings[passenger_name] = train_no
                    print(f"✅ Ticket booked for {passenger_name} on Train {train_no}")
                else:
                    print("❌ No seats available!")
                return
        print("❌ Train not found!")

    def cancel_ticket(self, passenger_name):
        if passenger_name in self.bookings:
            train_no = self.bookings[passenger_name]
            for train in self.trains:
                if train.train_no == train_no:
                    train.seats += 1
            del self.bookings[passenger_name]
            print(f"✅ Ticket cancelling for {passenger_name}")
        else:
            print("❌ No booking found for this passengers!")

    def show_bookings(self):
        print("\nCurrent Bookings:")
        if not self.bookings:
            print("No bookings yet.")
        else:
            for passenger, train_no in self.bookings.items():
                print(f"{passenger} → Train {train_no}")


# ---------------- MAIN PROGRAM ----------------
def main():
    system = RailwaySystem()

    # Add sample trains
    system.add_train(Train("101", "Chennai Express", "Chennai", "Bangalore", 5))
    system.add_train(Train("102", "Delhi Express", "Delhi", "Mumbai", 3))
    system.add_train(Train("103", "Shatabdi", "Kolkata", "Delhi", 2))

    while True:
        print("\n--- Railway Ticket Booking System ---")
        print("1. Show Trains")
        print("2. Book Ticket")
        print("3. Cancel Ticket")
        print("4. Show Bookings")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            system.show_trains()
        elif choice == "2":
            name = input("Enter passenger name: ")
            train_no = input("Enter train number: ")
            system.book_ticket(train_no, name)
        elif choice == "3":
            name = input("Enter passenger name to cancel: ")
            system.cancel_ticket(name)
        elif choice == "4":
            system.show_bookings()
        elif choice == "5":
            print("Thank you for using the Railway Ticket Booking System 🚆")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
    print("Remaining seats: {train.seats}")