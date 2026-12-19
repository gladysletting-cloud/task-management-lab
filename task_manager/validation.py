from datetime import datetime

def validate_task_title(title):
    if len(title.strip()) == 0:
        print("Title cannont be empty.")
        return False
    return True

def validate_task_description(description):
    if len(description) > 500:
        raise ValueError("Description cannot be longer than 500 characters.")
    if len(description.strip()) == 0:
        print("Description cannot be empty.")
        return False
    return True

def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        print("Invalid date. Use YYYY-MM-DD.")
        return False