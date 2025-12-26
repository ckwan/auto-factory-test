## Objective
Implement a function `sort(width, height, length, mass)` to dispatch packages to the correct stack based on their volume and mass.

### Rules
- **Bulky**: volume ≥ 1,000,000 cm³ or any dimension ≥ 150 cm
- **Heavy**: mass ≥ 20 kg
- **Package Stacks**:
  - `STANDARD`: not bulky and not heavy
  - `SPECIAL`: either bulky or heavy
  - `REJECTED`: both bulky and heavy

## Usage

```Download the main.py file
 - run python3 main.py or python main.py
