import mysql.connector as ctr
import sys
import random
con=ctr.connect(host="localhost",user="root",passwd="1234",database="v_transport")
cur=con.cursor()

def ticket_booking():
    print("-"*127)
    cus_name=input("ENTER YOUR NAME:")
    mobile_no=input("INPUT ENTER THE MOBILE NO:")
    if mobile_no.isdigit() and len(mobile_no) == 10:
        mobile_no_af = int(mobile_no)  
        print("Mobile number accepted:", mobile_no_af)
    else:
        print("INVALID MOBILE NUMBER")
        sys.exit()
    
    cur.execute("select * from tickets")
    rec=cur.fetchall()
    print("-"*127)
    for i in rec:
        
       print("S NO:",i[0],"||"," TRIP DATE: ",i[1],"||"," FARE PRICE: ",i[2],"||","PICKUP AND DROP LOCATION: ",i[3],"||"," BUS_NO: ",i[4],"||"," AVAILABLE TICKETS: ",i[5],"||")
       print("-"*127)
    print("-"*127) 
    print("<< ENTER THE S.NO TO BOOK THE TRIP >>")
    print("-"*127)

     
    s_no_inp=int(input("ENTER THE S.NO OF THE REQUIRED TICKET:"))
    cur.execute(" select * from tickets where s_no =%s",(s_no_inp,))
    rec1=cur.fetchone()
    print("-"*127)
    print("<< THE SELECTED ONE IS >>")
    print("-"*127)
    print("S.NO:",rec1[0],"||","TRIP DATE:",rec1[1],"||","FARE PRICE:",rec1[2],"||","PICKUP AND DROP LOCATION:",rec1[3],"||","BUS_NO:",rec1[4],"||","AVAILABLE TICKETS:",rec1[5],"||")
    print("-"*127)
    tic_no_purchase=int(input("ENTER THE NUMBER OF TICKETS GOING TO BE PURCHASED:"))
    print("-"*127)
     
    if rec1[5]==0:
        print("NO TICKETS WHERE AVAILABLE")
        cus_menu()
        print("-"*127)
         
    elif rec1[5]<tic_no_purchase:
        print("-"*127)
        print("REQUIRED NUMBER OF TICKET IS HIGHER THAN THE AVAILABLE TICKET ! !")
        print("-"*127)
        cus_menu()
        
        
    else:
            pass
            
    pay_amt=int(rec1[2]*tic_no_purchase)
    print("<< AMOUNT TO BE PAID IN RUPEES IS",pay_amt,">>")
    print("-"*127)
    print("ENTER -->1 FOR PAY")
    print("ENTER -->2 FOR CANCEL")
    print("-"*127)
    OP=input("INPUT THE OPTION:")
    if OP=="1":
        print("-"*127)
        print("<< SUCCESSFULLY PAID >>")
        cur.execute("update tickets set available_tickets={} where s_no ={}".format(rec1[5]-tic_no_purchase,s_no_inp))
        con.commit()
        print("-"*127)
        Ticket_no=ticket_no_gen()
        details_after_booking=[Ticket_no,cus_name,tic_no_purchase,rec1[1],mobile_no_af]
        print("<< DETAILS AFTER BOOKING >>")
        print("TICKET NO:",Ticket_no)
        print("NAME:",cus_name)
        print("NUMBER OF TICKETS:",tic_no_purchase)
        print("TRIP DATE:",rec1[1])
        print("MOBILE NUMBER:",mobile_no_af)
        print("TRIP STARTS AT 6:30 AM , PASSENGERS ARE REQUESTED TO BE PRESENT BEFORE 30 MINUTES OF DISPATCH TIME")
        print("-"*127)
        customer_tickets_updation_in_rec(details_after_booking)
    elif OP=="2":
        print("CANCELLED")
        print("-"*127)
        cus_menu()
    else:
        print("INVALID OPTION !!")
        print("-"*127)
        cus_menu()        


def ticket_no_gen():
    
    tic_no="VC_"+str(random.randint(1,10000))
    final_ticket=ticket_repeat_chk(tic_no)
    if final_ticket==tic_no:
        return final_ticket
    

