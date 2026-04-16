from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.add_patient_page import AddPatientPage
from playwright.sync_api import expect
import time

def test_smoke_flow(hospital_page):
    login_page_obj = LoginPage(hospital_page)
    dashboard_page_obj = DashboardPage(hospital_page)
    add_patient_page = AddPatientPage(hospital_page)
    login_page_obj.login("nurse_admin", "clinical2026")

    dashboard_page_obj.click_patients()
    dashboard_page_obj.click_labs()
    dashboard_page_obj.click_pharmacy()
    dashboard_page_obj.click_patients()
    add_patient_page.click_add_patient()

    add_patient_page.fill_patient_details(
        patient_id="12345",
        name="QA test",
        category="ICU",
        status="Stable",
        doctor="Dr. test",
        ward="Ward A"
    )

    dashboard_page_obj.search_patient("QA test")
    expect(hospital_page).to_have_url("https://qahackeru3.netlify.app/")

    expect(hospital_page.locator(".btn-logout")).to_be_visible()

    expect(hospital_page.locator("#dataContainer")).to_contain_text("12345")

    time.sleep(10) 
    dashboard_page_obj.click_logout()
    time.sleep(3)