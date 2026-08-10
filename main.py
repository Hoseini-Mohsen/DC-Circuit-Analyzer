import json
from pathlib import Path

from src.circuit import Circuit


def main() -> None:
    file_path = Path(input("Enter address of the file: ").strip("'\""))

    while not file_path.is_file():
        print(f"Error: File '{file_path}' does not exist or is not a valid file.")
        file_path = Path(input("Enter address of the file: ").strip("'\""))

    with open(file_path, "r", encoding="utf-8") as input_file:
        circuit_data = json.load(input_file)
        circuit = Circuit.from_dict(circuit_data)
        output = circuit.analyze()

    with open("circuit_output.json", "w") as output_file:
        json.dump(output, output_file, indent=4)

if __name__ == "__main__":
    main()
    print("Output saved to circuit_output.json")