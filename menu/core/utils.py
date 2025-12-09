import random, re
from django.utils.text import slugify
from django.core.exceptions import ValidationError


def generate_slug(name):
    return slugify(name)+str(random.randrange(0,100000,1))+str(random.randrange(0,100000,1))


def get_code(latest, department, device_name):
        if latest:
            latest_code = latest.latest('created').code
            if len(department.name)==2:
                code = int(latest_code[2:6])
            code = int(latest_code[3:7])
            code += 1
        else:
            code = "0001"
        return f"{department.name[:3].upper()}{str(code).zfill(4)}{device_name[:3].upper()}"

def format_duration(seconds):
    if seconds is None:
        return None

    days = int(seconds // 86400)
    hours = int((seconds % 86400) // 3600)
    minutes = int((seconds % 3600) // 60)
    seconds = int(seconds % 60)

    if days > 0:
        return f"{days} days {hours} hours ago" if hours > 0 else f"{days} days ago"
    elif hours > 0:
        return f"{hours} hours {minutes} minutes ago" if minutes > 0 else f"{hours} hours ago"
    elif minutes > 0:
        return f"{minutes} minutes {seconds} seconds ago" if seconds > 0 else f"{minutes} minutes ago"
    else:
        return f"{seconds} seconds ago" if seconds > 0 else "Just now"

# def validate_device_descriptions(device_name, device_description):
#     if device_name not in devices:
#         raise ValidationError(f"{device_name} is not an allowed device name.")

#     allowed_descriptions = devices.get(device_name)

#     if allowed_descriptions is None:
#         if device_description and str(device_description).strip():
#             raise ValidationError(f"Description for {device_name} should be empty.")
#     else:
#         is_valid = str(device_description).strip() in allowed_descriptions
#         if not is_valid:
#             raise ValidationError(f"Invalid description for {device_name}. Allowed: {allowed_descriptions}")
   
def validate_password(old_password, new_password, confirm_password, user):
    if not user.check_password(old_password):
        raise ValidationError({"old_password": "Old password did not match"})
    if new_password != confirm_password:
            raise ValidationError("Password and confirm password doesn't match")
    if len(new_password) < 8 or not any(char.isupper() for char in new_password) or not re.search(r"[!@#$%^&*(),.?\"{}|<>]", new_password):
        raise ValidationError("""Password must be at least 8 characters long.\nPassword must include at least one uppercase letter.\nPassword must include at least one special character (!@#$%^&*(),.?\"{}|<>).""")
   

def normalize_name(name):
    return name.lower().strip()

