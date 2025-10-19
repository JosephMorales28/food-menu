foodsearch=input("Enter search food you want to buy in our store: ")

food_list={ "adobong manok":60,"fried chicken":60,"menudo":60,"mechado":60,"bicol express":60,"lumpiang shanghai":15,"lumpiang prito":15,"rice":15}

if foodsearch in food_list:
   def get_foodprice():
      return food_list.get(foodsearch,0)
   print(foodsearch ,"price ",get_foodprice())
else:
   print(foodsearch," sorry your searching food is not on the list")
