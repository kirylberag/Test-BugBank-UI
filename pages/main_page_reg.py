from playwright.sync_api import Page
from locators import main_page_reg_locators as locators_reg
import allure


class MainPageReg:

    url = "https://bugbank.netlify.app/"

    def __init__(self, page: Page):
        self.page = page
        self.field_email = self.page.locator(locators_reg.field_email)
        self.field_name = self.page.locator(locators_reg.field_name)
        self.field_password_one = self.page.locator(locators_reg.field_password_one)
        self.field_password_two = self.page.locator(locators_reg.field_password_two)
        self.button_back_to_auth = self.page.locator(locators_reg.button_back_to_auth)
        self.message_empty_field = self.page.locator(locators_reg.message_empty_field)
        self.button_yey_one = self.page.locator(locators_reg.button_yey).first
        self.button_yey_two = self.page.locator(locators_reg.button_yey).nth(1)
        self.button_cadastrar = self.page.get_by_role("button", name='Cadastrar')
        self.button_create_balance = self.page.locator(locators_reg.button_create_balance)
        self.button_accept = self.page.locator(locators_reg.button_accept)
        self.invalid_reg_message = self.page.locator(locators_reg.invalid_reg_message)
        self.valid_reg_message = self.page.locator(locators_reg.valid_reg_message)
        self.message_invalid_email = self.page.locator(locators_reg.invalid_email)
        self.button_registrar = self.page.get_by_role("button", name='Registrar')

    @allure.step("Open registration page")
    def open_page_reg(self):
        self.page.goto(self.url)
        self.click_button_registrar()

    @allure.step("Input email")
    def input_email(self, email):
        self.field_email.fill(email)

    @allure.step("Click 'Registration' button")
    def click_button_registrar(self):
        self.button_registrar.click()

    @allure.step("Input name")
    def input_name(self, name):
        self.field_name.fill(name)

    @allure.step("Input password")
    def input_password_one(self, password):
        self.field_password_one.fill(password)

    @allure.step("Repeat password")
    def input_password_two(self, password):
        self.field_password_two.fill(password)

    @allure.step("Click 'Back' button")
    def click_button_back_to_auth(self):
        self.button_back_to_auth.click()

    @allure.step("Check message empty email")
    def check_message_empty_field_email(self):
        self.message_empty_field.nth(2).wait_for(state="visible")
        text = self.message_empty_field.nth(2).inner_text()
        assert text == 'É campo obrigatório'

    @allure.step("Check message empty password")
    def check_message_empty_field_password_one(self):
        text = self.message_empty_field.nth(4).inner_text()
        assert text == 'É campo obrigatório'

    @allure.step("Check message empty repeat password")
    def check_message_empty_field_password_two(self):
        text = self.message_empty_field.nth(5).inner_text()
        assert text == 'É campo obrigatório'

    @allure.step("Click 'Yey' button first")
    def click_button_yey_one(self):
        self.button_yey_one.click()

    @allure.step("Click 'Yey' button second")
    def click_button_yey_two(self):
        self.button_yey_two.click()

    @allure.step("Click 'Cadastrar' button")
    def click_button_cadastrar(self):
        self.button_cadastrar.wait_for(state="visible")
        self.button_cadastrar.click()

    @allure.step("Click 'Create balance' button")
    def click_button_create_balance(self):
        self.button_create_balance.click()

    @allure.step("Click 'Accept' button")
    def click_button_accept(self):
        self.button_accept.wait_for(state="visible")
        self.button_accept.click()

    @allure.step("Check message invalid registration")
    def check_invalid_reg_message(self):
        text = self.invalid_reg_message.inner_text()
        assert text == 'As senhas não são iguais.\n'

    @allure.step("Check message valid registration")
    def check_valid_reg_message(self):
        text = self.valid_reg_message.inner_text()
        num_acc = text.split()[2]
        assert f'A conta {num_acc} foi criada com sucesso' == text

    @allure.step("Take number account")
    def take_num_acc(self):
        text = self.valid_reg_message.inner_text()
        return text.split()[2]

    @allure.step("Check message invalid email")
    def check_meassage_invalid_email(self):
        text = self.message_invalid_email.nth(2).inner_text()
        assert text == 'Formato inválido'

    @allure.step("Check message empty name")
    def check_message_empty_name(self):
        text = self.invalid_reg_message.inner_text()
        assert 'Nome não pode ser vazio.\n' == text
