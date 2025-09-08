from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CompanyPage:
    def __init__(self, browser):
        self.browser = browser
        self.url = "https://esuite.edot.id"

        # locators
        self.menu_companies = (By.CSS_SELECTOR, "a[href='/companies']")
        self.my_company_txt = (By.XPATH, "//span[contains(text(), 'My Company')]")
        self.btn_add_company = (By.XPATH, "//button[contains(., 'Add Company')]")

    def open(self):
        self.browser.get(self.url)

    def assert_companies_present(self):
        wait = WebDriverWait(self.browser, 10)  # wait up to 10 seconds
        wait.until(EC.visibility_of_element_located(self.menu_companies))
        assert self.browser.find_element(*self.menu_companies).is_displayed(), "Menu Companies is not displayed"
        wait.until(EC.visibility_of_element_located(self.my_company_txt))
        assert self.browser.find_element(*self.my_company_txt).is_displayed(), "Button Add Company is not displayed"
        wait.until(EC.visibility_of_element_located(self.btn_add_company))
        assert self.browser.find_element(*self.btn_add_company).is_displayed(), "Sign In Button is not displayed"