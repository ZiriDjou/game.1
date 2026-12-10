"""
TP 6 - Practical Work 3.7.2: Facade Pattern (Book pp. 84-85)

Q2 - Critique of Algérie Poste's Two Strategies:
1. Unique Counter (Facade approach - all operations at one counter):
   + Pros: Simple for the customer (one queue, one point of contact for CCP,
     ADE water bills, Sonelgaz bills, etc.); less confusion.
   - Cons: Slower throughput when complex operations block quick ones; employees
     must master all subsystems, increasing training cost and error risk.
2. Specialized Counter (one counter per operation):
   + Pros: Faster processing per operation; staff specialize and make fewer errors;
     short tasks aren't delayed by long ones.
   - Cons: Poor user experience if a customer needs multiple services (must queue
     multiple times); uneven queue load (some counters idle while others overflow).
"""


# --- Base Example from Book (pp. 84-85) ---
class Subsystem1:
    """CCP service."""

    def retrait(self) -> str:
        return "CCP: Retrait effectué."

    def virement(self) -> str:
        return "CCP: Virement effectué."


class Subsystem2:
    """ADE (Water) service."""

    def payer_facture_eau(self) -> str:
        return "ADE: Facture d'eau payée."


class Subsystem3:
    """Sonelgaz (Electricity & Gas) service."""

    def payer_facture_electricite_gaz(self) -> str:
        return "Sonelgaz: Facture d'électricité/gaz payée."


class AlgeriePosteFacade:
    def __init__(self, s1: Subsystem1 = None, s2: Subsystem2 = None, s3: Subsystem3 = None):
        self._s1 = s1 or Subsystem1()
        self._s2 = s2 or Subsystem2()
        self._s3 = s3 or Subsystem3()

    def operation_globale(self) -> str:
        results = [
            "Guichet Unique Algérie Poste:",
            self._s1.retrait(),
            self._s2.payer_facture_eau(),
            self._s3.payer_facture_electricite_gaz(),
        ]
        return "\n  ".join(results)


# --- Q1: Facade for CS Student Information Resources ---
class DepartmentSite:
    def get_announcements(self) -> str:
        return "[Department Site] Exam schedules and official notices."


class ELearningInfoPlatform:
    def get_cs_courses(self) -> str:
        return "[e-learning-Info] Master GSI MTI slides, TPs, and grades."


class UniversityELearningPlatform:
    def get_general_courses(self) -> str:
        return "[University e-learning] Common modules and Moodle resources."


class SocialMediaPages:
    def get_facebook_updates(self) -> str:
        return "[Facebook Pages] Department, Faculty, and University official updates."


class StudentGroups:
    def get_peer_discussions(self) -> str:
        return "[Student Groups] Peer Q&A, shared notes, and project teams."


class CSStudentPortalFacade:
    """Single unified entry point for all Computer Science student resources."""

    def __init__(self):
        self._dept_site = DepartmentSite()
        self._info_elearning = ELearningInfoPlatform()
        self._univ_elearning = UniversityELearningPlatform()
        self._facebook = SocialMediaPages()
        self._groups = StudentGroups()

    def get_daily_dashboard(self) -> str:
        items = [
            "=== CS Student Unified Information Portal ===",
            self._dept_site.get_announcements(),
            self._info_elearning.get_cs_courses(),
            self._univ_elearning.get_general_courses(),
            self._facebook.get_facebook_updates(),
            self._groups.get_peer_discussions(),
        ]
        return "\n".join(items)

    def get_academic_resources(self) -> str:
        return "\n".join([
            self._dept_site.get_announcements(),
            self._info_elearning.get_cs_courses(),
            self._univ_elearning.get_general_courses(),
        ])

    def get_community_updates(self) -> str:
        return "\n".join([
            self._facebook.get_facebook_updates(),
            self._groups.get_peer_discussions(),
        ])


if __name__ == "__main__":
    print("=== Base Example: Algérie Poste Facade ===")
    poste = AlgeriePosteFacade()
    print(poste.operation_globale())

    print("\n=== Q1: CS Student Resources Facade ===")
    portal = CSStudentPortalFacade()
    print(portal.get_daily_dashboard())
