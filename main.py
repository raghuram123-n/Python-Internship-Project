import csv
import os

file_name = "tickets.csv"

fields = [
    "ticket_id",
    "customer_id",
    "customer_name",
    "category",
    "description",
    "date_received",
    "priority",
    "status",
    "resolution_note"
]
if not os.path.exists(file_name):
    with open(file_name, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(fields)

print("Ticket register initialized successfully!")

def generate_ticket_id():
    highest_id=0
    with open("tickets.csv", "r") as file:
        reader=csv.DictReader(file)
        for row in reader:
            ticket_id = row["ticket_id"]
            id_num = int(ticket_id[3:])
            if id_num > highest_id:
                highest_id = id_num
    new_id = highest_id + 1
    return "TKT"+str(new_id).zfill(3)       


def create_ticket():
    customer_id=input("Enter customer ID: ")
    customer_name=input("Enter customer name: ")
    category=input("Enter issue category: ")
    description=input("Enter issue description: ")
    date_received=input("Enter date received (YYYY-MM-DD): ")
    priorities=["Low","Medium","High"]
    while True:
        priority=input("Enter priority (Low/Medium/High): ")
        if priority in priorities:
            break
        else:
            print("Invalid priority. Please enter Low, Medium, or High.")

    print("\nTicket information collected successfully!")

    ticket={
        "ticket_id":generate_ticket_id(),
        "customer_id":customer_id,
        "customer_name":customer_name,
        "category":category,
        "description":description,
        "date_received":date_received,
        "priority":priority,
        "status":"Open",
        "resolution_note":""
    }
    print("\nTicket created successfully!")
    with open("tickets.csv","a",newline="") as file:
        writer=csv.DictWriter(file,fieldnames=fields)
        writer.writerow(ticket)
    print("\nTicket saved successfully")    

def view_tickets():
    with open("tickets.csv","r") as file:
        reader=csv.DictReader(file)

        for row in reader:
            print("\nTicket ID:",row["ticket_id"])
            print("Customer:",row["customer_name"])
            print("Category:",row["category"])
            print("Priority:",row["priority"])
            print("Status:",row["status"])
            print("-"*30)

def view_ticket_details():
    search_id=input("Enter ticket ID to view details: ").upper()
    found=False
    with open("tickets.csv","r") as file:
        reader=csv.DictReader(file)
        for row in reader:
            if row["ticket_id"]==search_id:
                found=True
                print("\n-------TICKET DETAILS-------")
                for key,value in row.items():
                    print(f"{key}: {value}")
                print("----------------------------")
                break
    if not found:
        print("Ticket not found.")

def search_tickets():

    print("\n===== SEARCH TICKETS =====")
    print("1. Search by Ticket ID")
    print("2. Search by Customer ID")
    print("3. Search by Status")
    print("4. Search by Priority")

    choice = input("Enter your choice: ")

    search_value = input("Enter search value: ").strip()

    found = False

    with open("tickets.csv", "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            if choice == "1" and row["ticket_id"].lower() == search_value.lower():
                found = True

            elif choice == "2" and row["customer_id"].lower() == search_value.lower():
                found = True

            elif choice == "3" and row["status"].lower() == search_value.lower():
                found = True

            elif choice == "4" and row["priority"].lower() == search_value.lower():
                found = True

            else:
                continue

            print("\nTicket ID :", row["ticket_id"])
            print("Customer  :", row["customer_name"])
            print("Category  :", row["category"])
            print("Priority  :", row["priority"])
            print("Status    :", row["status"])
            print("-" * 40)

    if not found:
        print("No matching tickets found!")

def update_ticket_status():
    ticket_id=input("Enter ticket ID:").upper()
    tickets=[]
    found=False

    with open("tickets.csv","r") as file:
        reader=csv.DictReader(file)
        for row in reader:
            if row["ticket_id"]==ticket_id:
                found=True
                print("\nCurrent Status:",row["status"])
            tickets.append(row)

    if not found:
        print("Ticket not found.")
        return
    statuses=["Open","In Progress","Resolved","Pending"]

    while True:
        new_status=input("Enter new status (Open/In Progress/Resolved/Pending): ")
        if new_status in statuses:
            break
        else:
            print("Invalid status. Please enter a valid status.")
    resolution_note=""
    if new_status=="Resolved":
        while True:
            resolution_note=input("Enter resolution note:").strip()
            if resolution_note:
                break
            else:
                print("Resolution note cannot be empty. Please enter a valid note.")

    for ticket in tickets:
        if ticket["ticket_id"]==ticket_id:
            ticket["status"]=new_status
            if new_status=="Resolved":
                ticket["resolution_note"]=resolution_note
    with open("tickets.csv","w",newline="") as file:
        writer=csv.DictWriter(file,fieldnames=fields)
        writer.writeheader()
        writer.writerows(tickets)
    print("Ticket status updated successfully!")

def count_open():
    count=0
    with open("tickets.csv","r") as file:
        reader=csv.DictReader(file)
        for row in reader:
            if row["status"]=="Open":
                count+=1
    print(f"Total Open Tickets: {count}")
def count_priority_wise():
    low=0
    medium=0
    high=0
    with open("tickets.csv","r") as file:
        reader=csv.DictReader(file)
        for row in reader:
            if row["status"]=="Resolved":
                continue
            if row["priority"]=="Low":
                low+=1
            elif row["priority"]=="Medium":
                medium+=1
            elif row["priority"]=="High":
                high+=1   
    print(f"Low Priority: {low}")
    print(f"Medium Priority: {medium}")
    print(f"High Priority: {high}")
def count_resolved():
    count=0
    with open("tickets.csv","r") as file:
        reader=csv.DictReader(file)
        for row in reader:
            if row["status"]=="Resolved":
                count+=1
                print("\nTicket ID:", row["ticket_id"])
                print("Customer:", row["customer_name"])
                print("Category:", row["category"])
                print("Resolution Note:", row["resolution_note"])
                print("-" * 40)
    print(f"Total Resolved Tickets: {count}")
def daily_status_report():

    search_date = input("Enter Date (YYYY-MM-DD): ")

    open_count = 0
    progress_count = 0
    pending_count = 0
    resolved_count = 0

    with open("tickets.csv", "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            if row["date_received"] == search_date:

                if row["status"] == "Open":
                    open_count += 1

                elif row["status"] == "In Progress":
                    progress_count += 1

                elif row["status"] == "Pending":
                    pending_count += 1

                elif row["status"] == "Resolved":
                    resolved_count += 1

    total = open_count + progress_count + pending_count + resolved_count

    print("\n===== DAILY STATUS REPORT =====")
    print("Date       :", search_date)
    print("Open       :", open_count)
    print("In Progress:", progress_count)
    print("Pending    :", pending_count)
    print("Resolved   :", resolved_count)
    print("Total      :", total)    
while True:

    print("\n===== CUSTOMER SUPPORT TICKET SYSTEM =====")

    print("1. Create Ticket")
    print("2. View All Tickets")
    print("3. View Ticket Details")
    print("4. Search Tickets")
    print("5. Update Ticket Status")
    print("6. Count Open Tickets")
    print("7. Priority-wise Backlog")
    print("8. Resolved Ticket Summary")
    print("9. Daily Status Report")
    print("10. Exit")

    choice = input("\nEnter your choice: ")
    if choice == "1":
        create_ticket()
    elif choice == "2":
        view_tickets()
    elif choice == "3":
        view_ticket_details()
    elif choice == "4":
        search_tickets()
    elif choice == "5":
        update_ticket_status()
    elif choice == "6":
        count_open()
    elif choice == "7":
        count_priority_wise()
    elif choice == "8":
        count_resolved()
    elif choice == "9":
        daily_status_report()
    elif choice == "10":
        print("Exiting..!")
        break          
    else:
        print("Invalid choice. Please try again.")                          