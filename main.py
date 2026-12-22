import activity
import tracker
import storage
from datetime import datetime
import sys

print("=============================")
print("PERSONAL DEVELOPMENT TRACKER")
print("=============================")
print(f"1, Add an activity\n"
          f"2. View all activities\n"
          f"3. Search activities\n"
          f"4. Update activity\n"
          f"5. Delete activity\n"
          f"6. Progress summary\n"
          f"7. Category summary\n"
          f"8. Exit"
         ) 
track = tracker.Tracker()

track.all_activities = storage.load_activities()
if track.all_activities is None:
    print("Malformed JSON record!!")
    sys.exit()
next_id = 1

for act in track.all_activities:
    if act.id >= next_id:
        next_id = act.id+1
        
def save_changes():
    if storage.save_activities(track.all_activities):
        print("Changes saved successfully!")
    else:
        print("ERROR: Could not save changes to file!")
while True:  
    try:
        option = int(input("Select an option(1-8): "))
        if option <= 0 or option > 8:
            print("Enter a valid option(1-8)!!")
            continue
    except ValueError:
        print("Enter a valid option(1-8)!!")
        continue
    if option == 1:
        unique_id = next_id
        title = input("Enter it's title: ")
        title = title.strip().lower()
        if title == "":
            print("Enter a valid title!!")
            continue
        category = ""
        try:
            category_input = int(input("Enter 1 if category is learning, 2 if it's a project, 3 if it's Practice: "))
        except ValueError:
            print("Enter 1, 2 or 3!!")
            continue
        if category_input != 1 and category_input != 2 and category_input != 3:
            print("Enter 1, 2 or 3!!")
            continue
        elif category_input == 1:
            category = "Learning"
        elif category_input == 2:
            category = "Project"
        elif category_input == 3:
            category = "Practice"
        category = category.strip().lower()
        
        description = input("Enter it's description: ")
        description = description.strip().lower()
        if description == "":
            print("Enter a valid description!!")
            continue
        parse = input("Enter the date in format YYYY-MM-DD: ")
        try:
            datetime.strptime(parse, "%Y-%m-%d")
            date = parse
        except ValueError:
            print("Enter a valid date in format YYYY-MM-DD")
            continue      
        status = "Not Started"
        next_id += 1
        the_activity = activity.Activity(unique_id,title,category,description,date,status)
        print(track.add_activity(the_activity))
        save_changes()
    elif option == 2:
        all_activities = track.view_activities()
        if all_activities == []:
            print("Activities haven't been loogged yet!!")
        else:
            for action in all_activities:
                print("-----------------------")
                print(f"--id: {action.id}")
                print(f"--title: {action.title}")
                print(f"--category: {action.category}")
                print(f"--description: {action.description}")
                print(f"--date: {action.date}")
                print(f"status: {action.status}")
    elif option == 3:
        search_word = input("Enter the search keyword: ")
        search_word = search_word.lower().strip()
        if search_word == "":
            print("Enter a valid search keyword!!")
            continue
        found_activity = track.search_activity(search_word)
        if found_activity == []:
            print("No matching activity was found, view all activities and try again!!")
        else:
            for action in found_activity:
                        print("-----------------------")
                        print(f"--id: {action.id}")
                        print(f"--title: {action.title}")
                        print(f"--category: {action.category}")
                        print(f"--description: {action.description}")
                        print(f"--date: {action.date}")
                        print(f"status: {action.status}")
    elif option == 4:
        try:
            update_id = int(input("Enter the id of the item I want to update: "))
        except ValueError:
            print("Enter a valid id!!")                    
            continue
        found = track.current(update_id)
        if found is None:
            print("No matching activity was found, view all activities and try again!!")
            continue
        else:
            print("====ACTIVITY FOUND====")
            print("-----------------------")
            print(f"--id: {found.id}")
            print(f"--title: {found.title}")
            print(f"--category: {found.category}")
            print(f"--description: {found.description}")
            print(f"--date: {found.date}")
            print(f"status: {found.status}")
        
        
        print(f"Enter the field you want to change: \n"
              f"1. Title\n"
              f"2. Category\n"
              f"3. Description\n"
              f"4. Date\n"
              f"5. Status")
        try:
            field_no = int(input("Enter the field here: "))
            if field_no <= 0 or field_no > 5:
                print("Enter a valid field(1-5)!!")
                continue
        except ValueError:
            print("Enter a valid field(1-5)!!")
            continue
        
        if field_no == 1:
            new_title = input("Enter the new title: ")
            new_title = new_title.strip().lower()
            if new_title == "":
                print("Enter a valid title!!")
                continue
            print(track.update_activity(id=update_id,update=new_title,num=1))
        elif field_no == 2:
            try:
                category_inp = int(input("Enter 1 if category is learning, 2 if it's a project, 3 if it's Practice: "))
            except ValueError:
                print("Enter 1, 2 or 3!!")
                continue
            if category_inp != 1 and category_inp != 2 and category_inp != 3:
                print("Enter 1, 2 or 3!!")
                continue
            elif category_inp == 1:
                new_category = "Learning"
            elif category_inp == 2:
                new_category = "Project"
            elif category_inp == 3:
                new_category = "Practice"
            new_category = new_category.strip().lower()
            print(track.update_activity(id=update_id,update=new_category.strip().lower(),num=2))
        elif field_no == 3:
            new_desc = input("Enter the new description: ")
            new_desc = new_desc.strip().lower()
            if new_desc == "":
                print("Enter a valid description!!")
                continue
            print(track.update_activity(id=update_id,update=new_desc,num=3))
        elif field_no == 4:
            new_parse = input("Enter the new date in format YYYY-MM-DD: ")
            try:
                datetime.strptime(new_parse, "%Y-%m-%d")
                new_date = new_parse
            except ValueError:
                print("Enter a valid date in format YYYY-MM-DD")
                continue 
            print(track.update_activity(id=update_id,update=new_date,num=4))
        elif field_no == 5:
            print("Select new status: \n"
                    f"1. Not Started\n"
                    f"2. In Progress\n"
                    f"3. Completed")
            try:
                new_status = int(input("Enter 1 ,2 or 3: "))    
            except ValueError:
                print("Choose 1, 2 or 3!!")
                continue
            if new_status == 1:
                print(track.update_activity(id=update_id,update="Not Started",num=5))
            elif new_status == 2:
                print(track.update_activity(id=update_id,update="In Progress",num=5))
            elif new_status == 3:
                print(track.update_activity(id=update_id,update="Completed",num=5))
            else:
                print("Choose 1, 2 or 3!!")  
                continue
        save_changes()
    elif option == 5:
        try:
            delete_id = int(input("Enter the id of the activity you want to delete: "))
        except ValueError:
            print("Enter a valid id!!")
            continue
        
        print("Do you want to proceed with deleting this activity, enter 1 if yes and 2 if no")
        try:
            decision = int(input("Enter 1 or 2: "))
            if decision < 1 or decision > 2:
                print("Enter 1 if yes or 2 if no")
                continue
            elif decision == 2:
                continue
            else:
                print(track.delete_activity(delete_id))
                save_changes()
                
        except ValueError:
            print("Enter 1 if yes or 2 if no")
            continue
    elif option == 6:
        all = 0
        count = 0
        total = track.all_activities
        if total == []:
            all = 0
        else:
            for item in total:
                count+=1
        completed, inprogress, notstarted = track.progress_sum()
        print("========PROGRESS SUMMARY========")
        print(f"Total activities: {count}\n"
              
              f"Completed: {completed}\n"
              f"In Progress: {inprogress}\n"
              f"Not Started: {notstarted}")
    elif option == 7:
        learning, project, practice = track.category_sum()
        
        print("========CATEGORY SUMMARY========")
        print(f"1. Learning: {learning}\n"
              f"2. Projects: {project}\n"
              f"3. Practice: {practice}"
              )
            
    elif option == 8:
         break