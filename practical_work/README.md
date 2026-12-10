# TP 6 — Practical Work (Chapter 3: Design Patterns, Book pp. 83–90)

## Files
- `1_adapter.py` — Base `Person`/`Personne` adapter + Q2 Date format adapters (`YYYY/MM/DD` -> `MM/DD/YYYY`, `DD/MM/YYYY`).
- `2_facade.py` — Base Algérie Poste Facade + Q1 CS Student Resources Facade.
- `3_proxy.py` — Base Proxy + Q1 Stadium COVID-19 Health Pass Proxy + Q2 Visa Agency Proxy.
- `4_strategy.py` — Q1 Bachelor/Master Year Transition Strategies + Q2 Bank Credit (with/without interest).
- `5_observer.py` — Q1 Department Website Post Notifications + Q2 Calendar Reminder Notifications.

Run any file with:
```bash
python3 1_adapter.py
```

---

## Theoretical Questions

### 3.7.1 Adapter (Q1 — Analysis & Advantages)
The **Adapter** pattern wraps an incompatible existing class (Adaptee) so it conforms to the interface expected by a client (Target).
- **Reusability**: Reuses existing/legacy code without modifying it.
- **Open/Closed Principle**: Add new format adapters without changing client or adaptee code.
- **Single Responsibility**: Keeps conversion logic separate from business logic.

### 3.7.2 Facade (Q2 — Critique of Algérie Poste's Two Strategies)
- **Unique Counter (Facade)**: Easier for citizens (one queue for CCP, ADE, Sonelgaz), but slows down when long operations block quick ones and requires broader staff training.
- **Specialized Counters**: Faster per-service throughput and lower error rates, but forces multi-service customers to queue repeatedly and causes uneven counter queues.

### 3.7.3 Proxy (Q2 — Visa Application Agency Proxy Diagram)
```mermaid
classDiagram
    class Client {
        +apply_for_visa()
    }
    class VisaService {
        <<interface>>
        +submit_application(applicant, documents)
    }
    class EmbassyVisaService {
        +submit_application(applicant, documents)
    }
    class VisaAgencyProxy {
        -embassy: EmbassyVisaService
        +check_documents(documents)
        +submit_application(applicant, documents)
    }

    Client --> VisaService
    VisaService <|.. EmbassyVisaService
    VisaService <|.. VisaAgencyProxy
    VisaAgencyProxy o--> EmbassyVisaService : forwards verified dossier
```
