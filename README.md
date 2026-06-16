# Expense Tracker CLI App

A simple yet practical **Expense Tracker Application** built with **Python** and **Pandas** to manage daily expenses directly from the terminal.

This project allows users to add items, track expenses, update existing costs, and save all data into a CSV file for persistent storage.

---

## 📌 Overview

Managing expenses is an important habit, and this project simulates a simple **command-line expense manager**.

Users can:

* View their expense list
* Add new expense items
* Update existing expenses
* Save data automatically into a CSV file

The project uses **Pandas DataFrame** to organize data and **CSV storage** to preserve information.

---

## 🚀 Features

✅ **View Expense List**
Display all saved items and expenses.

✅ **Add New Expenses**
Add multiple items with their costs.

✅ **Edit Existing Expenses**
Update the expense value of an existing item.

✅ **CSV File Saving**
Automatically saves data into:

```text
expenses.csv
```

✅ **Interactive CLI Menu**
Easy-to-use terminal interface.

---

## 🛠️ Technologies Used

* Python
* Pandas
* CSV File Handling

---

## ⚙️ How It Works

The program provides a simple menu-based interface:

```text
1. See List
2. Edit List
3. Exit
```

### Example Workflow

1. Add expense items

```text
Item: Food
Expense: 25
```

2. Add more items

```text
Item: Transport
Expense: 10
```

3. Edit an existing expense

```text
What do you edit?
Food

Type the new expenses:
15
```

4. Updated expense will be calculated automatically.

---

## ▶️ Installation & Run

### Clone the repository

```bash
git clone YOUR_REPOSITORY_LINK
```

### Install dependencies

```bash
pip install pandas
```

### Run the project

```bash
python expense_tracker.py
```

---

## 📂 Project Structure

```text
📦 Expense Tracker
 ┣ 📜 expense_tracker.py
 ┣ 📄 expenses.csv
 ┗ 📄 README.md
```

---

## 🎯 Learning Goals

This project was created to practice:

* Python fundamentals
* Loops and conditions
* Functions of Pandas
* DataFrame manipulation
* File handling
* CSV data storage
* List operations
* CRUD-like logic in terminal applications

---

## 🔮 Future Improvements

* GUI Version using Tkinter or PyQt
* Expense Categories
* Monthly Expense Analysis
* Charts & Visualizations
* Budget Limit Alerts
* Data Persistence on Startup
* Delete Item Feature

---

## 👩‍💻 Author

**Pari**
AI & Computer Vision Enthusiast | Python Developer

---

⭐ If you like this project, feel free to star the repository.
