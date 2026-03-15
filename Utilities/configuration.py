import configparser

def getconfig():
    config = configparser.ConfigParser()
    config.read('C:/Users/nishapa@amdocs.com/PycharmProjects/APIPython/Utilities/properties.ini')
    print(config.sections())  ##checking it's contain right location or not
    return config

######Note:-  configparser is a built-in Python module used to read and write configuration files (usually .ini files).
            # It helps you store settings outside your code, like URLs, usernames, passwords, environment configs, etc.


def getpassword():
    return "njsfcsa"