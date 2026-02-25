from abc import ABC, abstractmethod
from typing import AsyncIterator


class STTProvider(ABC):
    @abstractmethod
    async def transcribe(self, audio: bytes) -> str:
        pass


class LLMProvider(ABC):
    @abstractmethod
    async def generate(self, history, text: str) -> str:
        pass


class TTSProvider(ABC):
    @abstractmethod
    async def synthesize(self, text: str) -> AsyncIterator[bytes]:
        pass