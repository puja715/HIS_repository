from Registration_module.models import Application

def check_eligibility(application):

    citizen = application.citizen
    plan = application.plan

    if not plan.status:
        return "REJECTED", "Plan inactive"

    if citizen.income > plan.max_income:
        return "REJECTED", "Income exceeds limit"

    if citizen.age < plan.min_age or citizen.age > plan.max_age:
        return "REJECTED", "Age not eligible"

    if citizen.property_limit > plan.max_property:
        return "REJECTED", "Property too high"

    if citizen.children_count < plan.min_children:
        return "REJECTED", "Children requirement not met"

    return Application.APPROVED, "Eligible"
