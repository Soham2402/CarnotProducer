from abc import ABC, abstractmethod
from typing import Any, Generator


class ParseDataSource(ABC):
    """Responsible for extracting raw data from a given source type."""
    @abstractmethod
    def parse(self) -> Generator[Any, None, None]:
        """Yields parsed data items from the source."""
        pass


class GenerateData(ABC):
    """Responsible for generating or outputting data from parsed content."""
    @abstractmethod
    def generate(self, data: Any) -> None:
        """Processes or outputs data in a certain format/destination."""
        pass
