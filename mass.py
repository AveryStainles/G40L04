class MassLessThanZeroException(BaseException):  
    pass


class UnitNotDefinedException(BaseException):
    pass


class Mass:    
    _conversion = {
        'mg': 0.000001,
        'g': 0.001,
        'kg': 1,
        'lb': 0.453592,
        'oz': 0.02835,
        'stone': 6.35029
    }

    def __init__(self, value: float, unit: str = 'kg'):
        if not isinstance(value, (int,float)):
            raise ValueError("Value must be a number")
        elif value < 0:
            raise MassLessThanZeroException("Value must be positive")
        elif unit not in Mass._conversion.keys():
            raise UnitNotDefinedException("Unit cannot be used")
        
        self._value = value
        self._unit = unit


    def get_value(self):
        return self._value


    def set_value(self, value):
        self._value = value


    def get_unit(self):
        return self._unit


    def set_unit(self, unit):
        self._unit = unit


    value = property(get_value, set_value)
    unit = property(get_unit, set_unit)


    def convert_to_kg(self):
        return self.value * Mass._conversion[self.unit]
    

    def __add__(self, other):
        if isinstance(other,(int,float)):
            #Adding a constant in kg
            sum = self.convert_to_kg() + other
        else:
            sum = self.convert_to_kg() + other.convert_to_kg()
        return Mass(sum/ Mass._conversion[self.unit], self.unit)
    

    def __iadd__(self, other):
        return self + other


    def __radd__(self, other):
        return self + other
    

    def __sub__(self, other):
        if isinstance(other,(int,float)):
            #Subtracting a constant in kg
            sum = self.convert_to_kg() - other
        else:
            sum = self.convert_to_kg() - other.convert_to_kg()
        return Mass(0, self.unit) if (sum < 0) else Mass(sum/ Mass._conversion[self.unit], self.unit)
    

    def __isub__(self, other):
        return self - other


    def __rsub__(self, other):
        return self - other
    

    def __lt__(self, other):
        return self.convert_to_kg() < other.convert_to_kg()


    def __gt__(self, other):
        return self.convert_to_kg() > other.convert_to_kg()


    def __eq__(self, other):
        return (abs(self.convert_to_kg() - other.convert_to_kg()) < 0.01)


    def __str__(self):
        return f"{self.convert_to_kg():.2f} kg"
    

    def __repr__(self):
        return f"Mass({self.value:.2f}, {self.unit})"
