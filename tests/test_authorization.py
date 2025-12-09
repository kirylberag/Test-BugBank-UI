import pytest


def test_login_both_empty(main_page_auth):
    main_page_auth.open_main_page()
    main_page_auth.input_email('')
    main_page_auth.input_password('')
    main_page_auth.click_button_acessar()
    main_page_auth.check_message_empty_field_email()
    main_page_auth.check_message_empty_field_password()

def test_login_empty_email(main_page_auth):
    main_page_auth.open_main_page()
    main_page_auth.input_email('')
    main_page_auth.input_password('123456')
    main_page_auth.click_button_acessar()
    main_page_auth.check_message_empty_field_email()

def test_login_empty_password(main_page_auth):
    main_page_auth.open_main_page()
    main_page_auth.input_email('asd@asd.com')
    main_page_auth.input_password('')
    main_page_auth.click_button_acessar()
    main_page_auth.check_message_empty_field_password()

def test_login_wrong_password(main_page_auth):
    main_page_auth.open_main_page()
    main_page_auth.input_email('blablabla123@gmail.com')
    main_page_auth.input_password('wrongpass')
    main_page_auth.click_button_acessar()
    main_page_auth.check_message_invalid_auth()

def test_login_unregistered_user(main_page_auth):
    main_page_auth.open_main_page()
    main_page_auth.input_email('11112222233333444455556@gmail.com')
    main_page_auth.input_password('wrongggggggggggggg')
    main_page_auth.click_button_acessar()
    main_page_auth.check_message_invalid_auth()

@pytest.mark.parametrize("email, name, password", [
    ("test@test.com", "test", "test"),
    (" test@test.com  ", "test", "  test  ")
])
def test_login_success(main_page_auth, personal_account_page, email, name, password):
    main_page_auth.register_user(email, name, password)
    main_page_auth.input_email(email)
    main_page_auth.input_password(password)
    main_page_auth.click_button_acessar()
    personal_account_page.check_name()
    personal_account_page.check_personal_number()

def test_login_email_case_insensitive(
        main_page_auth, personal_account_page,
        email='TEST@test.COM',
        name='test',
        password='TEst'
):
    main_page_auth.register_user(email.lower(), name, password.lower())
    main_page_auth.input_email(email)
    main_page_auth.input_password(password)
    main_page_auth.click_button_acessar()
    main_page_auth.check_message_invalid_auth()
