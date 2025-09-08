from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def test_login(browser):
    login_page = LoginPage(browser)
    dashboard_page = DashboardPage(browser)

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
    wait.until(EC.element_to_be_clickable(dashboard_page.btn_dropdown))
    browser.find_element(*dashboard_page.btn_dropdown).click()
    wait.until(EC.element_to_be_clickable(dashboard_page.btn_logout))
    browser.find_element(*dashboard_page.btn_logout).click()