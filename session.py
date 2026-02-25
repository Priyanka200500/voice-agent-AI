from enum import Enum
from dataclasses import dataclass


class SessionState(str, Enum):
    INTRO = "INTRO"
    LIVE = "LIVE"


@dataclass
class Turn:
    user: str
    assistant: str


class VoiceSession:
    def __init__(self):
        self.state = SessionState.INTRO
        self.history: list[Turn] = []