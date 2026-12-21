from correlations import hilpert, zukauskas, churchill_bernstein

Re = float(input("Enter Re: "))
Pr = float(input("Enter Pr: "))
choice = input("Correlation? 1=Hilpert 2=Zukauskas 3=Churchill-Bernstein: ")

if choice == "1":
    Nu = hilpert(Re, Pr)
elif choice == "2":
    Pr_s = float(input("Enter Pr at surface: "))
    Nu = zukauskas(Re,Pr,Pr_s)
elif choice == "3":
    Nu = churchill_bernstein(Re,Pr)
else:
    Nu = None
    print("Wrong choice")

print("Nu =", Nu)