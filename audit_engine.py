class AuditSystem:

    def password_check(self, password):

        if len(password) < 8:
            return False

        upper = any(c.isupper() for c in password)
        digit = any(c.isdigit() for c in password)
        special = any(not c.isalnum() for c in password)

        return upper and digit and special

    def firewall_check(self):

        answer = input("Is Firewall Enabled? (y/n): ").lower()

        return answer == "y"

    def antivirus_check(self):

        answer = input("Is Antivirus Installed? (y/n): ").lower()

        return answer == "y"

    def updates_check(self):

        answer = input("Is System Updated? (y/n): ").lower()

        return answer == "y"