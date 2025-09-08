from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.company_page import CompanyPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def test_create_company(browser):
    login_page = LoginPage(browser)
    dashboard_page = DashboardPage(browser)
    Company_page = CompanyPage(browser)

    # login data
    email = "it.qa@edot.id"
    password = "it.QA2025"

    # wait function
    wait = WebDriverWait(browser, 10)

    # Test Steps
    login_page.open()
    login_page.assert_login_1_present()
    wait.until(EC.element_to_be_clickable(login_page.signin_button))
    browser.find_element(*login_page.signin_button).click()
    login_page.assert_login_2_present()
    login_page.login_email(email)
    login_page.assert_login_3_present()
    login_page.login_password(password)
    dashboard_page.assert_dashboard_present()
    wait.until(EC.element_to_be_clickable(dashboard_page.menu_companies))
    browser.find_element(*dashboard_page.menu_companies).click()
    Company_page.assert_companies_present() 
    wait.until(EC.element_to_be_clickable(Company_page.btn_add_company))
    browser.find_element(*Company_page.btn_add_company).click()



