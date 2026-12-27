# Car Parking Management System

A Python desktop application built with Tkinter to manage car parking slots and estimate parking fees.

## About the Project

The Car Parking Management System provides a simple graphical interface for recording parked vehicles, checking slot availability, removing vehicles, and estimating parking charges. It is designed as a beginner-friendly academic project using Python.

## Features

- Manage 8 parking slots.
- Enter vehicle plate number and owner name.
- Enter engine capacity (CC) and parking duration in hours.
- Automatically estimate parking fees.
- Show available slots in green and occupied slots in red.
- Park a vehicle in an available slot.
- Remove a vehicle from an occupied slot.
- Validate input and prevent duplicate vehicle plate numbers or occupied-slot selection.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Tkinter | Desktop graphical user interface |
| Dictionary | Temporary storage of parked-car details |
| Functions | Separate operations such as parking, removing, and fee calculation |
| If-else conditions | Fee selection and input validation |

## Parking Fee Calculation

The application uses sample rates based on engine capacity:

| Engine Capacity | Rate per Hour |
|---|---:|
| Up to 660 CC | Rs. 50 |
| 661–1000 CC | Rs. 100 |
| 1001–1300 CC | Rs. 150 |
| Above 1300 CC | Rs. 200 |

**Total Fee = Rate per Hour × Parking Hours**

These are sample rates used for this academic project.

## Project Structure

```text
Car-Parking-Management-System/
│
├── car_parking.py
├── README.md
└── screenshots/
```

Add your own application screenshots to the `screenshots` folder after running the program.

## Requirements

- Python 3
- Tkinter (normally included with standard Python installations on Windows)

## How to Run

1. Download or clone this repository.
2. Open the project folder in VS Code or a terminal.
3. Run:

```bash
python car_parking.py
```

## How to Use

1. Enter the vehicle plate number and owner name.
2. Enter engine capacity (CC) and parking hours.
3. Select a parking slot from 1 to 8, or click a slot button.
4. Click **PARK CAR** to save the vehicle in that slot.
5. Click an occupied slot and press **REMOVE CAR** to remove the vehicle.

## Data Storage Note

This version stores vehicle records temporarily in a Python dictionary while the application is running. The records are not saved permanently after the program is closed.

## Future Improvements

- Add permanent storage using a database or file.
- Add a parking history and daily income report.
- Add search functionality for vehicle plate numbers.
- Add an administrator login system.

## Developer

**Abrish Ramzan**  
Registration Number: **25108228**  
Program: **BS Artificial Intelligence**  
Institution: **SZABIST Islamabad**

---

*Car Parking Management System | Python Tkinter Academic Project*
