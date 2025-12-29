def medical_diagnosis():
    print("Welcome to the diagnostic system")
    fever = input("Do you have fever? (yes/no): ").lower()
    cough = input("Do you have cough? (yes/no): ").lower()
    fatigue = input("Do you feel fatigue? (yes/no): ").lower()
    if fever == "yes" and cough == "yes":
        print("Possible flu or COVID-19")
    elif fatigue == "yes":
        print("Possible stress")
    else:
        print("You are perfectly fine")
medical_diagnosis()