def ticket_repeat_chk(tic_no):
    cur.execute("select * from customer_tickets where ticket_no=%s",(tic_no,))
    rec2=cur.fetchone()
    if rec2 is None:
        return tic_no
    elif rec2[1]==tic_no:
        return ticket_no_gen()
        
def customer_tickets_updation_in_rec(l):
    ticket_no=l[0]
    name=l[1]
    no_tickets=l[2]
    trip_date=l[3]
    mobile_no=l[4]
    cur.execute("insert into customer_tickets (ticket_no,customer_name,no_tickets_purchased,trip_date,mobile_number)" "values ( %s,%s,%s,%s,%s)",(ticket_no, name, no_tickets, trip_date, mobile_no))
    con.commit()
    cus_menu()

def customer_tickets_chk_by_admin():
    cur.execute("select * from customer_tickets")
    rec3=cur.fetchall()
    for i in rec3:
        print("S.NO: ",i[0],"||"," TICKET NUMBER: ",i[1],"||"," CUSTOMER NAME: ",i[2],"||"," NUMBER OF TICKET PURCHASED: ",i[3],"||"," TRIP DATE: ",i[4],"||"," MOBILE NUMBER ",i[5],"||",)
        print("-"*127)
    admin_menu()
def feedback_customer():
    print("-"*127)
    name=input("ENTER YOUR NAME : ")
    fb_bk=input("ENTER THE FEED BACK: ")
    print("-"*127)
    cur.execute("insert into feedback_customer (name,feedback)" " values(%s,%s)",(name,fb_bk))
    con.commit()
    print("FEEDBACK SUBMITTED SUCCESSFULLY")
    print("-"*127)
    cus_menu()
    
def ticket_modify_admin():
    print("-"*127)
    S_no=int(input("ENTER THE S.NO TO BE UPDATED ( OR ) IF GOING TO ADD NEW ROUTE ENTER --> 0 (ZERO) : "))
    if S_no>6 or S_no<-1:
        print("ENTER THE VALID OPTION :")
        sys.exit()
    print("PRESS -->1 FOR CHANGE TRIP DATE:")
    print("PRESS -->2 FOR FARE PRICE")
    print("PRESS -->3 FOR PICKUP AND DROP LOCATION")
    print("PRESS -->4 FOR BUS NUMBER")
    print("PRESS -->5 FOR NUMBER OF TICKETS AVAILABLE")
    print("PRESS -->6 FOR ADD NEW BUS ROUTE/TRAVEL ROUTE")
    print("-"*127)
    
    O_P=input("ENTER THE OPTION :")
    if O_P=="1":
        print("-"*127)
        ch_date=input("ENTER THE DATE IN FORMAT YYYY-MM-DD FORMAT :")
        cur.execute("update tickets set trip_date =%s where s_no=%s",(ch_date,S_no))
        con.commit()
        print("<<TRIP DATE UPDATED SUCCESSFULLY >>")
        print("-"*127)
        admin_menu()
    elif O_P=="2":
        print("-"*127)
        ch_far_price=int(input("ENTER THE PRICE IN INTEGER FORM :"))
        cur.execute("update tickets set fare_price =%s where s_no=%s",(ch_far_price,S_no))
        con.commit()
        print("<<FARE PRICE UPDATED SUCCESSFULLY >>")
        print("-"*127)
        admin_menu()
    elif O_P=="3":
        print("-"*127)
        ch_loc=input("ENTER THE PICKUP TO DROP LOCATION :")
        cur.execute("update tickets set pick_up_and_drop_location =%s where s_no=%s",(ch_loc,S_no))
        con.commit()
        print("-"*127)
        admin_menu()
    elif O_P=="4":
        print("-"*127)
        ch_bus_no=input("ENTER THE BUS NUMBER (EG: TN-01 2456) :")
        cur.execute("update tickets set bus_no =%s where s_no=%s",(ch_bus_no,S_no))
        con.commit()
        print("<<BUS NUMBER UPDATED SUCCESSFULLY >>")
        print("-"*127)
        admin_menu()
        
    elif O_P=="5":
        print("-"*127)
        ch_available_ticket=int(input("ENTER THE AVAILABLE TICKET :"))
        cur.execute("update tickets set available_tickets =%s where s_no=%s",(ch_available_ticket,S_no))
        con.commit()
        print("<<NUMBER OF TICKETS AVAILABLE UPDATED SUCCESSFULLY >>")
        print("-"*127)
        admin_menu()

    elif O_P=="6":
        print("-"*127)
        trp_date=input("ENTER THE DATE IN FORMAT YYYY-MM-DD FORMAT :")
        price_=int(input("ENTER THE PRICE IN INTEGER FORM :"))
        loc=input("ENTER THE PICKUP TO DROP LOCATION :")
        bs_no=input("ENTER THE BUS NUMBER (EG: TN-01 2456) :")
        av_tic=int(input("ENTER THE AVAILABLE TICKET :"))
        cur.execute("insert into tickets (trip_date, fare_price, pick_up_and_drop_location, bus_no, available_tickets) " "VALUES (%s, %s, %s, %s, %s)",(trp_date, price_, loc, bs_no, av_tic))
        con.commit()
        print("<<NEW BUS ROUTE/TRAVEL ROUTE ADDED SUCCESSFULLY>>")
        print("-"*127)
        admin_menu()
    else:
        print("-"*127)
        print("INVALID OPTION ! !")
        print("-"*127)
        admin_menu()
