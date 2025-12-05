def check_login(uid, pwd):
    if uid == "admin" and pwd == "admin123":
        return "admin"
    elif uid == "user" and pwd == "user123":
        return "user"
    else:
        return None
 
# Store events here
events = []

def add_event(event_name):
    events.append(event_name)
    return True

def get_events():
    return events

def delete_event(event_index):
    if 0 <= event_index < len(events):
        events.pop(event_index)
        return True
    return False