"""
TP 6 - Practical Work 3.7.1: Adapter Pattern (Book p. 83)

Q1 - Pattern Analysis & Advantages:
- The Adapter pattern converts the interface of an existing class (Adaptee) into
  another interface expected by clients (Target), without modifying the original class.
- Advantages:
  1. Reusability: Legacy or third-party classes can be reused without rewriting them.
  2. Open/Closed Principle: New adapters can be introduced without breaking existing code.
  3. Single Responsibility: Data conversion logic is isolated in the adapter class.
  4. Loose Coupling: Client code depends only on the target interface.
"""

from abc import ABC, abstractmethod


# --- Base Example from Book (p. 83) ---
class Person:
    def __init__(self, nom: str, prenom: str):
        self.nom = nom
        self.prenom = prenom

    def get_nom(self) -> str:
        return self.nom

    def get_prenom(self) -> str:
        return self.prenom


class Personne:
    def __init__(self, nom_complet: str):
        self.nom_complet = nom_complet

    def get_nom_complet(self) -> str:
        return self.nom_complet


class PersonAdapter(Personne):
    """Adapts Person(nom, prenom) to the Personne(nom_complet) interface."""

    def __init__(self, person: Person):
        super().__init__(f"{person.get_nom()}-{person.get_prenom()}")


# --- Q2: Date Format Adapters (YYYY/MM/DD -> MM/DD/YYYY and DD/MM/YYYY) ---
class MachineDate:
    """Adaptee: stores a date in machine format YYYY/MM/DD."""

    def __init__(self, date_str: str):
        parts = date_str.split("/")
        if len(parts) != 3:
            raise ValueError("Expected date format YYYY/MM/DD")
        self._date_str = date_str

    def get_machine_date(self) -> str:
        return self._date_str


class DateDisplay(ABC):
    """Target interface expected by client display code."""

    @abstractmethod
    def format_date(self) -> str:
        pass


class MMDDYYYYAdapter(DateDisplay):
    """Adapts MachineDate (YYYY/MM/DD) to MM/DD/YYYY."""

    def __init__(self, machine_date: MachineDate):
        self._machine_date = machine_date

    def format_date(self) -> str:
        year, month, day = self._machine_date.get_machine_date().split("/")
        return f"{month}/{day}/{year}"


class DDMMYYYYAdapter(DateDisplay):
    """Adapts MachineDate (YYYY/MM/DD) to DD/MM/YYYY."""

    def __init__(self, machine_date: MachineDate):
        self._machine_date = machine_date

    def format_date(self) -> str:
        year, month, day = self._machine_date.get_machine_date().split("/")
        return f"{day}/{month}/{year}"


def display_date(date_obj: DateDisplay) -> None:
    print("Formatted date:", date_obj.format_date())


if __name__ == "__main__":
    print("=== Base Example: Person -> Personne ===")
    p = Person("Benali", "Wafa")
    adapted_person = PersonAdapter(p)
    print("Full name:", adapted_person.get_nom_complet())

    print("\n=== Q2: Date Adapters ===")
    machine_date = MachineDate("2026/12/10")
    print("Machine format (YYYY/MM/DD):", machine_date.get_machine_date())

    us_adapter = MMDDYYYYAdapter(machine_date)
    eu_adapter = DDMMYYYYAdapter(machine_date)

    print("MM/DD/YYYY -> ", end="")
    display_date(us_adapter)

    print("DD/MM/YYYY -> ", end="")
    display_date(eu_adapter)
