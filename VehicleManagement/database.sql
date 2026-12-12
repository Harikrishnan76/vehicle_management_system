CREATE DATABASE VehicleRentalDB;

USE VehicleRentalDB;

CREATE TABLE vehicle_categories
(
    category_id INT PRIMARY KEY,
    category_name VARCHAR(50) NOT NULL,
    daily_rental_rate DECIMAL(10,2) NOT NULL,

    CHECK (daily_rental_rate > 0)
);

CREATE TABLE vehicles
(
    vehicle_id INT PRIMARY KEY,
    registration_number VARCHAR(20) UNIQUE NOT NULL,
    model VARCHAR(50) NOT NULL,
    category_id INT NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'AVAILABLE',

    FOREIGN KEY (category_id)
        REFERENCES vehicle_categories(category_id),

    CHECK (status IN ('AVAILABLE', 'RENTED'))
);

CREATE TABLE customers
(
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    phone_number VARCHAR(15) NOT NULL,
    driving_license_number VARCHAR(30) UNIQUE NOT NULL
);

CREATE TABLE rental_bookings
(
    rental_id INT PRIMARY KEY,
    customer_id INT NOT NULL,
    vehicle_id INT NOT NULL,
    start_date DATE NOT NULL,
    expected_return_date DATE NOT NULL,
    actual_return_date DATE,
    daily_rental_rate DECIMAL(10,2) NOT NULL,
    total_amount DECIMAL(10,2),
    status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE',

    FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id),

    FOREIGN KEY (vehicle_id)
        REFERENCES vehicles(vehicle_id),

    CHECK (expected_return_date >= start_date),

    CHECK (actual_return_date IS NULL
           OR actual_return_date >= start_date),

    CHECK (daily_rental_rate > 0),

    CHECK (total_amount IS NULL OR total_amount >= 0),

    CHECK (status IN ('ACTIVE', 'COMPLETED'))
);


INSERT INTO vehicle_categories
(category_id, category_name, daily_rental_rate)
VALUES
(1, 'Hatchback', 1000.00),
(2, 'Sedan', 1500.00),
(3, 'SUV', 2500.00),
(4, 'Bike', 500.00);

INSERT INTO vehicles
(vehicle_id, registration_number, model, category_id, status)
VALUES
(101, 'TN01AB1234', 'Swift', 1, 'AVAILABLE'),
(102, 'TN02CD5678', 'Innova', 3, 'AVAILABLE'),
(103, 'TN03EF9012', 'Honda City', 2, 'AVAILABLE'),
(104, 'TN04GH3456', 'Royal Enfield', 4, 'AVAILABLE'),
(105, 'TN05IJ7890', 'Fortuner', 3, 'AVAILABLE');

INSERT INTO customers
(customer_id, customer_name, phone_number, driving_license_number)
VALUES
(201, 'Arun', '9876543210', 'DL1001'),
(202, 'Kumar', '9876543211', 'DL1002'),
(203, 'Priya', '9876543212', 'DL1003');

SELECT * FROM vehicle_categories;

SELECT * FROM vehicles;

SELECT * FROM customers;

SELECT * FROM rental_bookings;