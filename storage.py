from activity import Activity
import json
from pathlib import Path
from datetime import datetime
import os

DATA_FILE = Path(__file__).with_name("activities.json")
TEMP_FILE = DATA_FILE.with_name("activities.tmp")
def activity_to_dict(activity: Activity) -> dict : 
    mod_activity = {}
    mod_activity["id"] = activity.id
    mod_activity["title"] = activity.title
    mod_activity["category"] = activity.category
    mod_activity["description"] = activity.description
    mod_activity["date"] = activity.date
    mod_activity["status"] = activity.status
    
    return mod_activity

def dict_to_activity(data: object)-> Activity | None:
    if not isinstance(data,dict):
        return None
    
    required_keys = {"id", "title", "category", "description", "date", "status"}
    available = set(data.keys())
    
    if not required_keys.issubset(available):
        return None
    
    if type(data["id"]) is not int or data["id"] <= 0 or type(data["title"]) is not str or type(data["category"]) is not str or type(data["description"]) is not str or type(data["date"]) is not str or type(data["status"]) is not str:
        return None
    if data["title"].strip() == "" or data["category"].strip() == "" or data["description"].strip() == "" or data["date"].strip() == "" or data["status"].strip() == "":
        return None
    if data["category"] not in {"learning", "practice", "project"}:
        return None
    if data["status"] not in {"Not Started", "In Progress", "Completed"} :
        return None
    try:
        datetime.strptime(data["date"], "%Y-%m-%d")
    except ValueError:
        return None
    the_activity = Activity(data["id"],data["title"],data["category"],data["description"],data["date"],data["status"])
    
    return the_activity

def save_activities(activities: list[Activity])-> bool:
    try:
       data = []
       for activity in activities:
           new_activity = activity_to_dict(activity)
           data.append(new_activity)
       with open(TEMP_FILE,"w") as file:
           json.dump(data,file, indent=4)   
       os.replace(TEMP_FILE, DATA_FILE)
        
       return True
    except OSError:
        return False
    
        
def load_activities()->list[Activity] | None:
    try:
        existing_id = set()
        with open(DATA_FILE,"r") as file:
            activities_dict =json.load(file)
            if not isinstance(activities_dict, list):
                return None
            new_acts = []
            for activity in activities_dict:
                new_act = dict_to_activity(activity)
                if new_act is None:
                    return None
                if activity["id"] in existing_id:
                   return None
                else:
                    existing_id.add(activity["id"])
                    new_acts.append(new_act)
        return new_acts
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return None
    