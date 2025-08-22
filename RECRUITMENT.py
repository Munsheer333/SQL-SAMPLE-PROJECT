import DataConnect as dc

#fresher class
class Fresher:
    def setfresher(self):
        self.id=int(input("Enter the ID: "))
        self.name=input("Enter the Name: ")
        self.qualification=input("Enter the Qualification: ")
        self.pom=input("Enter the POM: ")    #POM is the Percentage Of Marks
        self.address=input("Enter the Address: ")
        self.contact_no=input("Enter the Contact Number: ")
        self.status=input("Enter the Status: ")

        sql="Insert into Fresher(id,name,Qualification,POM,address,contact_no,status) Values(%s, %s, %s, %s, %s, %s, %s)"

        values=(self.id,self.name,self.qualification,self.pom,self.address,self.contact_no,self.status)

        dc.mycursor.execute(sql,values)
        dc.mydb.commit()
        print("Fresher Record inserted")

    def getfresher(self):
        dc.mycursor.execute("Select *from fresher")
        for row in dc.mycursor:
            print(row)


#experienced class
'''class Experienced(Fresher):
    def setExperienced(self):
        # Reuse Fresher attributes
        super().setFresher()

        # Add Experienced-specific attributes
        self.years_of_exp = int(input("Enter Years of Experience: "))
        self.designation = input("Enter Designation: ")
        self.salary = float(input("Enter Salary: "))
        
                        OR                               '''


class Experienced:
    def setExperienced(self):
        self.id=int(input("Enter the ID: "))
        self.name=input("Enter the Name: ")
        self.qualification=input("Enter the Qualification: ")
        self.pom=input("Enter the pom: ") #pom is percenatge of marks
        self.address=input("Enter the address: ")
        self.contact_no=input("Enter the contact_no: ")
        self.status=input("Enter the Status: ")
        self.years_of_experience=input("Enter the years of Experience: ")
        self.designation=input("Enter the Designation: ")
        self.salary=input("Enter the Salary: ")

        sql="Insert into experienced(id,name,qualification,pom,address,contact_no,status,years_of_experience,designation,salary)values(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
        values=(self.id,self.name,self.qualification,self.pom,self.address,self.contact_no,self.status,self.years_of_experience,self.designation,self.salary)

        dc.mycursor.execute(sql,values)
        dc.mydb.commit()
        print("Experineced record inserted ")

    def getexperienced(self):
        dc.mycursor.execute("Select *from Experienced")
        for row in dc.mycursor:
            print(row)

choice=input("person is Experienced or Fresher E/F?: ").upper()

if choice=="F":
    f=Fresher()
    f.setfresher()
    f.getfresher()

if choice=="E":
    e=Experienced()
    e.setExperienced()
    e.getexperienced()

else:
    print(" Choice Invalid:Please Enter the E or F.")








