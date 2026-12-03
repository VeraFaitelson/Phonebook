"""Tests for editing existing contact fields"""

import logging
import allure
import pytest

from pages.add_contact_page import ContactPage
from pages.contacts_page import ContactsPage
from utils.data_generator import fake, generate_contact

logger = logging.getLogger(__name__)


@allure.feature("Contacts Management")
@allure.story("Edit Contact")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Edit contact's first name")
def test_edit_contact_name_field(authenticated):
    """Verify updating a contact's first name"""
    contact_page = ContactPage(authenticated)
    contacts_page = ContactsPage(authenticated)

    contact = generate_contact()
    contact_page.create_contact_steps(contact)
    new_name = fake.first_name()

    contacts_page.open_contact_details_card(contact.phone)
    contacts_page.open_edit_mode()
    contacts_page.set_edit_mode(contacts_page.EDIT_NAME_INPUT, new_name)
    contacts_page.submit_edit()

    with allure.step(f"Verify contact's first name is updated to '{new_name}'"):
        assert contacts_page.contact_name() == new_name


@allure.feature("Contacts Management")
@allure.story("Edit Contact")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Edit contact's last name")
def test_edit_contact_last_name_field(authenticated):
    """Verify updating a contact's last name"""
    contact_page = ContactPage(authenticated)
    contacts_page = ContactsPage(authenticated)

    contact = generate_contact()
    contact_page.create_contact_steps(contact)
    new_last_name = fake.last_name()

    contacts_page.open_contact_details_card(contact.phone)
    contacts_page.open_edit_mode()
    contacts_page.set_edit_mode(contacts_page.EDIT_LAST_NAME_INPUT, new_last_name)
    contacts_page.submit_edit()

    with allure.step(f"Verify contact's last name is updated to '{new_last_name}'"):
        assert contacts_page.contact_last_name() == new_last_name


@allure.feature("Contacts Management")
@allure.story("Edit Contact")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Edit contact's phone number")
def test_edit_contact_phone_field(authenticated):
    """Verify updating a contact's phone number"""
    contact_page = ContactPage(authenticated)
    contacts_page = ContactsPage(authenticated)

    contact = generate_contact()
    contact_page.create_contact_steps(contact)
    new_phone = fake.numerify(text="050#######")

    logger.info("Updating contact phone: %s -> %s", contact.phone, new_phone)
    contacts_page.open_contact_details_card(contact.phone)
    contacts_page.open_edit_mode()
    contacts_page.set_edit_mode(contacts_page.EDIT_PHONE_INPUT, new_phone)
    contacts_page.submit_edit()

    with allure.step(f"Verify contact card with updated phone '{new_phone}' is visible"):
        assert contacts_page.contact_cards_visible(new_phone)


@allure.feature("Contacts Management")
@allure.story("Edit Contact")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Edit contact's email address")
def test_edit_contact_email_field(authenticated):
    """Verify updating a contact's email address"""
    contact_page = ContactPage(authenticated)
    contacts_page = ContactsPage(authenticated)

    contact = generate_contact()
    contact_page.create_contact_steps(contact)
    new_email = fake.unique.email()

    contacts_page.open_contact_details_card(contact.phone)
    contacts_page.open_edit_mode()
    contacts_page.set_edit_mode(contacts_page.EDIT_EMAIL_INPUT, new_email)
    contacts_page.submit_edit()

    with allure.step(f"Verify contact's email is updated to '{new_email}'"):
        assert contacts_page.contact_email() == new_email


@allure.feature("Contacts Management")
@allure.story("Edit Contact")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Edit contact's address")
def test_edit_contact_address_field(authenticated):
    """Verify updating a contact's address"""
    contact_page = ContactPage(authenticated)
    contacts_page = ContactsPage(authenticated)

    contact = generate_contact()
    contact_page.create_contact_steps(contact)
    new_address = fake.street_address()

    contacts_page.open_contact_details_card(contact.phone)
    contacts_page.open_edit_mode()
    contacts_page.set_edit_mode(contacts_page.EDIT_ADDRESS_INPUT, new_address)
    contacts_page.submit_edit()

    with allure.step(f"Verify contact's address is updated to '{new_address}'"):
        assert contacts_page.contact_address() == new_address


@allure.feature("Contacts Management")
@allure.story("Edit Contact")
@allure.severity(allure.severity_level.MINOR)
@allure.title("Edit contact's description (Known UI bug)")
@pytest.mark.xfail(reason="Known UI bug: editing description displays 'Description: [object Undefined]'")
def test_edit_contact_description_field(authenticated):
    """Verify updating a contact's description"""
    contact_page = ContactPage(authenticated)
    contacts_page = ContactsPage(authenticated)

    contact = generate_contact()
    contact_page.create_contact_steps(contact)
    new_description = fake.sentence(nb_words=4)

    contacts_page.open_contact_details_card(contact.phone)
    contacts_page.open_edit_mode()
    contacts_page.set_edit_mode(contacts_page.EDIT_DESCRIPTION_INPUT, new_description)
    contacts_page.submit_edit()

    with allure.step(f"Verify contact's description is updated to '{new_description}'"):
        assert contacts_page.contact_description() == new_description
