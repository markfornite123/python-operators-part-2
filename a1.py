print("=== smart school day planner===")
print("Answer 3 quick questions and i will plan your day!\n")
day = input("what day is it? (Monday to sunday): ").strip().capitalize()
weather = input("what is the weather? (sunny / rainy / cloudy):").strip().lower()
homework = input("is your homework  done? (yes / no): ").strip().lower()
print()
print(f"=== your plan for {day} ===")
print("_" * 35)
if day in ("Saturday", "Sunday"):
    print("day type : weekend - enjoy your free time!")
elif day == "Monday":
    print("day type : First day of the week. pack your weekly planner.")
elif day == "Friday":
    print("day type : Last school day. stay focused!")
elif day in("tuesday","wednesday", "Thursday"):
    print("DAY type :Regular school day.stay focused!")
else:
    print("day type :day not recongnised. please cheak the sspelling.")

# Topic 2 -- AND operator: sunny AND homework done
if weather == "sunny" and homework == "yes":
    print("After school: Head to the park - great weather and homework is done!")

# Topic 3 -- OR operator: rainy OR cloudy
if weather == "rainy" or weather == "cloudy":
    print("Weather tip  : Pack your umbrella - it may get wet outside.")

# Topic 4 -- NOT operator: homework NOT done
if not (homework == "yes"):
    print("Homework     : Not done yet. Finish it before going out!")
# Topic 5 -- Combining AND + OR + NOT together
if weather == "rainy" and not (homework == "yes"):
    print("Best plan    : Stay in, finish homework, then watch your favourite show.")
elif weather == "sunny" and homework == "yes" and not (day in ("Saturday", "Sunday")):
    print("Best plan    : All set for a great school day - you are prepared!")
elif day in ("Saturday", "Sunday") and weather == "sunny":
    print("Best plan    : Perfect weekend weather - head outside and have fun!")
else:
    print("Best plan    : Take it one step at a time - you have got this!")

print()
print("plan complete have a wonderfull day.")