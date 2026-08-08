from abc import ABC, abstractmethod


# Component classes and sub classes
class Component(ABC):
    @abstractmethod
    def __repr__(self):
        pass


class Resistor(Component):
    def __init__(self, resistance: int | float, name: str = "R"):
        if not isinstance(resistance, (int, float)):
            raise TypeError("Resistance must be a number.")
        if resistance <= 0:
            raise ValueError("Invalid value for resistance!")
        self.resistance = resistance
        self.name = name

    def equivalent_resistance(self):
        return self.resistance

    # calculation the voltage, current and power
    def analyze(self, voltage=None, current=None):
        if current is not None and voltage is None:
            voltage = current * self.resistance
        elif voltage is not None and current is None:
            current = voltage / self.resistance
        elif current is None and voltage is None:
            raise ValueError("Must provide either voltage or current!")

        power = voltage * current
        return {"Name": self.name, "Voltage": voltage, "Current": current, "Power": power}

    def __repr__(self):
        return f"Resistor(name={self.name}, resistance={self.resistance}Ω)"


class VoltageSource(Component):
    def __init__(self, voltage):
        if not isinstance(voltage, (int, float)):
            raise TypeError("Voltage must be a number.")
        self.voltage = voltage

    def __repr__(self):
        return f"VoltageSource(voltage={self.voltage}V)"


class CurrentSource(Component):
    def __init__(self, current):
        if not isinstance(current, (int, float)):
            raise TypeError("Current must be a number.")
        self.current = current

    def __repr__(self):
        return f"CurrentSource(Current={self.current}A)"


# Connections classes and sub classes
class Connections(ABC):
    def __init__(self, *args):
        if len(args) < 2:
            raise ValueError("A connection needs at least 2 components.")

        for arg in args:
            if not isinstance(arg, (Resistor, Connections)):
                raise TypeError("Invalid inputs.")
        self.components = args

    @abstractmethod
    def equivalent_resistance(self):
        pass


class Series(Connections):
    def equivalent_resistance(self):
        sum_resistance = 0
        for resistance in self.components:
            sum_resistance += resistance.equivalent_resistance()
        return sum_resistance

    # calculation the voltage, current and power
    def analyze(self, voltage=None, current=None):
        req = self.equivalent_resistance()

        if voltage is None and current is not None:
            voltage = current * req
        elif current is None and voltage is not None:
            current = voltage / req
        elif current is None and voltage is None:
            raise ValueError("Must provide either voltage or current!")

        power = voltage * current
        components_results = []

        for component in self.components:
            res = component.analyze(current=current)
            components_results.append(res)

        return {
            "Connection_Type": self.__class__.__name__,
            "Voltage": voltage,
            "Current": current,
            "Power": power,
            "components": components_results,
        }


class Parallel(Connections):
    def equivalent_resistance(self):
        result = 0
        for resistance in self.components:
            result += 1 / resistance.equivalent_resistance()
        eq_resistance = 1 / result
        return eq_resistance

    # calculation the voltage, current and power
    def analyze(self, voltage=None, current=None):
        req = self.equivalent_resistance()

        if current is None and voltage is not None:
            current = voltage / req
        elif voltage is None and current is not None:
            voltage = current * req
        elif current is None and voltage is None:
            raise ValueError("Must provide either voltage or current!")

        power = voltage * current
        components_results = []

        for component in self.components:
            res = component.analyze(voltage=voltage)
            components_results.append(res)

        return {
            "Connection_Type": self.__class__.__name__,
            "Voltage": voltage,
            "Current": current,
            "Power": power,
            "components": components_results,
        }