# Finance Data Processing and Access Control Backend

## Overview

This project is a backend system for a finance dashboard that manages users, financial records, and summary analytics. It demonstrates API design, role-based access control, and data processing using Flask and SQLite.

## Tech Stack

* Python
* Flask
* SQLite

## Features

### 1. User and Role Management

* Create users with roles: Viewer, Analyst, Admin
* View all users
* Each user has a status (active/inactive)

### 2. Financial Records Management

* Add financial records (Admin only)
* View all records
* Filter records by type (income/expense)

### 3. Dashboard Summary

* Total income
* Total expenses
* Net balance

### 4. Access Control

* Role-based access implemented using request headers
* Only Admin can add records

### 5. Validation and Error Handling

* Input validation for required fields
* Proper error messages and status codes

### 6. Data Persistence

* SQLite database used
* Tables: users, records

## API Endpoints

### Users

* POST /users → Create user
* GET /users → Get all users

### Records

* POST /records → Add record (Admin only)
* GET /records → Get all records
* GET /records?type=income → Filter records

### Summary

* GET /summary → Get financial summary

## Assumptions

* Role is passed through request headers
* No authentication system implemented (mock access control)
* SQLite used for simplicity

## How to Run

1. Install Flask:
   pip install flask

2. Run the app:
   python app.py

3. Open in browser:
   http://127.0.0.1:5000/

## Conclusion

This project demonstrates backend development concepts including API design, database management, role-based access control, and data processing in a clean and structured way.
