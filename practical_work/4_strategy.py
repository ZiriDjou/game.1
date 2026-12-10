"""
TP 6 - Practical Work 3.7.4: Behavioral Strategy Pattern (Book p. 88)

Includes:
- Q1: Transition between years of study in Bachelor's and Master's degrees
  (average, necessary credits, required units)
- Q2: Bank credit procedure with interest vs. without interest
"""

from abc import ABC, abstractmethod


# --- Q1: Academic Year Transition Strategies ---
class TransitionStrategy(ABC):
    @abstractmethod
    def evaluate(self, average: float, credits: int, required_units_passed: bool) -> str:
        pass


class BachelorTransitionStrategy(TransitionStrategy):
    """
    Bachelor (Licence LMD):
    - Pass directly if annual average >= 10/20 (60 credits acquired)
    - Pass with debt (Ajourné Admis / Dette) if credits >= 45 and required units passed
    - Otherwise repeat year
    """

    def evaluate(self, average: float, credits: int, required_units_passed: bool) -> str:
        if average >= 10.0:
            return "Bachelor: ADMITTED to next year (average >= 10)."
        if credits >= 45 and required_units_passed:
            return "Bachelor: ADMITTED WITH DEBT (credits >= 45 & required units passed)."
        return "Bachelor: REPEAT YEAR (insufficient average/credits/required units)."


class MasterTransitionStrategy(TransitionStrategy):
    """
    Master (M1 -> M2):
    - Stricter rule: average >= 10/20 AND required fundamental units passed,
      or credits >= 45 with required fundamental units passed (per faculty rules).
    """

    def evaluate(self, average: float, credits: int, required_units_passed: bool) -> str:
        if average >= 10.0 and required_units_passed:
            return "Master: ADMITTED to next year (average >= 10 & required units passed)."
        if credits >= 45 and required_units_passed:
            return "Master: ADMITTED WITH DEBT (credits >= 45 & required units passed)."
        return "Master: REPEAT YEAR (failed required units or insufficient credits)."


class AcademicContext:
    def __init__(self, strategy: TransitionStrategy):
        self._strategy = strategy

    def set_strategy(self, strategy: TransitionStrategy) -> None:
        self._strategy = strategy

    def check_transition(self, student_name: str, average: float, credits: int, required_units_passed: bool) -> str:
        decision = self._strategy.evaluate(average, credits, required_units_passed)
        return f"{student_name} (avg={average}, credits={credits}, req_units={required_units_passed}) -> {decision}"


# --- Q2: Bank Credit Strategies (With vs. Without Interest) ---
class CreditStrategy(ABC):
    @abstractmethod
    def calculate_repayment(self, principal: float, years: int) -> dict:
        pass


class InterestCreditStrategy(CreditStrategy):
    """Conventional bank loan with annual interest rate."""

    def __init__(self, annual_rate: float = 0.06):
        self.annual_rate = annual_rate

    def calculate_repayment(self, principal: float, years: int) -> dict:
        total = principal * (1 + self.annual_rate * years)
        monthly = total / (years * 12)
        return {
            "type": f"With Interest ({self.annual_rate * 100:.1f}%/yr)",
            "principal": principal,
            "total_repayment": round(total, 2),
            "monthly_payment": round(monthly, 2),
        }


class InterestFreeCreditStrategy(CreditStrategy):
    """Interest-free (0%) credit procedure."""

    def calculate_repayment(self, principal: float, years: int) -> dict:
        total = principal
        monthly = total / (years * 12)
        return {
            "type": "Without Interest (0%)",
            "principal": principal,
            "total_repayment": round(total, 2),
            "monthly_payment": round(monthly, 2),
        }


class BankCreditContext:
    def __init__(self, strategy: CreditStrategy):
        self._strategy = strategy

    def set_strategy(self, strategy: CreditStrategy) -> None:
        self._strategy = strategy

    def process_credit(self, principal: float, years: int) -> dict:
        return self._strategy.calculate_repayment(principal, years)


if __name__ == "__main__":
    print("=== Q1: Bachelor vs Master Year Transition ===")
    ctx = AcademicContext(BachelorTransitionStrategy())
    print(ctx.check_transition("Yasmine", average=12.5, credits=60, required_units_passed=True))
    print(ctx.check_transition("Omar", average=9.2, credits=48, required_units_passed=True))

    ctx.set_strategy(MasterTransitionStrategy())
    print(ctx.check_transition("Wafa", average=13.8, credits=60, required_units_passed=True))
    print(ctx.check_transition("Nabil", average=10.5, credits=50, required_units_passed=False))

    print("\n=== Q2: Bank Credit With vs Without Interest ===")
    bank = BankCreditContext(InterestCreditStrategy(annual_rate=0.06))
    print("Loan 1:", bank.process_credit(principal=1_000_000, years=5))

    bank.set_strategy(InterestFreeCreditStrategy())
    print("Loan 2:", bank.process_credit(principal=1_000_000, years=5))
