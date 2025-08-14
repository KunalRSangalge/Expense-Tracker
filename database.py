import sqlite3

conn = sqlite3.connect('expenses.db')
c = conn.cursor()

c.execute('''
CREATE TABLE IF NOT EXISIS expenses(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,
    category TEXT NOT NULL,
    amount REAL NOT NULL,
    description TEXT          
)
''')

#INITIAL DATA
c.execute("INSERT INTO expenses (date, category, amount, description) VALUES ('2025-08-14', 'Food', 15.75, 'Lunch with colleagues')")
c.execute("INSERT INTO expenses (date, category, amount, description) VALUES ('2025-08-13', 'Transport', 22.50, 'Monthly bus pass')")
c.execute("INSERT INTO expenses (date, category, amount, description) VALUES ('2025-08-12', 'Bills', 120.00, 'Electricity bill')")

conn.commit()
conn.close()

print("database expenses.db created and initial data inserted.")