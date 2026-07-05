import pytest
from selenium import webdriver #webdriver es el que abre y controla el navegador automáticamente.
from pages.login_page import LoginPage
from pathlib import Path

@pytest.fixture 
def driver():
    driver = webdriver.Chrome() 
   
    yield driver
    driver.quit()

Path("screenshots").mkdir(exist_ok=True)

@pytest.hookimpl(hookwrapper=True) 
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result() 


    if report.when == "call" and report.failed: 

        driver = item.funcargs.get("driver")

        if driver:
            driver.save_screenshot(
                f"screenshots/{item.name}.png"
            )


@pytest.fixture
def post_data():
    return{
        "title": "Mi primer posteo" ,
        "body": "contenido referente a mi primes posteo",
        "userId": 1
    }

@pytest.fixture
def user_data():
    return{
        "name": "Betiana Onofrio",
        "username": "bet",
        "email": "bet@gmail.com"
    }

def pytest_html_report_title(report):
    report.title = "PROYECTO FINAL SAUCEDEMO"