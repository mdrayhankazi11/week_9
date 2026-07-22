class Ticket:
    def __init__(self, title, description, priority):
        self.title = title
        self.description = description
        self.priority = priority
        self.assigned_to = self.assign_person()
    
    def assign_person(self):
        """Assign person based on priority level"""
        if self.priority == "High":
            return "Ahmad"
        elif self.priority == "Medium":
            return "Siti"
        elif self.priority == "Low":
            return "Ali"
        else:
            return "Unassigned"
    
    def display(self):
        """Display ticket information"""
        print(f"Title: {self.title}")
        print(f"Description: {self.description}")
        print(f"Priority: {self.priority}")
        print(f"Assigned to: {self.assigned_to}")
        print("-" * 30)