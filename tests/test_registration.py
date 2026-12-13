from pages.registration_page import RegistrationPage
from faker import Faker
from models.user import User

fake = Faker()

INVALID_EMAIL = "invalid_emailgmail.com"
def test_register_success(driver):
    registration_page = RegistrationPage(driver)

    user = User(
        email = fake.email(),
        first_name = fake.first_name(),
        last_name = fake.last_name(),
        password = fake.password(length=12),
    )

    registration_page.open_registration_page()

    registration_page.select_male_gender()
    registration_page.fill_first_name(user.first_name)
    registration_page.fill_last_name(user.last_name)
    registration_page.fill_email(user.email)
    registration_page.fill_password(user.password)
    registration_page.fill_confirm_password(user.password)
    registration_page.click(registration_page.REGISTRATION_BTN)

    assert registration_page.is_registered()

def test_register_unsuccessful(driver):
    registration_page = RegistrationPage(driver)

    registration_page.open_registration_page()

    user = User(
        email = INVALID_EMAIL,
        first_name = fake.first_name(),
        last_name = fake.last_name(),
        password = fake.password(length=12),
    )

    registration_page.select_male_gender()
    registration_page.fill_first_name(user.first_name)
    registration_page.fill_last_name(user.last_name)
    registration_page.fill_email(user.email)
    registration_page.fill_password(user.password)
    registration_page.fill_confirm_password(user.password)
    registration_page.click(registration_page.REGISTRATION_BTN)

    assert registration_page.is_registered() is False