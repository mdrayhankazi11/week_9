from ticket import Ticket
from display import display_menu, display_tickets

def main():
    tickets = []
    
    while True:
        display_menu()
        choice = input("Enter your choice: ")
        
        if choice == "1":
            # Create new ticket
            title = input("Enter ticket title: ")
            description = input("Enter ticket description: ")
            
            # Priority selection
            print("\nPriority Levels:")
            print("1. High")
            print("2. Medium")
            print("3. Low")
            priority_choice = input("Select priority (1-3): ")
            
            if priority_choice == "1":
                priority = "High"
            elif priority_choice == "2":
                priority = "Medium"
            elif priority_choice == "3":
                priority = "Low"
            else:
                print("Invalid choice! Setting to Medium.")
                priority = "Medium"
            
            ticket = Ticket(title, description, priority)
            tickets.append(ticket)
            print(f"\nTicket created successfully! Assigned to: {ticket.assigned_to}")
            
        elif choice == "2":
            # View all tickets
            if tickets:
                display_tickets(tickets)
            else:
                print("\nNo tickets available.")
                
        elif choice == "3":
            # Exit
            print("\nThank you for using the Ticket System!")
            break
            
        else:
            print("\nInvalid choice! Please try again.")
        
        print("\n" + "="*50)

if __name__ == "__main__":
    main()