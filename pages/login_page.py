from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, browser):
        self.browser = browser
        self.url = "https://esuite.edot.id"

        # locators
        self.logo_dashboard = (By.XPATH, "//img[@src='/asset/image/edot-logo-new.svg']")
        self.signin_button = (By.XPATH, "//button[contains(text(), 'Use Email or Username')]")
        self.email_input = (By.CSS_SELECTOR, "input[name='username']")
        self.email_login_btn = (By.XPATH, '//button[text()="Log In"]')
        self.password_input = (By.CSS_SELECTOR, "input[name='password']")
        self.password_login_btn = (By.CSS_SELECTOR, "button[type='submit']")

    def open(self):
        self.browser.get(self.url)

    def assert_login_1_present(self):
        wait = WebDriverWait(self.browser, 10)  # wait up to 10 seconds
        wait.until(EC.visibility_of_element_located(self.logo_dashboard))
        assert self.browser.find_element(*self.logo_dashboard).is_displayed(), "Logo Dashboard is not displayed"
        wait.until(EC.visibility_of_element_located(self.signin_button))
        assert self.browser.find_element(*self.signin_button).is_displayed(), "Sign In Button is not displayed"

    def assert_login_2_present(self):
        wait = WebDriverWait(self.browser, 10)  # wait up to 10 seconds
        wait.until(EC.visibility_of_element_located(self.email_input))
        assert self.browser.find_element(*self.email_input).is_displayed(), "Input Email not displayed"
        wait.until(EC.visibility_of_element_located(self.email_login_btn))
        assert self.browser.find_element(*self.email_login_btn).is_displayed(), "Button Login Email is not displayed"

    def assert_login_3_present(self):
        wait = WebDriverWait(self.browser, 10)  # wait up to 10 seconds
        wait.until(EC.visibility_of_element_located(self.password_input))
        assert self.browser.find_element(*self.password_input).is_displayed(), "Input Password not displayed"
        wait.until(EC.visibility_of_element_located(self.password_login_btn))
        assert self.browser.find_element(*self.password_login_btn).is_displayed(), "Button Login Password is not displayed"

    def login_email(self, email):
        wait = WebDriverWait(self.browser, 10)  # wait up to 10 seconds
        wait.until(EC.element_to_be_clickable(self.email_input))
        self.browser.find_element(*self.email_input).send_keys(email)
        wait.until(EC.element_to_be_clickable(self.email_login_btn))
        self.browser.find_element(*self.email_login_btn).click()

    def login_password(self, password):
        wait = WebDriverWait(self.browser, 10)  # wait up to 10 seconds
        wait.until(EC.element_to_be_clickable(self.password_input))
        self.browser.find_element(*self.password_input).send_keys(password)
        wait.until(EC.element_to_be_clickable(self.password_login_btn))
        self.browser.find_element(*self.password_login_btn).click()