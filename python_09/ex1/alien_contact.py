from pydantic import BaseModel, Field, ValidationError, model_validator
from enum import Enum
from datetime import datetime


class ContactType(Enum):
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType = Field()
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(default=None, max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode="after")
    def validate_contact(self) -> "AlienContact":
        if self.contact_id[0] != "A" or self.contact_id[1] != "C":
            msg = "Contact ID must start with \"AC\" (Alien Contact)"
            raise ValueError(msg)
        if self.contact_type == ContactType.physical:
            if self.is_verified is not True:
                raise ValueError("Physical contact reports must be verified")
        if self.contact_type == ContactType.telepathic:
            if self.witness_count < 3:
                msg = "Telepathic contact requires at least 3 witnesses"
                raise ValueError(msg)
        if self.signal_strength > 7.0 and not self.message_received:
            msg = "Strong signals (> 7.0) should include received messages"
            raise ValueError(msg)
        return self


if __name__ == "__main__":
    try:
        contact = AlienContact(
            contact_id="AC_2024_001",
            timestamp=datetime.fromisoformat("2026-12-25T10:31:12"),
            location="Area 51, Nevada",
            contact_type=ContactType.radio,
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=3,
            message_received="Greetings from Zeta Reticuli"
        )
        print("Alien Contact Log Validation")
        print("======================================")
        print("Valid contact report:")
        print("ID:", contact.contact_id)
        print("Type:", contact.contact_type)
        print(f"Signal: {contact.signal_strength}/10")
        print(f"Duration: {contact.duration_minutes} minutes")
        print("Witnesses:", contact.witness_count)
        print(f"Message: '{contact.message_received}'")
        print("======================================")
        print("Expected validation error:")
        print("Telepathic contact requires at least 3 witnesses")
    except ValidationError as e:
        print(e.errors()[0]["msg"].removeprefix("Value error, "))
