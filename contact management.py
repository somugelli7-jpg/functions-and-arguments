class Contact_management():
    contacts = []
class Add_contact():
    def add(self):
        name = input("enter the name:")
        number = int(input("enter the mobile number:"))
        mail_id = input("enter the mail id:")
        if number in c.contacts:
            print("Contact already exists")
        else:
            c.contacts.append(number)
            print("Contact added successfully")
class Update_contact():
    def update(self):
        old_number = int(input("enter the old mobile number:"))
        new_number = int(input("enter the new mobile number:"))
        if old_number in c.contacts:
            i = c.contacts.index(old_number)
            c.contacts[i] = new_number
            print("Contact updated successfully")
        else:
            print("Contact not exists")
class Display_contact():
    def display(self,c):
        if len(c.contacts)>0:
            print("List of all contacts:")
            for num in c.contacts:
                print(num)
        else:
            print("No contacts available")
class Delete_contact():
    def delete(self):
        del_number = int(input("enter the number you want to delete:"))
        if del_number in c.contacts:
            c.contacts.remove(del_number)
            print("Contact deleted successfully")
        else:
            print("Contact not exists")
add = Add_contact()
update = Update_contact()
display = Display_contact()
delete = Delete_contact()
c = Contact_management()
while True:
    print("1. Add contact\n2.Update contact\n3.List of contacts\n4.Delete contact\n5.Exit")
    option = int(input("choose any option (1/2/3/4/5):"))
    if option==1:
        add.add()
    elif option==2:
        update.update()
    elif option==3:
        display.display(c)
    elif option==4:
        delete.delete()
    elif option==5:
        print("Exiting...")
        break
    else:
        print("Invalid option...choose correct option")
