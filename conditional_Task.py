#ask questions
is_student = input("Are you a student? (yes/no) ")
is_ICE = input("Are you an ICE student? (yes/no) ")
is_Geetika = input("Does Dr Geetika teach you? (yes/no)")

#grant access based on answers
#if student - Teesside_access
#if student & ICE or Geetika - Access_Stephenson
#if student & ICE & Geetika - Access_IC1.69

access = ""
if is_student != "yes":
    access = "Bounced!"
elif is_student == "yes" and is_ICE == "yes" and is_Geetika =="yes":
    access = "IC1.69_Access"
elif is_student == "yes" and is_ICE == "yes" or is_Geetika =="yes":
    access = "Stephenson_Access"
elif is_student == "yes":
    access = "Teeside_Access"
else:
    access = "Access_denied"

print(f"Status: {access}")