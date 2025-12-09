import allure
from playwright.sync_api import Page, expect
from locators import main_page_auth_locators as locators_auth


class MainPageAuth:

    url = "https://bugbank.netlify.app/"

    def __init__(self, page: Page):
        self.page = page
        self.field_email = self.page.locator(locators_auth.field_email)
        self.field_password = self.page.locator(locators_auth.field_password)
        self.button_acessar = self.page.get_by_role("button", name="Acessar")
        self.button_registrar =self.page.get_by_role("button", name="Registrar")
        self.button_yey = self.page.locator(locators_auth.button_yey)
        self.button_fechar = self.page.locator(locators_auth.button_fechar)
        self.message_invalid_auth = self.page.locator(locators_auth.message_invalid_auth)
        self.message_empty_field = self.page.locator(locators_auth.message_empty_field)
        self.text_logo = self.page.get_by_text("O banco com bugs e falhas do seu jeito").nth(1)

    @allure.step("Open main page")
    def open_main_page(self):
        self.page.goto(self.url)

    @allure.step("Input email")
    def input_email(self, email):
        self.field_email.fill(email)

    @allure.step("Input password")
    def input_password(self, password):
        self.field_password.fill(password)

    @allure.step("Click 'Accept' button")
    def click_button_acessar(self):
        self.button_acessar.wait_for(state="visible")
        self.button_acessar.click()

    @allure.step("Click 'Register' button")
    def click_button_registrar(self):
        self.button_registrar.click()

    @allure.step("Click 'Yey' button")
    def click_button_yey(self):
        self.button_yey.click()

    @allure.step("Check logo")
    def check_logo_text(self):
        expect(self.text_logo).to_be_visible()

    @allure.step("Check message empty field email")
    def check_message_empty_field_email(self):
        text = self.message_empty_field.nth(0).inner_text()
        assert text == 'É campo obrigatório'

    @allure.step("Check message empty field password")
    def check_message_empty_field_password(self):
        text = self.message_empty_field.nth(1).inner_text()
        assert text == 'É campo obrigatório'

    @allure.step("Check message invalid auth")
    def check_message_invalid_auth(self):
        text = self.message_invalid_auth.inner_text()
        assert text == 'Usuário ou senha inválido.\nTente novamente ou verifique suas informações!'

    @allure.step("Click 'Next' button")
    def click_button_fechar(self):
        self.button_fechar.click()

    @allure.step("Registration user")
    def register_user(self, email, name, password):
        self.open_main_page()
        self.click_button_registrar()
        from pages.personal_account_page import PersonalAccountPage
        personal_account_page = PersonalAccountPage(self.page)
        num_acc = personal_account_page.create_valid_account(email, name, password)
        personal_account_page.click_button_exit()
        return num_acc
