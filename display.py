def display_menu():
    """Display the main menu"""
    print("\n" + "="*50)
    print("          TICKET MANAGEMENT SYSTEM")
    print("="*50)
    print("1. Create New Ticket")
    print("2. View All Tickets")
    print("3. Exit")
    print("="*50)

def display_tickets(tickets):
    """Display all tickets"""
    print("\n" + "="*50)
    print("          ALL TICKETS")
    print("="*50)
    
    if not tickets:
        print("No tickets available.")
    else:
        for i, ticket in enumerate(tickets, 1):
            print(f"\nTicket #{i}")
            ticket.display()
    
    print("="*50)