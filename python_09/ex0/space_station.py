from pydantic import BaseModel, Field, ValidationError
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime = Field()
    is_operational: bool = Field(default=True)
    notes: str | None = Field(default=None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")
    try:
        iss = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime.fromisoformat("2026-12-25T10:31:12")
        )
        print("Valid station created:")
        print("ID:", iss.station_id)
        print("Name:", iss.name)
        print(f"Crew: {iss.crew_size} people")
        print(f"Power: {iss.power_level}%")
        print(f"Oxygen: {iss.oxygen_level}%")
        if iss.is_operational is True:
            print("Status: Operational")
        else:
            print("Status: Not Operational")
        if iss.notes:
            print("Notes:", iss.notes)
    except ValidationError as e:
        print(e.errors()[0]["msg"].removeprefix("Value error, "))
    print("========================================")
    print("Expected validation error:")
    print("Input should be less than or equal to 20")


if __name__ == "__main__":
    main()
