from selenium import webdriver
from selenium.webdriver.common.by import By


def test_saucedemo_login():
    driver = setup()

    title = driver.title
    assert title == "Swag Labs"

    driver.implicitly_wait(0.5)

    user_box = driver.find_element(by=By.ID, value="user-name")
    psw_box = driver.find_element(by=By.ID, value="password")
    submit_button = driver.find_element(by=By.ID, value="login-button")

    user_box.send_keys("standard_user")
    psw_box.send_keys("secret_sauce")
    submit_button.click()

    products_title = driver.find_element(by=By.CLASS_NAME, value="title")
    title_text = products_title.text
    

    if title_text == "Products":
        print("Teste feito com sucesso")
    

    assert title_text == "Products"

    teardown(driver)

def setup():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    return driver

def teardown(driver):
    driver.quit()

if __name__ == "__main__":
    test_saucedemo_login()