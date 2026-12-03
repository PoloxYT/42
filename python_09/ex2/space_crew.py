from pydantic import BaseModel, Field, ValidationError, model_validator
from enum import Enum
from datetime import datetime


class Rank(Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime = Field()
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def mission_validation(self) -> "SpaceMission":
        if self.mission_id[0] != "M":
            raise ValueError("Mission ID must start with \"M\"")
        high_graded = 0
        is_active = 0
        crew_members = 0
        for i in self.crew:
            crew_members += 1
            if i.rank in (Rank.commander, Rank.captain):
                high_graded += 1
            if i.is_active is True:
                is_active += 1
        if high_graded < 1:
            raise ValueError("Must have at least one Commander or Captain")
        experienced_crew_members = 0
        if self.duration_days > 365:
            for i in self.crew:
                if i.years_experience >= 5:
                    experienced_crew_members += 1
            if experienced_crew_members < crew_members * 0.5:
                error = "need 50% experienced crew (5+ years)"
                raise ValueError(f"Long missions (> 365 days) {error}")
        if crew_members != is_active:
            raise ValueError("All crew members must be active")
        return self


if __name__ == "__main__":
    print("Space Mission Crew Validation")
    print("=========================================")
    try:
        sarah = CrewMember(
            member_id="SCONNO",
            name="Sarah Connor",
            rank=Rank.commander,
            age=19,
            specialization="Mission Command",
            years_experience=4,
            is_active=True,
        )
        john = CrewMember(
            member_id="JSMITH",
            name="John Smith",
            rank=Rank.lieutenant,
            age=19,
            specialization="Navigation",
            years_experience=3,
            is_active=True,
        )
        alice = CrewMember(
            member_id="AJOHNS",
            name="Alice Johnson",
            rank=Rank.officer,
            age=19,
            specialization="Engineering",
            years_experience=5,
            is_active=True,
        )
        mars = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date=datetime.fromisoformat("2026-12-25T10:31:12"),
            duration_days=900,
            crew=[sarah, john, alice],
            mission_status="planned",
            budget_millions=2500.0,
        )
        print("Valid mission created:")
        print("Mission:", mars.mission_name)
        print("ID:", mars.mission_id)
        print("Destination:", mars.destination)
        print("Duration:", mars.duration_days, "days")
        print(f"Budget: ${mars.budget_millions}M")
        size = 0
        for i in mars.crew:
            size += 1
        print("Crew size:", size)
        print("Crew members:")
        for i in mars.crew:
            print(f"- {i.name} ({i.rank.value}) - {i.specialization}")
        print("=========================================")
        print("Expected validation error:")
        print("Mission must have at least one Commander or Captain")
    except ValidationError as e:
        print(e.errors()[0]["msg"].removeprefix("Value error, "))
