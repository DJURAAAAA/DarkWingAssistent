from rapidfuzz import process
def resolveProgram(installed_apps, user_input):
    findApps = []
    for app in installed_apps.keys():
        if app.lower() in user_input.lower():
            if app not in findApps:
                findApps.append(app)

    if not findApps:
        result = process.extractOne(user_input, installed_apps.keys())
        if result and result[1] > 60:  # confidence score
            findApps.append(result[0])


    return findApps