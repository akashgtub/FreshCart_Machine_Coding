class Customer_Detail_Validation:
    def validate(self,lst):
        if len(lst[1])!=10:
            raise ValueError("Enter a Valid Mobile Number")
        if "@gmail.com" not in lst[2]:
            raise ValueError("Enter a Valid Gmail ID")
