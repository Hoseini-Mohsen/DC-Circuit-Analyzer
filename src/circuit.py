from typing import Any

from src.components import (
    Connections,
    CurrentSource,
    Parallel,
    Resistor,
    Series,
    VoltageSource,
)


class Circuit:
    def __init__(
        self,
        source: VoltageSource | CurrentSource,
        connections: Resistor | Series | Parallel,
    ) -> None:
        if not isinstance(source, (VoltageSource, CurrentSource)):
            raise TypeError("Source must be a VoltageSource or CurrentSource!")
        elif not isinstance(connections, (Resistor, Connections)):
            raise TypeError("Connections must be Resistor or Series or Parallel!")

        self.source = source
        self.connections = connections

    def equivalent_resistance(self) -> float:
        return self.connections.equivalent_resistance()

    def analyze(self) -> dict[str, Any]:
        if isinstance(self.source, VoltageSource):
            results = self.connections.analyze(voltage=self.source.voltage)
        else:
            results = self.connections.analyze(current=self.source.current)

        return {
            "source": repr(self.source),
            "equivalent_resistance": self.equivalent_resistance(),
            "circuit_analysis": results,
        }

    @classmethod
    def _build_connection(cls, data: dict[str, Any]):
        conn_type = data["type"]

        if conn_type == "Resistor":
            return Resistor(data["value"], data.get("name", "R"))

        elif conn_type in ("Series", "Parallel"):
            # We recursively process each component and store it in a list.
            sub_components = [
                cls._build_connection(comp) for comp in data["components"]
            ]
            
            # Based on the type, we call the corresponding class.
            if conn_type == "Series":
                return Series(*sub_components)
            else:
                return Parallel(*sub_components)

        else:
            raise ValueError(f"Unknown connection type: {conn_type}")

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Circuit":
        if data["source_type"] == "VoltageSource":
            source = VoltageSource(data["source_value"])
        elif  data["source_type"] == "CurrentSource":
            source = CurrentSource(data["source_value"])
        else:
            raise ValueError(f"Unknown source type: {data['source_type']}")
        
        connections = cls._build_connection(data["connections"])

        return cls(source, connections)