def acc_login():
    print("-"*127)
    print("<< IN LOGIN PROCESS >>")
    name=input("ENTER THE NAME :")
    MB_NO=input("ENTER THE MOBILE NUMBER :")
    if MB_NO.isdigit() and len(MB_NO) == 10:
        MB_NO_af = int(MB_NO)  
        print("MOBILE NUMBER VALID:", MB_NO)
        print("-"*127)
    else:
        print("-"*127)
        print("INVALID MOBILE NUMBER")
        sys.exit()
    paswd=input("ENTER THE PASSWORD :")
    cur.execute("select * from customer_details where mobile_number=%s " ,(MB_NO_af,))
    rec4=cur.fetchone()
    if rec4 is None:
        print("-"*127)
        print("NO SUCH ACCOUNT , TRY CREATING ANOTHER ACCOUNT")
        print("-"*127)
        acc_register()
    elif rec4[2]==paswd:
        print("-"*127)
        print("<< ACCESS GRANTED >>")
        print("-"*127)
        cus_menu()
        
    elif rec4[2]!=paswd:
        print("-"*127)
        print("<< INVALID PASSWORD >>")
        print("-"*127)
        cus_menu()

    else:
        print("-"*127)
        print("OOPS SOMETHING WENT WRONG ! !")
        print("-"*127)
        cus_menu()
        
        
def acc_register():
    print("-"*127)
    print("<< IN THE PROCESS OF CREATING A NEW ACCOUNT >>")
    name=input("ENTER THE NAME :")
    MB_NO=input("ENTER THE MOBILE NUMBER :")
    if MB_NO.isdigit() and len(MB_NO) == 10:
        MB_NO_af = int(MB_NO)  
        print("MOBILE NUMBER VALID AND ACCEPTED:", MB_NO)
    else:
        print("INVALID MOBILE NUMBER")
        sys.exit()
    paswd=input("ENTER THE PASSWORD :")
    cur.execute("insert into customer_details (name, password, mobile_number) VALUES (%s, %s, %s)",(name,paswd, MB_NO_af,))
    con.commit()
    print("<< REGISTERED SUCCESSFULLY >>")
    print("-"*127)
    acc_login()

def feedback_chk_admin():
    print("-"*127)
    cur.execute("select * from feedback_customer")
    rec5=cur.fetchall()
    for i in rec5:
        print("NAME :",i[1],"FEED BACK :",i[2])
        print("-"*127)
    admin_menu()
