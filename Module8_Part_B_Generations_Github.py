"""
Mercedes Belanger
Module 8 Programming Assignment
Part B File 1
This program will prompt the user for their name and
birth year to correspond with the correct generational
classifications, according to their values
       Start Year\tEnd Year\tGeneration Classification
          1910   \t  1924  \tThe Greatest Generation
          1925   \t  1945  \tThe Silent Generation
          1946   \t  1964  \tBaby Boomers Generation
          1965   \t  1979  \tGeneration X (Baby Busters)
          1980   \t  1994  \tGeneration Y (Millenials or Gen Next)
          1995   \t  2012  \tGeneration Z (iGeneration)
          2013   \t  2025  \tGeneration Alpha
          """

  # Input
user = input("Enter your name: ")
birthyear = int(input("Enter your birth year (YYYY): "))

  # Process
gen = " "
if birthyear < 1910 or birthyear > 2025:  # Out of range
    print("The birthyear entered was invalid. It must range between 1910 and 2025.")
    # program terminates
elif birthyear <= 1924:
    gen = "The Greatest Generation(1910-1924)"
elif birthyear <= 1945:
    gen = "The Silent Generation(1925-1945)"
elif birthyear <= 1964:
    gen = "Baby Boomers Generation(1946-1964)"
elif birthyear <= 1979:
    gen = "Generation X (Baby Busters)(1965-1979)"
elif birthyear <= 1994:
    gen = "Generation Y (Millenials or Gen Next)(1980-1994)"
elif birthyear <= 2012:
    gen = "Generation Z (iGeneration)(1995-2012)"
elif birthyear <= 2025:
    gen = "Generation Alpha(2013-2025)"

  # Output
if birthyear >=1910 and birthyear <= 2025: # Only prints if birthyear is within range
   print(" ")
   print(user + ", being born in " + str(birthyear) + ' puts you in ' + gen + ".")
   

    


      



      

