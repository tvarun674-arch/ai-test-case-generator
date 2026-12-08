import json,pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
@pytest.mark.parametrize('case',json.load(open('cases.json')))
def test_login(case):
    o=webdriver.ChromeOptions();o.add_argument('--headless');d=webdriver.Chrome(options=o)
    try:
        d.get('https://www.saucedemo.com/');d.find_element(By.ID,'user-name').send_keys(case['user']);d.find_element(By.ID,'password').send_keys(case['password']);d.find_element(By.ID,'login-button').click()
        WebDriverWait(d,10).until(lambda x:'inventory.html' in x.current_url if case['outcome']=='success' else bool(x.find_elements(By.CSS_SELECTOR,'[data-test="error"]')))
    finally: d.quit()
