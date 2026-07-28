from audit_engine import AuditSystem
from utils import calculate_score, security_status


def main():

    print("=" * 50)
    print("SYSTEM SECURITY AUDIT")
    print("=" * 50)

    audit = AuditSystem()

    password = input("\nEnter your password: ")

    results = {

        "Strong Password":
        audit.password_check(password),

        "Firewall Enabled":
        audit.firewall_check(),

        "Antivirus Installed":
        audit.antivirus_check(),

        "System Updated":
        audit.updates_check()

    }

    score = calculate_score(results)

    status = security_status(score)

    print("\nAudit Report")
    print("-" * 50)

    for item, result in results.items():

        if result:
            print(f"{item:<25} PASS")
        else:
            print(f"{item:<25} FAIL")

    print("-" * 50)

    print(f"Security Score : {score}/100")
    print(f"Overall Status : {status}")

    print("\nRecommendations")

    if not results["Strong Password"]:
        print("- Use a stronger password.")

    if not results["Firewall Enabled"]:
        print("- Enable the firewall.")

    if not results["Antivirus Installed"]:
        print("- Install or activate antivirus.")

    if not results["System Updated"]:
        print("- Update your operating system.")

    print("=" * 50)


if __name__ == "__main__":
    main()