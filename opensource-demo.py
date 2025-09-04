from selenium import webdriver
from selenium.webdriver.common.by import By


def test_saucedemo_login():
    driver = setup()


    driver.implicitly_wait(0.5)

    user_box = driver.find_element(by=By.NAME, value="username")
    psw_box = driver.find_element(by=By.NAME, value="password")
    submit_button = driver.find_element(by=By.CSS_SELECTOR, value="button[type='submit']")

    user_box.send_keys("Admin")
    psw_box.send_keys("admin123")
    submit_button.click()

    products_title = driver.find_element(by=By.TAG_NAME, value="h6")
    title_text = products_title.text
    

    if title_text == "Dashboard":
        print("Teste feito com sucesso")
    

    assert title_text == "Dashboard"

    teardown(driver)

def setup():
    driver = webdriver.Chrome()
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    return driver

def teardown(driver):
    driver.quit()

if __name__ == "__main__":
    test_saucedemo_login()