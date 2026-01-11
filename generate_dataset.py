import pandas as pd
import random

noise_phrases = [
    "",
    "",
    "please check",
    "as soon as possible",
    "user reported issue",
    "needs investigation"
]

it_issues = {
    "High": [
        "Email server down for entire organization",
        "SAP production system not accessible",
        "Network outage impacting multiple teams"
    ],
    "Medium": [
        "VPN not working for multiple users",
        "Application performance degradation",
        "Intermittent network connectivity issues"
    ],
    "Low": [
        "Laptop not starting for single user",
        "Software installation request",
        "Password reset request"
    ]
}

hr_issues = {
    "High": [
        "Payroll not processed for employees",
        "Offer letter errors for multiple candidates"
    ],
    "Medium": [
        "Leave balance mismatch",
        "Attendance system delay"
    ],
    "Low": [
        "Employee ID generation request",
        "HR policy clarification"
    ]
}

finance_issues = {
    "High": [
        "Vendor payment failed for multiple invoices",
        "GST calculation incorrect for filings"
    ],
    "Medium": [
        "Invoice approval pending",
        "Expense reimbursement delayed"
    ],
    "Low": [
        "Budget report access request",
        "Finance data clarification"
    ]
}

departments = ["IT", "HR", "Finance"]
impacts = ["Low", "Medium", "High"]

data = []

for _ in range(1500):
    department = random.choice(departments)
    impact = random.choice(impacts)

    # Decide priority (with uncertainty)
    if impact == "High":
        priority = random.choice(["High", "Medium"])
    elif impact == "Medium":
        priority = random.choice(["Medium", "Low"])
    else:
        priority = random.choice(["Low", "Medium"])

    # Add noise
    noise = random.choice(noise_phrases)

    # Pick base description
    if department == "IT":
        base_desc = random.choice(it_issues[priority])
    elif department == "HR":
        base_desc = random.choice(hr_issues[priority])
    else:
        base_desc = random.choice(finance_issues[priority])

    # 30% ambiguity
    if random.random() < 0.3:
        random_priority = random.choice(["Low", "Medium", "High"])
        if department == "IT":
            base_desc = random.choice(it_issues[random_priority])
        elif department == "HR":
            base_desc = random.choice(hr_issues[random_priority])
        else:
            base_desc = random.choice(finance_issues[random_priority])

    description = f"{base_desc} {noise}".strip()

    # SLA breach
    if priority == "High":
        sla_breach = 1
    elif priority == "Medium":
        sla_breach = random.choice([0, 1])
    else:
        sla_breach = 0

    data.append([
        description,
        department,
        impact,
        priority,
        sla_breach
    ])

df = pd.DataFrame(data, columns=[
    "description",
    "department",
    "impact",
    "priority",
    "sla_breach"
])

df.to_csv("cases.csv", index=False)

print("Dataset created successfully!")
print("Rows:", len(df))
