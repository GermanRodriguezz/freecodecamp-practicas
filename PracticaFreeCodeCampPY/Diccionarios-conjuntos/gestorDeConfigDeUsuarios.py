def add_setting(settings, setting):
    key, value = setting # separo clave valor de la tupla
    key = key.lower() # clave la dejo en minuscula
    value = value.lower() # valor lo dejo en minuscula

    if key in settings:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."

    settings[key] = value
    return f"Setting '{key}' added with value '{value}' successfully!"

def update_setting(settings,setting):
    key,value = setting
    key = key.lower()
    value = value.lower()

    if key in settings:
        settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

def delete_setting(settings,setting):
    key = setting
    key = key.lower()
    

    if key in settings:
        del settings[key]
        return f"Setting '{key}' deleted successfully!"
    return "Setting not found!"

def view_settings(settings):
    if not settings:
        return "No settings available."
    cadena="Current User Settings:\n"
    for key, value in settings.items():
        cadena += f"{key.capitalize()}: {value}\n"
    return cadena

test_settings={
    'theme': 'light',
    'volume':'light',
    'lenguage':'English'
}

add_setting(test_settings,('THEME','dark'))
add_setting({'theme':'light'}, ('volume','high'))

update_setting(test_settings, ('theme','dark'))
update_setting({'theme':'light'},('volume','high'))

delete_setting(test_settings,'theme')
delete_setting(test_settings,'notificacion')

test_settingsss={}
view_settings(test_settingsss)
view_settings(test_settings)


