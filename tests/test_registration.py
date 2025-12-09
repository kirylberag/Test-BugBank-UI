def test_reg_empty_email(main_page_reg):
    main_page_reg.open_page_reg()
    main_page_reg.input_email('')
    main_page_reg.input_name('Nickname')
    main_page_reg.input_password_one('Password')
    main_page_reg.input_password_two('Password')
    main_page_reg.click_button_cadastrar()
    main_page_reg.check_message_empty_field_email()

def test_reg_invalid_format_email(main_page_reg):
    main_page_reg.open_page_reg()
    main_page_reg.input_email('email.email')
    main_page_reg.input_name('Nickname')
    main_page_reg.input_password_one('Password')
    main_page_reg.input_password_two('Password')
    main_page_reg.click_button_cadastrar()
    main_page_reg.check_meassage_invalid_email()

def test_reg_empty_name(main_page_reg):
    main_page_reg.open_page_reg()
    main_page_reg.input_email('email@email.com')
    main_page_reg.input_name('')
    main_page_reg.input_password_one('Password')
    main_page_reg.input_password_two('Password')
    main_page_reg.click_button_cadastrar()
    main_page_reg.check_message_empty_name()

def test_reg_empty_password_one(main_page_reg):
    main_page_reg.open_page_reg()
    main_page_reg.input_email('email@email.com')
    main_page_reg.input_name('Nickname')
    main_page_reg.input_password_one('')
    main_page_reg.input_password_two('Password')
    main_page_reg.click_button_cadastrar()
    main_page_reg.check_message_empty_field_password_one()

def test_reg_empty_password_two(main_page_reg):
    main_page_reg.open_page_reg()
    main_page_reg.input_email('email@email.com')
    main_page_reg.input_name('Nickname')
    main_page_reg.input_password_one('Password')
    main_page_reg.input_password_two('')
    main_page_reg.click_button_cadastrar()
    main_page_reg.check_message_empty_field_password_two()

def test_reg_different_password(main_page_reg):
    main_page_reg.open_page_reg()
    main_page_reg.input_email('email@email.com')
    main_page_reg.input_name('Nickname')
    main_page_reg.input_password_one('Password')
    main_page_reg.input_password_two('Password123')
    main_page_reg.click_button_cadastrar()
    main_page_reg.check_invalid_reg_message()

def test_valid_registration(main_page_reg):
    main_page_reg.open_page_reg()
    main_page_reg.input_email('test@test.com')
    main_page_reg.input_name('test')
    main_page_reg.input_password_one('Test')
    main_page_reg.input_password_two('Test')
    main_page_reg.click_button_cadastrar()
    main_page_reg.check_valid_reg_message()

def test_registration_with_balance(main_page_reg, main_page_auth, personal_account_page):
    main_page_reg.open_page_reg()
    main_page_reg.input_email('test@test.com')
    main_page_reg.input_name('test')
    main_page_reg.input_password_one('Test')
    main_page_reg.input_password_two('Test')
    main_page_reg.click_button_create_balance()
    main_page_reg.click_button_cadastrar()
    main_page_reg.click_button_accept()
    main_page_auth.input_email('test@test.com')
    main_page_auth.input_password('Test')
    main_page_auth.click_button_acessar()
    assert personal_account_page.take_balance() == 1000.0

def test_registration_without_balance(main_page_reg, main_page_auth, personal_account_page):
    main_page_reg.open_page_reg()
    main_page_reg.input_email('test@test.com')
    main_page_reg.input_name('test')
    main_page_reg.input_password_one('Test')
    main_page_reg.input_password_two('Test')
    main_page_reg.click_button_cadastrar()
    main_page_reg.click_button_accept()
    main_page_auth.input_email('test@test.com')
    main_page_auth.input_password('Test')
    main_page_auth.click_button_acessar()
    assert personal_account_page.take_balance() == 0
