from typing import Any
from abc import ABC, abstractmethod
import typing


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.stocked_data: list[Any] = []
        self.index = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        index = self.index
        value = f"{self.stocked_data[0]}"
        res = (index, value)
        self.index += 1
        iter = 0
        for i in self.stocked_data:
            try:
                self.stocked_data[iter] = self.stocked_data[iter + 1]
                iter += 1
            except IndexError:
                del self.stocked_data[iter]
                iter = 0
                break
        return (res)


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, int) or isinstance(data, float):
            return True
        elif isinstance(data, list):
            for i in data:
                if not isinstance(i, int) and not isinstance(i, float):
                    return False
            return True
        else:
            return False

    def ingest(self, data: float | int | list[int | float]) -> None:
        try:
            if isinstance(data, list):
                for i in data:
                    if not isinstance(i, int) and not isinstance(i, float):
                        raise TypeError("Improper numeric data")
                self.stocked_data += data
            elif isinstance(data, int) or isinstance(data, float):
                self.stocked_data += [data]
            else:
                raise TypeError("Improper numeric data")
        except TypeError:
            raise TypeError("Improper numeric data")


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        elif isinstance(data, list):
            for i in data:
                if not isinstance(i, str):
                    return False
            return True
        else:
            return False

    def ingest(self, data: str | list[str]) -> None:
        try:
            if isinstance(data, list):
                for i in data:
                    if not isinstance(i, str):
                        raise TypeError("Improper text data")
                self.stocked_data += data
            elif isinstance(data, str):
                self.stocked_data += [data]
            else:
                raise TypeError("Improper text data")
        except TypeError:
            raise TypeError("Improper text data")


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            return True
        elif isinstance(data, list):
            for i in data:
                if not isinstance(i, dict):
                    return False
            return True
        else:
            return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        try:
            if isinstance(data, list):
                buff: list = []
                for i in data:
                    if not isinstance(i, dict):
                        raise TypeError("Improper log data")
                    instr = f"{i['log_level']}: {i['log_message']}"
                    buff += [instr]
                self.stocked_data = buff
            elif isinstance(data, dict):
                instr = f"{data['log_level']}: {data['log_message']}"
                self.stocked_data += [instr]
            else:
                raise TypeError("Improper log data")
        except TypeError:
            raise TypeError("Improper log data")


class DataStream():
    def __init__(self) -> None:
        self.processors: list[Any] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.processors += [[proc, 0]]

    def process_stream(self, stream: list[typing.Any]) -> None:
        for i in stream:
            for j in self.processors:
                try:
                    j[0].ingest(i)
                    if not isinstance(i, list):
                        j[1] += 1
                    else:
                        j[1] += len(i)
                    processed = True
                    break
                except TypeError:
                    processed = False
                except KeyError:
                    processed = False
            if processed is False:
                print("DataStream error - Can't process element in stream:", i)
            processed = True

    def print_processors_stats(self) -> None:
        if not self.processors:
            print("No processor found, no data")
        for i in self.processors:
            name = i[0].__class__.__name__
            n = ""
            index = 0
            for c in name:
                if c.capitalize() == c and index != 0:
                    n += f" {c}"
                else:
                    n += c
                index += 1
            p = i[1]
            nameandprocessed = f"{n}: total {p} items processed, "
            r = len(i[0].stocked_data)
            print(f"{nameandprocessed}remaining {r} on processor")


if __name__ == "__main__":
    print("=== Code Nexus - Data Stream ===")
    print("")
    print("Initialize Data Stream...")
    datastream = DataStream()
    print("== DataStream statistics ==")
    datastream.print_processors_stats()
    print("")
    print("Registering Numeric Processor")
    numproc = NumericProcessor()
    datastream.register_processor(numproc)
    print("")
    batch: list[Any] = ['Hello world']
    batch += [[3.14, -1, 2.71]]
    logmsg = 'Telnet access! Use ssh instead'
    batch += [[{'log_level': 'WARNING', 'log_message': logmsg}]]
    batch[2] += [{'log_level': 'INFO', 'log_message': 'User wil is connected'}]
    batch += [42]
    batch += [['Hi', 'five']]
    print("Send first batch of data on stream:", batch)
    datastream.process_stream(batch)
    print("== DataStream statistics ==")
    datastream.print_processors_stats()
    print("")
    print("Registering other data processors")
    textproc = TextProcessor()
    logproc = LogProcessor()
    datastream.register_processor(textproc)
    datastream.register_processor(logproc)
    print("Send the same batch again")
    datastream.process_stream(batch)
    print("== DataStream statistics ==")
    datastream.print_processors_stats()
    print("")
    part1 = "Consume some elements from the data processors:"
    print(part1, "Numeric 3, Text 2, Log 1")
    datastream.processors[0][0].output()
    datastream.processors[0][0].output()
    datastream.processors[0][0].output()
    datastream.processors[1][0].output()
    datastream.processors[1][0].output()
    datastream.processors[2][0].output()
    print("== DataStream statistics ==")
    datastream.print_processors_stats()
