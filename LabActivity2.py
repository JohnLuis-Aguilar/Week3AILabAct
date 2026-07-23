#Aliah's Cafeteria Queue Assistant#

def check_fast_lane(minutes_left, items, teacher_pass):
    if teacher_pass:
        return "Fast lane approved"
    elif minutes_left < 10 and items <= 3:
        return "Fast lane approved"
    else:
        return "Use regular line"

students_in_line = [{"name": "Marco", "minutes_left": 8, "items": 2, "teacher_pass": False},
    {"name": "Diane", "minutes_left": 15, "items": 1, "teacher_pass": False},
    {"name": "Kyle", "minutes_left": 5, "items": 6, "teacher_pass": False},
    {"name": "Ella", "minutes_left": 20, "items": 5, "teacher_pass": True},]

fast_lane_count = 0

for student in students_in_line:
    result = check_fast_lane(
        student["minutes_left"],
        student["items"],
        student["teacher_pass"]
    )

    print(student["name"])
    print(result)
    if result == "Fast lane approved":
        fast_lane_count += 1
    else:
        print(f"You have {student['minutes_left']} minute(s) left. Please use the regular line!")
    print("-" * 40)
print("Total students approved for the fast lane: ", fast_lane_count)

#Rule-based system needs a override condition beacuse some rules are important.
#  if all stdent has a teacher pass and 1 or 2 of them have limited time.   
#  the rules need to override it and impliment the fast lane to lessen the count(bilang) of the students
#  some student has a lot of time they must follow to regular lane just to not by pass the system. because what if
# some many students or all of the students have a teacher pass? the cafeteria might be crowded and the system will not
#work properly. 

#if a student has a teacher pass but the cafeteria is currently closed, the studnet must follow the rules not to enter.
#because if so many student have a teacher pass and they can enter at the cafeteria while they cleaning it. the system might 
#not work properly. the system need to have a rule that if the cafeteria is closed, no one can enter 
# even they have a teacher pass.

#Aliahs code need to have a prioritize rules. that if all condition have met by everyone, the system need to
# have a rule that if the cafeteria is closed, no one can enter even they have a teacher pass. and even they
#have a teacher pass but they have a lot of time left, they must follow the rules to use the regular line. 