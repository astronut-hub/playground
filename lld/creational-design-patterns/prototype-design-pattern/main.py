import copy
from abc import ABC, abstractmethod
from dataclasses import dataclass, field


class Prototype(ABC):
    @abstractmethod
    def clone(self) -> Prototype:
        pass

@dataclass
class ReportTemplate(Prototype):
    title: str
    theme: str
    sections: list[str] = field(default_factory=list)
    metadata: dict[str, str] = field(default_factory=dict)

    def clone(self) -> ReportTemplate:
        return copy.deepcopy(self)


def main() -> None:
    # Base prototype (imagine this took work to load/configure)
    base_report = ReportTemplate(
        title="Monthly Report",
        theme="dark",
        sections=["Summary", "Metrics"],
        metadata={"department": "Engineering", "confidential": "yes"},
    )

    q1_report = base_report.clone()
    q1_report.title = "Q1 Engineering Report"
    q1_report.sections.append("Roadmap")
    q1_report.metadata["quarter"] = "Q1"

    print("Original:", base_report)
    print("Clone:   ", q1_report)


if __name__ == "__main__":
    main()
