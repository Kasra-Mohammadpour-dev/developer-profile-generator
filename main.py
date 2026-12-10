
def create_profile():
    print("=" * 40)
    print("       DEVELOPER PROFILE GENERATOR")
    print("=" * 40)

    name = input("Enter your name: ")
    role = input("Enter your developer role: ")
    skills = input("Enter your skills: ")
    goals = input("Enter your career goals: ")

    print("\n" + "=" * 40)
    print("           DEVELOPER PROFILE")
    print("=" * 40)

    print(f"Name: {name}")
    print(f"Role: {role}")
    print(f"Skills: {skills}")
    print(f"Career Goals: {goals}")

    print("=" * 40)
    print("Profile generated successfully!")
    print("=" * 40)


create_profile()
