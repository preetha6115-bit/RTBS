class TicketBooking:
    def _init_(self, train_no, passenger_name, seats):
        self.train_no = train_no
        self.passenger_name = passenger_name
        self.seats = seats

    def book_ticket(self):
        if self.seats > 0:
            print(f"Ticket booked successfully for {self.passenger_name}")
            self.seats -= 1
        else:
            print("No seats available")

    def cancel_ticket(self):
        print(f"Ticket cancelled for {self.passenger_name}")
        self.seats += 1


# Main program
booking = TicketBooking(12627, "Ravi", 5)
booking.book_ticket()
booking.cancel_ticket()