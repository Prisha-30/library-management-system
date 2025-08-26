import mysql.connector as sqltor
mydb=sqltor.connect(host='localhost',user='root',passwd='prishamonika')
c=mydb.cursor()
# DATABASE CREATION
c.execute("create database if not exists library_1")
c.execute("use library_1")
c.execute("create table if not exists available_books(id int, name varchar(30),subject varchar(25),quantity int)")
c.execute("create table if not exists issued(id int,name varchar(30),subject varchar(25),s_name varchar(25))")
c.execute("create table if not exists login(user varchar(25),password varchar(25))")
mydb.commit()
flag=0
c.execute("select * from login")
for i in c:
    flag=1
if flag==0:
    c.execute("insert into login values('user','prisha')")
    mydb.commit()
#MAIN WORKING
while True:
    print("""
1.Login
2.Exit
""")
    ch=int(input("enter your choice="))
    if ch==1:
        p=input('enter password=')
        c.execute("select * from login")
        for i in c:
            t_user,t_pas=i
        if p==t_pas:
            print("login successfull")
            loop1='n'
            while loop1=='n':
                print("1.Add New Books \n 2. Remove Book \n 3. Issue Book To Student \n 4. return book \n 5. View Available books \n 6.View issued books \n 7. logout ")
                ch=int(input('enter choice='))
                if ch==1:
                    loop2='y'
                    while loop2=='y':
                        print('fill all details')
                        idd=int(input('enter id of book='))
                        n=input('enter book name=')
                        s=input('enter subject=')
                        q=int(input('enter quantity'))
                        c.execute("INSERT INTO available_books(id,name,subject,quantity) VALUES ({}, '{}', '{}', {})".format(idd, n, s, q))
                        mydb.commit()
                        print('data inserted')
                        loop2=input("do u want to add another book?(y/n)").lower()
                    loop1=input("do u want to log out?(y/n)").lower()    
                elif ch==2:
                    idd=int(input('enter id of book to remove='))
                    c.execute("select * from available_books")
                    flag=0
                    for i in c:
                        t_id ,t_name,t_subject,t_quan=i
                        if t_id==idd:
                            flag=1
                    if flag==1:
                        c.execute("DELETE FROM available_books WHERE id = {}".format(idd))
                        mydb.commit()
                        print('deleted')
                    else:
                        print("wrong input")    
                elif ch==3:
                    loop2 = 'y'
                    while loop2 == 'y':
                        idd = int(input("Enter id: "))
                        s_name = input('Enter student name: ')
                        s_class = input('Enter student class: ')
                        c.execute("SELECT * FROM available_books WHERE id = {}".format(idd))
                        for i in c:
                            t_id, t_name, t_subject, t_quan = i
                            flag = 1
                            q = t_quan - 1
                            if flag == 1:
                                if t_quan >= 1:
                                    c.execute("INSERT INTO issued (id, name, subject, s_name) VALUES (%s, %s, %s, %s)", (idd, t_name, t_subject, s_name))
                                    c.execute("UPDATE available_books SET quantity = %s WHERE id = %s", (q, idd))
                                    mydb.commit()
                                    print("Issued")
                                    loop2 = input("Do you want to issue more books? (y/n): ").lower()
                            else:
                                print("Book not available")
                    else:
                        print('invalid')
                        
                    loop1 = input("Do you want to log out? (y/n): ").lower()

                elif ch == 4:
                    loop2 = 'y'
                    while loop2 == 'y':
                        idd = int(input("Enter book ID: "))
                        s_name = input("Enter student name: ")
                        s_class = input("Enter class: ")

                        c.execute("SELECT * FROM issued WHERE id = %s AND s_name = %s", (idd, s_name))
                        issued_books = c.fetchall()
                        if issued_books:
                            flag = 1
                        else:
                            flag = 0

                        if flag == 1:
                            c.execute("SELECT * FROM available_books WHERE id = %s", (idd,))
                            book = c.fetchone()
                            if book:
                                t_id, t_name, t_subject, t_quan = book
                                q = t_quan + 1

                                c.execute("DELETE FROM issued WHERE id = %s AND s_name = %s ", (idd, s_name))
                                c.execute("UPDATE available_books SET quantity = %s WHERE id = %s", (q, idd))
                                mydb.commit()
                                print("Book returned successfully.")
                            else:
                                print("Error: Book not found in available books.")
                        else:
                            print("No matching issued book found.")

                        loop2 = input("Do you want to return another book? (y/n): ").lower()
                    loop1 = input("Do you want to log out? (y/n): ").lower()
                    
                elif ch == 5:
                    c.execute("SELECT * FROM available_books")
                    print("ID|NAME|SUBJECT|S_CLASS")
                    for i in c:
                        print(i)

                elif ch == 6:
                    c.execute("SELECT * FROM issued")
                    print("ID|NAME|SUBJECT|S_NAME")
                    for i in c:
                        print(i)

                elif ch==7:
                    break

                else:
                    print('wrong choice')
        else:
            print('wrong passwd=')
    elif ch==2:
        break 
