# Client and Product Registration System (Python)

This project is a simple console-based system developed for learning purposes.
It allows the user to register clients and products, store them in memory,
and display the registered data through a menu-driven interface.

## 📌 Project Description

The application provides a text menu where the user can:
- Register new clients
- View registered clients
- Register new products
- View registered products

All data is stored temporarily in lists while the program is running.
No external database or files are used.

## 🛠 Technologies Used

- Python 3
- Standard input/output (console)

## ⚙️ How the System Works

1. The program displays a menu with available options.
2. The user selects an option by typing a number.
3. Based on the selection, the system:
   - Registers a client
   - Lists registered clients
   - Registers a product
   - Lists registered products
4. The user can choose to continue or exit the program.

## 📂 Data Structures

- Clients are stored in a list of dictionaries:
  - Name
  - Date of birth
  - City
  - CPF (Brazilian ID)

- Products are stored in a list of dictionaries:
  - Name
  - Value
  - Quantity

 ## 📚 Academic Context

This project was developed as a study exercise to practice:
- Functions
- Lists and dictionaries
- Conditional statements
- User input handling

It represents an early-stage programming project created before or during
the beginning of college.

## ⚠️ Limitations

- Data is not persistent (lost when the program ends).
- No input validation is implemented.
- The system supports only basic functionality.

## 🚀 Possible Improvements

- Add file or database storage
- Implement input validation
- Improve the user interface
- Use classes instead of dictionaries

## 📄 License

This project is intended for educational purposes only.
