year1=2026
year2=int(input("Enter the year:"))
print("leap year b/w",year1 ,"and",year2 ,"are")
for i in range(year1,year2+1):
    if(i%4==0 and i%100!=0)or(i%400==0):
        print(i,"")
