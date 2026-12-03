"""Tests for removing contacts from the list"""
import logging
import allure

from pages.contacts_page import ContactsPage

logger = logging.getLogger(__name__)


@allure.feature("Contacts Management")
@allure.story("Remove Contact")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Remove a single contact from the list")
def test_remove_single_contact(ensure_min_contacts):
    """Verify removing a single contact decreases the list count by one"""
    contacts_page = ContactsPage(ensure_min_contacts)

    contacts_page.open_contacts_list()
    initial_count = contacts_page.get_contact_cards_number()
    logger.info("Initial contact cards count: %s", initial_count)

    contacts_page.open_first_contact()
    contacts_page.remove_contact()

    with allure.step(f"Verify contact cards count decreased from {initial_count} to {initial_count - 1}"):
        assert contacts_page.get_contact_cards_number() == initial_count - 1


@allure.feature("Contacts Management")
@allure.story("Remove Contact")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Remove all contacts from the list")
def test_remove_all_contacts(ensure_min_contacts):
    """Verify removing all contacts leaves the contacts list empty"""
    contacts_page = ContactsPage(ensure_min_contacts)

    contacts_page.open_contacts_list()
    contacts_page.remove_all_contacts()

    with allure.step("Verify contacts list is completely empty (0 cards)"):
        assert contacts_page.get_contact_cards_number() == 0
