import pandas as pd




#Write a solution to report the first name, last name, city, and state of each person in the Person table. 
# If the address of a personId is not present in the Address table, report null instead.

#Return the result table in any order.




string = input("Enter a string with 1 to 10 characters: ")

while len(string) > 10:
    string = input("That string is the wrong length.  Try again:  ")
else:
    print("You entered: ", string)







#Write a function, make_addr_df() that has 3 input parameters:

# last_names: a string containing last names, separated by spaces,
# first_names: a string containing first names, separated by spaces,
# emails: a string containing emails, separated by spaces,
# and returns a dataframe with columns labeled: Last, First, and Email and includes the information entered for each. 
# The data for each category is in a string, separated by spaces.










# import plotly.express as px
# import pandas as pd


# DFa = pd.read_csv("collisionsThHunterBday.csv")

# ferg = px.scatter_map(DFa, lat="LATITUDE", lon="LONGITUDE", hover_name="TIME", title="YO MAMA", zoom=9)
# ferg.show()
# ferg.write_html("thing.html")