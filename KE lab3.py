
# Knowledge-Based Course Recommendation System

print("Course Recommendation System")
print("1. Programming")
print("2. Data Analysis")
print("3. Designing")

choice = int(input("Enter your interest (1-3): "))

if choice == 1:
    print("Recommended Course: Python Programming")
elif choice == 2:
    print("Recommended Course: Data Science")
elif choice == 3:
    print("Recommended Course: UI/UX Designing")
else:
    print("Invalid Choice")
