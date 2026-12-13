# Customer-support-ticket-management-system
A command-line Customer Support Ticket Management System built using
Python and CSV file handling. The application helps a support team
create, track, search, update, and review customer support tickets
without needing to manage records manually.

## Features

-   **Create tickets:** Capture customer ID, customer name, issue
    category, description, date received, and priority.
-   **Automatic ticket IDs:** Generate sequential IDs in the `TKT001`
    format based on the highest ID already stored.
-   **CSV storage:** Save ticket records in `tickets.csv`.
-   **View tickets:** Display all tickets or view the complete details
    of one ticket.
-   **Search tickets:** Search by ticket ID, customer ID, status, or
    priority.
-   **Update ticket status:** Set a ticket to `Open`, `In Progress`,
    `Pending`, or `Resolved`.
-   **Resolution notes:** Require a non-empty resolution note when
    marking a ticket as resolved.
-   **Reports:**
    -   Count open tickets.
    -   View the unresolved backlog grouped by priority.
    -   View resolved tickets and their resolution notes.
    -   Generate a status report for tickets received on a selected
        date.

## Technologies Used

-   Python 3
-   Python standard library: `csv` and `os`
-   CSV file storage

## Project Structure

``` text
Customer_Support_Ticket_System/
├── main.py
├── tickets.csv
└── README.md
```

`tickets.csv` is created automatically when the application starts if
the file does not already exist. If you want to use the supplied
30-record sample dataset, place it in the project folder and name it
`tickets.csv` before running the application.

## How to Run

1.  Install Python 3 if it is not already installed.

2.  Keep `main.py` and `tickets.csv` in the same project folder.

3.  Open a terminal in that folder.

4.  Run:

    ``` bash
    python main.py
    ```

5.  Select an option from the displayed menu and follow the prompts.

## Main Menu

1.  Create Ticket
2.  View All Tickets
3.  View Ticket Details
4.  Search Tickets
5.  Update Ticket Status
6.  Count Open Tickets
7.  Priority-wise Backlog
8.  Resolved Ticket Summary
9.  Daily Status Report
10. Exit

## CSV Fields

Each ticket is stored with the following fields:

  Field               Description
  ------------------- ---------------------------------------------------------
  `ticket_id`         Unique ticket identifier, such as `TKT001`
  `customer_id`       Customer identifier
  `customer_name`     Customer name
  `category`          Issue category
  `description`       Description of the reported issue
  `date_received`     Date the ticket was received (`YYYY-MM-DD`)
  `priority`          Ticket priority: High, Medium, or Low
  `status`            Current status: Open, In Progress, Pending, or Resolved
  `resolution_note`   Note describing how a resolved issue was handled

## Notes

-   The application stores data locally in a CSV file; it does not use a
    database.
-   Keep a backup of `tickets.csv` before replacing or manually editing
    it.
-   The daily status report groups tickets by their **date received**
    and shows their current status.
-   The included sample records are for demonstration and testing only.

## Future Enhancements

-   Stronger validation for dates and customer input.
-   A graphical user interface or web-based interface.
-   User roles for support agents and team leads.
-   Ticket assignment and timestamps for status changes.
-   Exportable summary reports.

## Author

Developed as a Python project to practise functions, loops, conditional
statements, lists, dictionaries, searching, validation, and CSV file
handling.
