CREATE DATABASE book_db;
use book_db;

CREATE Table books(
    book_id int PRIMARY KEY,
    title VARCHAR(150),
    author VARCHAR(100),
    category VARCHAR(50),
    price DECIMAL(10, 2),
    stock INT
)