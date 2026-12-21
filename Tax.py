class Tax:
    @staticmethod
    def calculate_tax(income):
        tax = 0
        if income <= 150000:
            tax = 0
        elif income <= 300000:
            tax = (income - 150000) * 0.05
        elif income <= 500000:
            tax = 7500 + (income - 300000) * 0.10
        elif income <= 750000:
            tax = 27500 + (income - 500000) * 0.15
        elif income <= 1000000:
            tax = 65000 + (income - 750000) * 0.20
        elif income <= 2000000:
            tax = 115000 + (income - 1000000) * 0.25
        elif income <= 5000000:
            tax = 365000 + (income - 2000000) * 0.30
        else:
            tax = 1265000 + (income - 5000000) * 0.35
        return tax