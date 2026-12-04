class EmployeeSalary:
    hourly_payment = 400

    def __init__(self, name, rest_days, hours=None, email=None):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(cls, rest_days, hours=None):    
        if hours is None:
            return (7 - rest_days) * 8
        else:
            return cls(name=None, rest_days=rest_days, hours=hours)

    def get_email(self):
        if self.email is None:
            return f"{self.name}@email.com" 
        else:
            return self.email

    @classmethod
    def set_hourly_payment(cls, new_value):
        cls.hourly_payment = new_value 
        return cls

    @classmethod
    def salary(cls, hours):
        return hours * cls.hourly_payment    