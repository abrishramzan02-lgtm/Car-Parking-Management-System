# 🚗 Car Parking Management System

A Python-based Car Parking Management System developed using Tkinter. This application helps manage parking slots, store vehicle details, and calculate parking fees according to engine capacity and parking hours.

## 📌 About the Project

The Car Parking Management System is a simple GUI-based application designed to make parking management easier. It provides 8 parking slots and allows users to park vehicles, remove vehicles, check slot availability, and calculate parking fees.

## ✨ Features

- Manage 8 parking slots.
- Enter vehicle plate number and owner name.
- Enter engine capacity (CC).
- Enter parking hours.
- Select a parking slot.
- Calculate estimated parking fees.
- Prevent duplicate vehicle numbers.
- Prevent parking in an occupied slot.
- Remove vehicles from parking slots.
- Display available and occupied slots using different colors.

## 🛠️ Technologies Used

- Python
- Tkinter
- Dictionaries
- Conditional Statements
- Functions

## 💰 Parking Fee Calculation

The parking fee depends on the vehicle's engine capacity.

| Engine Capacity | Rate Per Hour |
|---|---:|
| Up to 660 CC | Rs. 50 |
| Up to 1000 CC | Rs. 100 |
| Up to 1300 CC | Rs. 150 |
| Above 1300 CC | Rs. 200 |

**Formula:**

Total Parking Fee = Hourly Rate × Parking Hours

## 🖥️ Application Screenshots

### Screenshot 1
![Parking Screen 1](Car%20Parking-Ss1.png)

### Screenshot 2
![Parking Screen 2](Car%20Parking-Ss2.png)

### Screenshot 3
![Parking Screen 3](Car%20Parking-%20Ss3.png)

### Screenshot 4
![Parking Screen 4](Car%20Parking-Ss4.png)

### Screenshot 5
![Parking Screen 5](Car%20Parking-Ss5.png)

## 📂 Project Structure

```text
Car-Parking-Management-System/
│
├── car_parking.py
├── README.md
├── Car Parking-Ss1.png
├── Car Parking-Ss2.png
├── Car Parking- Ss3.png
├── Car Parking-Ss4.png
└── Car Parking-Ss5.png
```

## ⚙️ Requirements

- Python 3.x
- Tkinter

Tkinter is included with most standard Python installations.

## ▶️ How to Run

1. Download or clone this repository.
2. Open the project folder.
3. Run the following command:

```bash
python car_parking.py
```

## 📖 How to Use

1. Enter the vehicle plate number.
2. Enter the owner's name.
3. Enter the engine capacity.
4. Enter the parking hours.
5. Select an available parking slot.
6. Click the parking button to park the vehicle.
7. Use the remove option when the vehicle leaves.
8. The application displays available and occupied slots.

## 💾 Data Storage

The application uses a Python dictionary to store vehicle information while the program is running. The data is temporary and is not saved permanently after closing the application.

## 🚀 Future Improvements

- Add database connectivity.
- Save parking records permanently.
- Add daily and monthly parking reports.
- Improve the graphical user interface.
- Add an admin login system.

## 👩‍💻 Developer

**Name:** Abrish Ramzan  
**Registration Number:** 25108228  
**Program:** BS Artificial Intelligence  
**University:** SZABIST Islamabad

---

*This project was developed as part of academic coursework.*