def cus_menu():
    while True:
        print("-"*127)
        print("ENTER -->1 FOR TICKET BOOKING")
        print("ENTER -->2 TO GIVE FEEDBACK ")
        print("ENTER -->3 TO VIEW THE TICKET ")
        print("ENTER -->4 TO EXIT ")
        print("-"*127)
        
    
        O_p1=input("ENTER THE OPTION :")
        if O_p1=="1":
            print("-"*127)
            ticket_booking()
            
            
        

        elif O_p1=="2":
            print("-"*127)
            feedback_customer()
            
        

        elif O_p1=="3":
            print("-"*127)
            ticket_view_customer()
            
        
        elif O_p1=="4":
            print("-"*127)

            sys.exit()
            
        
        else:
            print("<< INVALID OPTION ! ! >>")
            print("-"*127)
            sys.exit()
    
def ticket_view_customer():
     print("-"*127)
     ticket_no=input("ENTER THE TICKET NO :")
     cur.execute("select * from customer_tickets where ticket_no=%s",(ticket_no,))
     rec6=cur.fetchone()
     if rec6 is None:
         print("<< NO TICKET IN THE GIVEN TICKET NUMBER >>")
         print("-"*127)
         cus_menu()
     else:
        print("TICKET NO :",rec6[1],"NAME :",rec6[2],"NUMBER OF TICKETS PURCHASED :",rec6[3],"TRIP DATE :",rec6[4],"MOBILE NUMBER :",rec6[5])
        print("-"*127)
        cus_menu()
        
def admin_menu():
    print("-"*127)
    print("ENTER -->1 FOR UPDATION OF THE TICKET BOOKING DETAILS ")
    print("ENTER -->2 TO VIEW THE FEEDBACK ")
    print("ENTER -->3 TO VIEW CUSTOMER TICKET DETAILS ")
    print("ENTER -->4 TO RESET THE CUSTOMER TICKET HISTORY (NOT THE ACCOUNT) ")
    print("ENTER -->5 TO EXIT")
    print("-"*127)
    

    O__P=int(input("ENTER THE OPTION :"))
    if O__P==1:
         print("-"*127)
         ticket_modify_admin()
         

    elif O__P==2:
         print("-"*127)
         feedback_chk_admin()
         


    elif O__P==3:
         print("-"*127)
         customer_tickets_chk_by_admin()
         
    elif O__P==4:
        print("-"*127)
        truncate_cus_tickets_admin()
        

    elif O__P==5:
        print("-"*127)
        sys.exit()
        
    else:
        print("INVALID OPTION !!")
        print("-"*127)
        admin_menu()
def admin_login_chk():
    print("-"*127)
    name=input("ENTER THE NAME :")
    passwd=input("ENTER THE PASSWORD :")
    cur.execute("select * from admin_details where name=%s and password=%s", (name, passwd))
    rec7=cur.fetchone()
    if rec7 is None:
        print("<< INVALID LOGIN >>")
        print("-"*127)
        sys.exit()
    else:
        print("<< ACCESS GRANTED >>")
        print("-"*127)
        admin_menu()

def truncate_cus_tickets_admin():
    print("-"*127)
    print("<< DELETION IN PROCESS >>")
    cur.execute("TRUNCATE TABLE customer_tickets")
    con.commit()
    print("SUCCESSFULLY REFRESHED/RESET THE RECORDS ")
    print("-"*127)
    admin_menu()


print("-"*127)
print("<< WELCOME TO V TRANSPORT >>")
print("PRESS -->1 FOR CUSTOMER LOGIN")
print("PRESS -->2 FOR ADMIN LOGIN")
print("-"*127)
o_p=input("ENTER THE OPTION :")
if o_p=="1":
    op=input("ENTER -->1 FOR LOGIN ELSE ENTER -->2 FOR REGISTER: ")
    if op=="1":
        print("-"*127)
        acc_login()
        
    elif op=="2":
        print("-"*127)
        acc_register()
        
        

    else:
        print("<< INVALID OPTION ! ! >>")
        print("-"*127)

elif o_p=="2":
    print("-"*127)
    admin_login_chk()
    

else:
    
    print("<< INVALID OPTION ! ! >>")
    print("-"*127)


    
