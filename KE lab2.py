
# Knowledge Acquisition

knowledge = {}

name = input("Enter your name: ")
subject = input("Enter your subject: ")
college = input("Enter your college: ")

knowledge["Name"] = name
knowledge["Subject"] = subject
knowledge["College"] = college

print("\nKnowledge Base:")
for key, value in knowledge.items():
    print(key, ":", value)
