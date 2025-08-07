# Define the main ContactBook class
class ContactBook:
    def __init__(self):
        # Initialize empty dictionary to store contacts
        self.contacts = {}  
    
    def add_contact(self):
        # Prompt user for contact details
        print("\nAdd New Contact")
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        email = input("Enter email address: ")
        address = input("Enter address: ")
        
        # Store details in dictionary with name as key
        self.contacts[name] = {
            'phone': phone,
            'email': email,
            'address': address
        }
        print(f"\nContact '{name}' added successfully!")
    
    def view_contacts(self):
        # Display all contacts or empty message
        print("\nAll Contacts")
        if not self.contacts:
            print("No contacts found.")
            return
        
        # Loop through contacts and print each one
        for name, info in self.contacts.items():
            print(f"\nName: {name}")
            print(f"Phone: {info['phone']}")
            print(f"Email: {info['email']}")
            print(f"Address: {info['address']}")
    
    def search_contact(self):
        # Search for specific contact by name
        print("\nSearch Contact")
        name = input("Enter name to search: ")
        
        # Check if contact exists and show details
        if name in self.contacts:
            info = self.contacts[name]
            print(f"\nName: {name}")
            print(f"Phone: {info['phone']}")
            print(f"Email: {info['email']}")
            print(f"Address: {info['address']}")
        else:
            print(f"\nContact '{name}' not found.")
    
    def update_contact(self):
        # Update existing contact information
        print("\nUpdate Contact")
        name = input("Enter name of contact to update: ")
        
        if name in self.contacts:
            # Show current info
            info = self.contacts[name]
            print(f"\nName: {name}")
            print(f"1. Phone: {info['phone']}")
            print(f"2. Email: {info['email']}")
            print(f"3. Address: {info['address']}")
            
            # Let user choose what to update
            choice = input("\nEnter field number to update (1-3) or 'all' to update all: ")
            
            # Update selected fields
            if choice == '1':
                info['phone'] = input("Enter new phone number: ")
            elif choice == '2':
                info['email'] = input("Enter new email address: ")
            elif choice == '3':
                info['address'] = input("Enter new address: ")
            elif choice.lower() == 'all':
                info['phone'] = input("Enter new phone number: ")
                info['email'] = input("Enter new email address: ")
                info['address'] = input("Enter new address: ")
            else:
                print("Invalid choice. No changes made.")
                return
            
            # Save updated contact
            self.contacts[name] = info
            print(f"\nContact '{name}' updated successfully!")
        else:
            print(f"\nContact '{name}' not found.")
    
    def delete_contact(self):
        # Delete a contact from the book
        print("\nDelete Contact")
        name = input("Enter name of contact to delete: ")
        
        # Remove contact if exists
        if name in self.contacts:
            del self.contacts[name]
            print(f"\nContact '{name}' deleted successfully!")
        else:
            print(f"\nContact '{name}' not found.")

# Main program function
def main():
    # Create contact book instance
    contact_book = ContactBook()
    
    # Main program loop
    while True:
        # Display menu options
        print("\nContact Book Menu")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        
        # Get user choice
        choice = input("\nEnter your choice (1-6): ")
        
        # Handle user selection
        if choice == '1':
            contact_book.add_contact()
        elif choice == '2':
            contact_book.view_contacts()
        elif choice == '3':
            contact_book.search_contact()
        elif choice == '4':
            contact_book.update_contact()
        elif choice == '5':
            contact_book.delete_contact()
        elif choice == '6':
            print("\nExiting Contact Book. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please try again.")

# Start program when run directly
if __name__ == "__main__":
    main()