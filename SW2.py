
from pyscript import document

def check_status(event):
    output = document.getElementById("result")
    output.innerText = ""

    reg = document.querySelector('input[name="reg"]:checked')
    med = document.querySelector('input[name="med"]:checked')
    grade = document.getElementById("grade").value
    section = document.getElementById("section").value

    if not reg or not med:
        output.innerText = "Please answer all questions."
        return

    if reg.value == "no":
        output.innerText = "Finish your registration first."
        return

    if med.value == "no":
        output.innerText = "Complete medical clearance first."
        return

    if grade == "" or section == "":
        output.innerText = "Select grade and section."
        return

    g = int(grade)

    teams_7_9 = {
        "Topaz":"Yellow Tigers",
        "Emerald":"Red Bulldogs",
        "Ruby":"Blue Bears",
        "Sapphire":"Green Hornets",
        "Jade":"Yellow Tigers"
    }

    teams_10 = {
        "Topaz":"Blue Bears",
        "Sapphire":"Yellow Tigers",
        "Ruby":"Green Hornets",
        "Emerald":"Red Bulldogs"
    }

    if 7 <= g <= 9:
        team = teams_7_9.get(section)
    elif g == 10:
        team = teams_10.get(section)
    else:
        team = None

    if not team:
        output.innerText = "No team available."
        return

    output.innerText = f"Congratulations! You are assigned to {team}."
  
 