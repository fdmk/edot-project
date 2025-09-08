from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class DashboardPage:
    def __init__(self, browser):
        self.browser = browser
        self.url = "https://esuite.edot.id"

        # locators
        self.logo_dashboard = (By.CSS_SELECTOR, "svg[width='137'][height='33'][viewBox='0 0 137 33']")
        self.all_company_txt = (By.XPATH, "//span[text()='All Company']")
        self.menu_companies = (By.CSS_SELECTOR, "a[href='/companies']")
        self.btn_dropdown = (By.XPATH, "//button//*[name()='svg' and contains(@class, 'chevron-down')]")
        self.btn_logout = (By.XPATH, "//div[@role='menuitem'][.//span[text()='Logout']]")

    def open(self):
        self.browser.get(self.url)

    def assert_dashboard_present(self):
        wait = WebDriverWait(self.browser, 10)  # wait up to 10 seconds
        wait.until(EC.visibility_of_element_located(self.logo_dashboard))
        assert self.browser.find_element(*self.logo_dashboard).is_displayed(), "Logo Dashboard is not displayed"
        wait.until(EC.visibility_of_element_located(self.all_company_txt))
        assert self.browser.find_element(*self.all_company_txt).is_displayed(), "Text All Company is not displayed"
        wait.until(EC.visibility_of_element_located(self.menu_companies))
        assert self.browser.find_element(*self.menu_companies).is_displayed(), "Menu Companies is not displayed"
        wait.until(EC.visibility_of_element_located(self.btn_dropdown))
        assert self.browser.find_element(*self.btn_dropdown).is_displayed(), "Drop Down Button is not displayed"