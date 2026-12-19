import os
import mysql.connector
import streamlit as st

# Establish database connection using environment variables
mydb = mysql.connector.connect(
    host=os.getenv("MYSQL_HOST", "localhost"),
    user=os.getenv("MYSQL_USER", "root"),
    password=os.getenv("MYSQL_PASSWORD", ""),
    database=os.getenv("MYSQL_DATABASE", "schoolmanthan"),
)

mycursor = mydb.cursor()

st.success("Database connected successfully")

# Create table if it does not exist
mycursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100)
)
""")
mydb.commit()


def main():
    st.title("Schoolmanthan with MySQL")

    # Display options in sidebar
    option = st.sidebar.selectbox(
        "Select an option",
        ("Create", "Read", "Update", "Delete"),
    )

    # CREATE operation
    if option == "Create":
        st.subheader("Create a record")
        sname = st.text_input("Enter name")

        if st.button("Create"):
            if sname.strip() == "":
                st.error("Please enter a name")
            else:
                sql = "INSERT INTO users (name) VALUES (%s)"
                val = (sname.strip(),)
                mycursor.execute(sql, val)
                mydb.commit()
                st.success("Record added successfully")

    # READ operation
    elif option == "Read":
        st.subheader("Read records")
        mycursor.execute("SELECT * FROM users")
        result = mycursor.fetchall()

        if result:
            for row in result:
                st.write(row)
        else:
            st.warning("No records found")

    # UPDATE operation
    elif option == "Update":
        st.subheader("Update a record")
        user_id = st.number_input("Enter User ID to update", min_value=1, step=1)
        sname = st.text_input("Enter New name")

        if st.button("Update"):
            if sname.strip() == "":
                st.error("Please enter a new name")
            else:
                sql = "UPDATE users SET name=%s WHERE id=%s"
                val = (sname.strip(), int(user_id))
                mycursor.execute(sql, val)
                mydb.commit()

                if mycursor.rowcount > 0:
                    st.success("Record updated successfully")
                else:
                    st.warning("User ID not found")

    # DELETE operation
    elif option == "Delete":
        st.subheader("Delete a record")
        user_id = st.number_input("Enter User ID to delete", min_value=1, step=1)

        if st.button("Delete"):
            sql = "DELETE FROM users WHERE id=%s"
            val = (int(user_id),)
            mycursor.execute(sql, val)
            mydb.commit()

            if mycursor.rowcount > 0:
                st.success("Record deleted successfully")
            else:
                st.warning("User ID not found")


if __name__ == "__main__":
    main()
