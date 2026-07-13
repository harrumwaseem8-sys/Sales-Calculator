sales = [5000, 7000, 3000, 9000, 4500, 6200, 8100, 5300]
names = ["Ali", "Sara", "Bilal", "Ayesha", "Usman", "Hina", "Zain", "Mariam"]

def total_Sum():
    total=sum(sales)
    print("The total sales are :", total)
    return total
def average_Sales():
    averagesales=sum(sales)/len(sales)
    print("The average of sales data is :", averagesales)
    return averagesales
def highest_sales():
    highest_sales=max(sales)
    print("The highest sales are :", highest_sales)
    index_highest = sales.index(highest_sales)
    NAme=names[index_highest]
    print("The name of the person with the highest sales is :", NAme)
    print("Highest amount :",highest_sales,"the worker who earned it",NAme)
def lowest_sales():
    lowest_sales=min(sales)
    print("The lowest sales are :", lowest_sales)
    index_lowest=sales.index(lowest_sales)
    name=names[index_lowest]
    print("The name of the person with the lowest sales is :", name)
    print("Lowest amount :",lowest_sales,"the worker who earned it",name)

print("SALES MANAGEMENT")
while True:

  print ("want to prceed yes or exit?")
  proced=input("Type 'yes' to proceed or 'exit' to quit: ")
  if(proced=="yes"):
      print("What do you want to know about the Given data?")
      to_know=input("Type 'total' for total sales, 'average' for average sales, 'highest' for highest sales, 'lowest' for lowest sales: ")
      match(to_know):
         case "total":
          total_Sum()
         case "average":
          average_Sales()
         case "highest":
          highest_sales()
         case "lowest":
          lowest_sales()
  else:
    print("Exiting the program. Goodbye!")
    break

