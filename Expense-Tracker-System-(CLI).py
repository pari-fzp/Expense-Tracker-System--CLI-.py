import pandas as pd
name1 = []
expenses1 = []

data = {"name" : name1,
        "expenses" : expenses1}
df= pd.DataFrame(data)
                
while True:
    print("what do you want?!")
    answer1 = input( " type the number:\n "
                   "1. see list \n" 
                   "2. edit list \n"
                   "3. Exit " )
    
    if answer1== "1" :
        print (df)
        
    elif answer1 == "2":
        
            answer2=input( " type the number: \n"
                       "1. add list \n "
                       "2. edit this list \n ")
                    
            if answer2 == "1" :
                num = int(input("How many users? "))

                for i in range(num):
                    item = input("type items : ")
                    expenses2 = int(input("type expenses ! "))
                    name1.append(item)
                    expenses1.append(expenses2)
                    df= pd.DataFrame(data = {"name" : name1,
                        "expenses" : expenses1})
                    
                print (" you add item in the list ! ")
                print(df)
                
            elif answer2=="2":
                print("this is your list! \n")
                print(df)
                
                while True:
                    item_name = input("what do you edit ?")
                    if item_name in name1 :
                        x= int(input( " type the new expenses! "))  
                        expenses1[name1.index(item_name)] = expenses1[name1.index(item_name)]+ x
                        df= pd.DataFrame(data = {"name" : name1,
                            "expenses" : expenses1})
                        print(" you edit your list! \n your new list:\n")
                        print(df)
                        
                    else:
                        print("item is not found!")
                    
                    exit_choice= input(" do you wanna exit thia ap? (yes / no)"). lower()   
                    
                    if exit_choice== "yes":
                        break
                              
                else:
                    print("this item not found! ")

                if exit_choice == "yes":
                    break
                
            df.to_csv("expenses.csv", index=False)
    elif answer1 == "3":
        print("you exit this app! \n buy!")
        break            
    else:
        print("this item not found! ")
    