import pytest
import allure
from playwright.sync_api import Page
from locators import personal_account_page_locators as locators_acc
import random
import string
import ast
from pathlib import Path


def random_string():
    letters = string.ascii_lowercase
    result_str = ''.join(random.choice(letters) for _ in range(random.randint(1, 5)))
    return result_str


class PersonalAccountPage:

    credentials = Path(__file__).resolve().parent / "credentials.txt"
    url = "https://bugbank.netlify.app/"

    def __init__(self, page: Page):
        self.page = page
        self.button_exit = self.page.locator(locators_acc.button_exit)
        self.text_balance = self.page.locator(locators_acc.text_balance)
        self.personal_number = self.page.locator(locators_acc.personal_number)
        self.name = self.page.locator(locators_acc.name)
        self.button_transfer = page.locator(locators_acc.button_transfer)
        self.button_pagamentos = self.page.locator(locators_acc.button_pagamentos)
        self.button_extrato = self.page.locator(locators_acc.button_extrato)
        self.button_saque = self.page.locator(locators_acc.button_saque)
        self.field_first_acc_number = self.page.get_by_placeholder(locators_acc.field_first_acc_number)
        self.field_second_acc_number = self.page.get_by_placeholder(locators_acc.field_second_acc_number)
        self.transfer_amount = self.page.get_by_placeholder(locators_acc.transfer_amount)
        self.description = self.page.get_by_placeholder(locators_acc.description)
        self.button_accept_transfer = self.page.get_by_role("button", name="Transferir agora")
        self.message_invalid_transfer = self.page.get_by_text(locators_acc.message_invalid_transfer)
        self.button_fechar = self.page.locator(locators_acc.button_fechar)
        self.message_valid_transfer = self.page.get_by_text(locators_acc.message_valid_transfer)
        self.message_insufficient_funds = self.page.get_by_text(locators_acc.message_insufficient_funds)
        self.message_sum_zero_or_minus = self.page.get_by_text(locators_acc.message_sum_zero_or_minus)
        self.message_invalid_sum = self.page.locator(locators_acc.message_invalid_sum)
        self.button_back_to_personal_account = self.page.locator(locators_acc.button_back_to_personal_account)
        self.balance_in_history = self.page.locator(locators_acc.balance_in_history)
        self.date_transaction = self.page.locator(locators_acc.date_transaction)
        self.type_transaction = self.page.locator(locators_acc.type_transaction)
        self.description_transaction = self.page.locator(locators_acc.description_transaction)
        self.amount_transaction = self.page.locator(locators_acc.amount_transaction)

    def take_credentials(self):
        with self.credentials.open('r') as file:
            text = file.read().strip()
            cred = ast.literal_eval(text)
            return cred

    def create_valid_account(self, email=None, name=None, password=None):
        from pages.main_page_reg import MainPageReg
        main_page_reg = MainPageReg(self.page)
        if email is None:
            email = f'{random_string()}@gmail.com'
            password = random_string()
            name = random_string()
        main_page_reg.input_email(email)
        main_page_reg.input_name(name)
        main_page_reg.input_password_one(password)
        main_page_reg.input_password_two(password)
        main_page_reg.click_button_create_balance()
        main_page_reg.click_button_cadastrar()
        num_acc = main_page_reg.take_num_acc()
        main_page_reg.click_button_accept()
        new_cred = {
            'email': email,
            'password': password,
            'num_acc': num_acc,
            'name': name
        }
        self.credentials.write_text(str(new_cred))
        from pages.main_page_auth import MainPageAuth
        main_page = MainPageAuth(self.page)
        main_page.input_email(email)
        main_page.input_password(password)
        main_page.click_button_acessar()

    @allure.step("Open personal account page (email={email}, password is provided={password is not None})")
    def open_page_personal_account(self, email=None, password=None):
        from pages.main_page_auth import MainPageAuth
        main_page = MainPageAuth(self.page)
        main_page.open_main_page()
        if email and password:
            main_page.input_email(email)
            main_page.input_password(password)
            main_page.click_button_acessar()
            if self.page.url != 'https://bugbank.netlify.app/home':
                pytest.fail('Invalid email or password')
        cred = self.take_credentials()
        if cred is None:
            from pages.main_page_reg import MainPageReg
            main_page_reg = MainPageReg(self.page)
            main_page_reg.click_button_registrar()
            self.create_valid_account()
        else:
            main_page.input_email(cred['email'])
            main_page.input_password(cred['password'])
            main_page.click_button_acessar()
            if self.page.url != 'https://bugbank.netlify.app/home':
                main_page.click_button_fechar()
                from pages.main_page_reg import MainPageReg
                main_page_reg = MainPageReg(self.page)
                main_page_reg.click_button_registrar()
                self.create_valid_account()

    @allure.step("Click 'Exit' button on personal account page")
    def click_button_exit(self):
        self.button_exit.click()

    @allure.step("Take balance in history page")
    def take_balance(self):
        balance = self.text_balance.inner_text()
        balance = balance[18::]
        balance = balance.replace('.', '')
        balance = balance.replace(',', '.')
        balance = float(balance)
        return balance

    @allure.step("Take number of acc in history page")
    def take_num_acc(self):
        num_acc = self.personal_number.inner_text()
        num_acc = num_acc[15::]
        return num_acc

    @allure.step("Take name account")
    def take_name(self):
        self.name.wait_for(state="visible")
        name = self.name.inner_text()
        name = name[4::]
        name = name.replace(',', '')
        return name

    @allure.step("Check personal number account")
    def check_personal_number(self):
        assert self.take_num_acc() == self.take_credentials()['num_acc']

    @allure.step("Check name account")
    def check_name(self):
        if self.take_name() != self.take_credentials()['name']:
            pytest.fail(f'{self.take_name()} != {self.take_credentials()["name"]}')
        else:
            assert self.take_name() == self.take_credentials()['name']

    @allure.step("Click 'Transfer' button on personal account page")
    def click_button_transfer(self):
        self.button_transfer.wait_for(state="visible")
        self.button_transfer.click()

    @allure.step("Click 'Pagamentos' button on personal account page")
    def click_button_pagamentos(self):
        self.button_pagamentos.click()

    @allure.step("Click 'Exit' button on personal account page")
    def click_button_extrato(self):
        self.button_extrato.wait_for(state="visible")
        self.button_extrato.click()

    @allure.step("Click 'Back' button on personal account page")
    def click_button_saque(self):
        self.button_saque.click()

    @allure.step("Input first account number")
    def input_first_account_number(self, first_account_number):
        first_account_number = str(first_account_number).strip()
        self.field_first_acc_number.fill(first_account_number)

    @allure.step("Input second account number")
    def input_second_account_number(self, second_account_number):
        second_account_number = str(second_account_number).strip()
        self.field_second_acc_number.fill(second_account_number)

    @allure.step("Input amount for transfer")
    def input_transfer_amount(self, transfer_amount):
        transfer_amount = str(transfer_amount).strip()
        self.transfer_amount.fill(transfer_amount)

    @allure.step("Input description for transfer")
    def input_description(self, description):
        description = str(description).strip()
        self.description.fill(description)

    @allure.step("Click 'Accept' transfer")
    def click_button_accept_transfer(self):
        self.button_accept_transfer.click()

    @allure.step("Check message invalid transfer")
    def check_message_invalid_transfer(self):
        message = self.message_invalid_transfer.inner_text()
        assert message == 'Conta inválida ou inexistente'

    @allure.step("Click 'Next' after transfer")
    def click_button_fechar(self):
        self.button_fechar.click()

    @allure.step("Check message valid transfer")
    def check_message_valid_transfer(self):
        message = self.message_valid_transfer.inner_text()
        assert message == 'Transferencia realizada com sucesso'

    @allure.step("Check message insufficient transfer")
    def check_message_insufficient_funds(self):
        message = self.message_insufficient_funds.inner_text()
        assert message == "Você não tem saldo suficiente para essa transação"

    @allure.step("Check message sum zero or minus")
    def check_message_sum_zero_or_minus(self):
        message = self.message_sum_zero_or_minus.inner_text()
        assert message == 'Valor da transferência não pode ser 0 ou negativo'

    @allure.step("Check message invalid sum")
    def check_message_invalid_sum(self):
        message = self.message_invalid_sum.nth(2).inner_text()
        assert "transferValue must be a `number` type, but the final value was: `NaN` (cast from the value" in message

    @allure.step("Click 'Back' button to personal account page")
    def click_button_back_to_personal_account(self):
        self.button_back_to_personal_account.click()

    @allure.step("Take balance in history")
    def take_balance_in_history(self):
        balance = self.balance_in_history.inner_text()[3:]
        balance = balance.replace('.', '')
        balance = balance.replace(',', '.')
        balance = float(balance)
        return balance

    @allure.step("Take all transactions in history")
    def take_all_transactions(self):
        all_transactions = list()
        self.date_transaction.first.wait_for(state="visible")
        numb = self.date_transaction.count()
        for transaction in range(numb):
            balance = self.amount_transaction.nth(transaction).inner_text()
            if balance[0] == '-':
                balance = balance[4:]
                balance = balance.replace('.', '')
                balance = balance.replace(',', '.')
                balance = float(balance * -1)
            else:
                balance = balance[3:]
                balance = balance.replace('.', '')
                balance = balance.replace(',', '.')
                balance = float(balance)
            all_transactions.append({
            'date': self.date_transaction.nth(transaction).inner_text(),
            'type': self.type_transaction.nth(transaction).inner_text(),
            'description': self.description_transaction.nth(transaction).inner_text(),
            'amount': balance
            })
        return all_transactions

    @allure.step("Check URL")
    def check_url_page(self):
        return self.page.url
