from selenium import webdriver 
from webdriver_manager.chrome import ChromeDriverManager 
from selenium.webdriver.chrome.service import Service 
import json

def get_driver(): 
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)

    return driver 

def load_user_json( path ):
    users = []

    with open(path) as file:
        data = json.load(file)

        for user in data:
            users.append((user["username"], user["password"])) 
    
    return users

