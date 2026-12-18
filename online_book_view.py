from mysql import connector

class OnlineBookManagment:
    def __init__(self):
        self.connection = connector.connect(
            user="sharath",
            password="mysql",
            db="book_db",
            host="localhost"
        )
        try:
            self.cursor = self.connection.cursor()
        except Exception as e:
            print(e)

        self.table = "books"

        print("Database connection successful.")

    def save(self):
        self.connection.commit()

    def add_book(self, **kwargs):
        query = f"""
            INSERT INTO {self.table} 
                (book_id, title, author, category, price, stock)
                VALUES (%s, %s, %s, %s, %s, %s)
        """
        values = [ v for v in kwargs.values() ]
        try:
            self.cursor.execute(query, values)
            self.save()
            print("Book added successfully.")
        except Exception as e:
            print("Error:", e)

    def get_one_book(self, book_id):
        if book_id < 0:
            print("Error: invalid book id.")
            return

        query = f"""
            SELECT * FROM {self.table} WHERE book_id = %s
        """
        try:
            self.cursor.execute(query, (book_id,))
            book = self.cursor.fetchone()
            if not book:
                raise ValueError("No such book exist.")
            print(book)
        except Exception as e:
            print("Error:", e)

    def get_books(self):
        query = f"""
            SELECT * FROM {self.table}
        """
        try:
            self.cursor.execute(query)
            print("Books:")
            books = self.cursor.fetchall()
            if not books:
                raise ValueError("Books does not exist.")
            for i in books:
                print(i)
        except Exception as e:
            print(e)

    def update_book(self, book_id, **kwargs):
        if book_id < 0:
            print("Error: invalid book id.")
            return

        query = f"UPDATE {self.table} SET "
        values = ""
        for k, v in kwargs.items():
            values += f"{k} = '{v}', "
        values = values.rstrip(", ")
        query = query + values + " WHERE book_id = %s"
        try:
            self.cursor.execute(query, (book_id,))
            self.save()
            print("Book updated successfully.")
        except Exception as e:
            print("Error:", e)

    def delete_book(self, book_id):
        if book_id < 0:
            print("Error: invalid book id.")
            return

        q = f"SELECT * from {self.table} WHERE book_id = {book_id}"
        try:
            self.cursor.execute(q)
            if not self.cursor.fetchone():
                raise ValueError("No such record exist.")
        except Exception as e:
            print("Error:", e)

        query = f"""
            DELETE FROM {self.table} WHERE book_id = %s
        """
        try:
            self.cursor.execute(query)
            print(f"Book with id `{book_id}` deleted successfully.")
        except Exception as e:
            print(e)

    def execute(self, query):
        if not query:
            print("Error: invalid query.")
            return
        try:
            self.cursor.execute(query)
            print(self.cursor.fetchall())
        except Exception as e:
            print("Error", e)

    def close(self):
        self.connection.close()

online_book_managment = OnlineBookManagment()
while True:
    print("Welcome to Online Book Managment")
    print("1. Add new book")
    print("2. Show books")
    print("3. Search book")
    print("4. Update books")
    print("5. Delete books")
    print("6. Show book below 500")
    print("7. Count books in each category")
    print("8. Display the second highest distinct book price")
    print("9. Exit")
    choice = 0
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Error: enter proper choice!")

    if choice == 1:
        print("Add book:")
        try:
            book_id = int(input("Enter book id: "))
            title = input("Enter book title: ")
            author = input("Enter author: ")
            category = input("Enter book category: ")
            price = float(input("Enter book price: "))
            stock = int(input("Enter book stock: "))

            online_book_managment.add_book(
                book_id=book_id,
                title=title,
                author=author,
                category=category,
                price=price,
                stock=stock
            )
        except Exception as e:
            print("Error:", e)
    elif choice == 2:
        print("Showing books:")
        try:
            online_book_managment.get_books()
        except Exception as e:
            print("Error:", e)
    elif choice == 3:
        print("Search book:")
        try:
            book_id = int(input("Enter book id: "))
            online_book_managment.get_one_book(book_id=book_id)
        except Exception as e:
            print("Error:", e)
    elif choice == 4:
        print("Update book:")
        try:
            book_id = int(input("Enter book id: "))
            title = input("Enter book title: ")
            author = input("Enter author: ")
            category = input("Enter book category: ")
            price = float(input("Enter book price: "))
            stock = int(input("Enter book stock: "))

            online_book_managment.update_book(
                book_id=book_id,
                title=title,
                author=author,
                category=category,
                price=price,
                stock=stock
            )
        except Exception as e:
            print("Error:", e)
    elif choice == 5:
        print("Delete book:")
        try:
            book_id = int(input("Enter book id: "))
            online_book_managment.delete_book(book_id=book_id)
        except Exception as e:
            print("Error:", e)
    elif choice == 6:
        print("Display book below 500")
        online_book_managment.execute("SELECT * from books where price < 500")
    elif choice == 7:
        print("Count number of books in each category")
        online_book_managment.execute("SELECT count(*) form books group by category")
    elif choice == 8:
        print("Second highest distinct book price")
        # online_book_managment.execute("SELECT ")
    elif choice == 9:
        print("Thank you for using book managment system.")
        online_book_managment.close()
        print("Exiting...")
    else:
        print("Invalid choice!")