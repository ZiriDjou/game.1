"""
TP 6 - Practical Work 3.7.3: Proxy Pattern (Book pp. 86-87)

Includes:
- Base Example (fixed RealSubject/Proxy constructor)
- Q1: Stadium / Sports Hall access service with COVID-19 health-pass Proxy
- Q2: Visa application filing via specialized agency contracted by an Embassy
  (See README.md for the UML Proxy diagram)
"""

from abc import ABC, abstractmethod


# --- Base Example from Book (pp. 86-87) ---
class Subject(ABC):
    @abstractmethod
    def request(self) -> None:
        pass


class RealSubject(Subject):
    def request(self) -> None:
        print("RealSubject: Handling request.")


class Proxy(Subject):
    def __init__(self, real_subject: RealSubject) -> None:
        self._real_subject = real_subject

    def request(self) -> None:
        if self.check_access():
            self._real_subject.request()
            self.log_access()

    def check_access(self) -> bool:
        print("Proxy: Checking access prior to firing a real request.")
        return True

    def log_access(self) -> None:
        print("Proxy: Logging the time of request.")


# --- Q1: Stadium / Sports Hall Access with COVID-19 Health Pass Proxy ---
class VenueAccess(ABC):
    @abstractmethod
    def enter(self, visitor_name: str, has_valid_health_pass: bool) -> bool:
        pass


class StadiumAccess(VenueAccess):
    """RealSubject: grants physical entry to the stadium / sports hall."""

    def enter(self, visitor_name: str, has_valid_health_pass: bool = True) -> bool:
        print(f"[Stadium] Welcome inside, {visitor_name}!")
        return True


class HealthPassProxy(VenueAccess):
    """Proxy: verifies COVID-19 health pass before allowing stadium entry."""

    def __init__(self, stadium: StadiumAccess):
        self._stadium = stadium
        self.access_log = []

    def check_health_pass(self, visitor_name: str, has_valid_health_pass: bool) -> bool:
        if has_valid_health_pass:
            print(f"[HealthPassProxy] Valid COVID-19 pass verified for {visitor_name}.")
            return True
        print(f"[HealthPassProxy] ACCESS DENIED for {visitor_name}: invalid or missing health pass.")
        return False

    def enter(self, visitor_name: str, has_valid_health_pass: bool) -> bool:
        allowed = self.check_health_pass(visitor_name, has_valid_health_pass)
        self.access_log.append((visitor_name, "GRANTED" if allowed else "DENIED"))
        if allowed:
            return self._stadium.enter(visitor_name, has_valid_health_pass)
        return False


# --- Q2: Visa Application Filing via Specialized Agency Proxy ---
class VisaService(ABC):
    @abstractmethod
    def submit_application(self, applicant: str, documents: list) -> str:
        pass


class EmbassyVisaService(VisaService):
    """RealSubject: Embassy consular section that processes verified dossiers."""

    def submit_application(self, applicant: str, documents: list) -> str:
        return f"[Embassy] Visa dossier for {applicant} received for consular decision."


class VisaAgencyProxy(VisaService):
    """Proxy (e.g., TLScontact / VFS): collects documents, verifies completeness, forwards to Embassy."""

    REQUIRED_DOCS = {"passport", "application_form", "photo"}

    def __init__(self, embassy: EmbassyVisaService):
        self._embassy = embassy

    def submit_application(self, applicant: str, documents: list) -> str:
        missing = self.REQUIRED_DOCS - set(documents)
        if missing:
            return f"[VisaAgencyProxy] Rejected {applicant}'s file. Missing: {sorted(missing)}"
        print(f"[VisaAgencyProxy] Dossier complete for {applicant}. Forwarding to Embassy...")
        return self._embassy.submit_application(applicant, documents)


if __name__ == "__main__":
    print("=== Base Example: Proxy ===")
    real = RealSubject()
    proxy = Proxy(real)
    proxy.request()

    print("\n=== Q1: Stadium COVID-19 Health Pass Proxy ===")
    stadium_proxy = HealthPassProxy(StadiumAccess())
    stadium_proxy.enter("Amina", has_valid_health_pass=True)
    stadium_proxy.enter("Karim", has_valid_health_pass=False)

    print("\n=== Q2: Visa Agency Proxy ===")
    visa_proxy = VisaAgencyProxy(EmbassyVisaService())
    print(visa_proxy.submit_application("Wafa", ["passport", "photo"]))
    print(visa_proxy.submit_application("Wafa", ["passport", "application_form", "photo"]))
