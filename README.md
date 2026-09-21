# DC Circuit Analyzer

A Python program that analyzes DC circuits made of resistors connected in series and parallel. Describe a circuit in a JSON file, and the program computes its equivalent resistance and the voltage, current, and power of every component.

> **Note:** This was my first circuit-analysis project. Its successor, [mna-circuit-simulator](https://github.com/Hoseini-Mohsen/mna-circuit-simulator), uses Modified Nodal Analysis (MNA) to analyze arbitrary circuit topologies, not only series/parallel networks. New development happens there.

## Features

- Equivalent resistance of any nested combination of series and parallel resistors
- Voltage, current, and power for every resistor and every sub-network
- Supports an ideal voltage source or an ideal current source
- Circuits are described in JSON and results are saved as JSON
- Input validation: numeric values, positive resistances, and at least two components in every series/parallel group

## Requirements

- Python 3.10 or newer
- No external dependencies (standard library only)

## Usage

```bash
git clone https://github.com/Hoseini-Mohsen/DC-Circuit-Analyzer.git
cd DC-Circuit-Analyzer
python main.py
```

The program asks for the path to a your circuit file:

```
For example enter address of the file: examples/circuit_input.json
Output saved to circuit_output.json
```

The results are written to `circuit_output.json` in the current directory. Run the program from the repository root so that the `src` package can be found.

## Input Format

A circuit file has three fields:

| Field | Description |
| --- | --- |
| `source_type` | `"VoltageSource"` or `"CurrentSource"` |
| `source_value` | Source value in volts or amperes |
| `connections` | The circuit itself, described as a tree of nodes |

Each node in `connections` is one of:

| Node `type` | Fields | Description |
| --- | --- | --- |
| `Resistor` | `value` (ohms, must be positive), `name` (optional, default `"R"`) | A single resistor |
| `Series` | `components` (list of at least 2 nodes) | Components connected in series |
| `Parallel` | `components` (list of at least 2 nodes) | Components connected in parallel |

`Series` and `Parallel` nodes can contain each other, so you can describe any circuit that reduces to series and parallel combinations.

## Example

A 12 V source drives resistor `R1` (4 Ω) in series with `R2` and `R3` (4 Ω each) connected in parallel.

**Input**

```json
{
  "source_type": "VoltageSource",
  "source_value": 12,
  "connections": {
    "type": "Series",
    "components": [
      {"type": "Resistor", "name": "R1", "value": 4},
      {
        "type": "Parallel",
        "components": [
          {"type": "Resistor", "name": "R2", "value": 4},
          {"type": "Resistor", "name": "R3", "value": 4}
        ]
      }
    ]
  }
}
```

**Output** (`circuit_output.json`)

```json
{
    "source": "VoltageSource(voltage=12V)",
    "equivalent_resistance": 6.0,
    "circuit_analysis": {
        "Connection_Type": "Series",
        "Voltage": 12,
        "Current": 2.0,
        "Power": 24.0,
        "components": [
            {"Name": "R1", "Voltage": 8.0, "Current": 2.0, "Power": 16.0},
            {
                "Connection_Type": "Parallel",
                "Voltage": 4.0,
                "Current": 2.0,
                "Power": 8.0,
                "components": [
                    {"Name": "R2", "Voltage": 4.0, "Current": 1.0, "Power": 4.0},
                    {"Name": "R3", "Voltage": 4.0, "Current": 1.0, "Power": 4.0}
                ]
            }
        ]
    }
}
```

(The real file is written with one field per line; it is shortened here for readability.)

## How It Works

The circuit is modeled as a tree of `Resistor`, `Series`, and `Parallel` objects. Each node computes its equivalent resistance recursively. The analysis then walks down the tree:

- The source value is applied to the root node.
- In a **series** group, the same current flows through every child, and each child's voltage is found from that current.
- In a **parallel** group, the same voltage appears across every child, and each child's current is found from that voltage.

## Project Structure

```
DC-Circuit-Analyzer/
├── docs/            # Notes and documentation
├── examples/        # Example circuits
├── src/
│   ├── circuit.py     # Circuit class: source, JSON loading, analysis
│   └── components.py  # Resistor, sources, Series, Parallel
└── main.py          # Command-line entry point
```

## Limitations

- Only circuits that reduce to series and parallel combinations are supported. Circuits such as a Wheatstone bridge cannot be solved this way.
- DC analysis only, with resistors and a single ideal source.

For arbitrary topologies, use [mna-circuit-simulator](https://github.com/Hoseini-Mohsen/mna-circuit-simulator).
