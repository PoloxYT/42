import typing
from typing import Any
from typing import Protocol
from abc import ABC, abstractmethod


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

    def ingest(self, data: int | float | list[float | int]) -> None:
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
            if isinstance(data, dict):
                raise TypeError("Improper text data")
            elif isinstance(data, list):
                for i in data:
                    if not isinstance(i, str):
                        raise TypeError("Improper text data")
                    elif isinstance(i, dict):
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


class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        pass


class CSV(ExportPlugin):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        data += [(0, "")]
        i = 0
        while i < len(data) - 1:
            if data[i + 1][0] == 0:
                end_char = ""
            else:
                end_char = ","
            print(f"{data[i][1]}", end=end_char)
            i += 1


class JSON(ExportPlugin):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        data += [(0, "")]
        i = 0
        print("{", end="")
        while i < len(data) - 1:
            if data[i + 1][0] == 0:
                end_char = ""
            else:
                end_char = ", "
            print(f"\"item_{data[i][0]}\": \"{data[i][1]}\"", end=end_char)
            i += 1
        print("}", end="")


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

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        i = 0
        stock_to_send: list[Any] = []
        for j in self.processors:
            while i < nb:
                try:
                    stock_to_send += [j[0].output()]
                    i += 1
                except IndexError:
                    break
            i = 0
            print(plugin.__class__.__name__, "Output:")
            plugin.process_output(stock_to_send)
            print("\n", end="")
            stock_to_send = []


if __name__ == "__main__":
    print("=== Code Nexus - Data Pipeline ===")
    print("")
    print("Initialize Data Stream...")
    datastream = DataStream()
    print("")
    print("== DataStream statistics ==")
    datastream.print_processors_stats()
    print("")
    print("Registering Processors")
    numproc = NumericProcessor()
    datastream.register_processor(numproc)
    textproc = TextProcessor()
    datastream.register_processor(textproc)
    logproc = LogProcessor()
    datastream.register_processor(logproc)
    print("")
    btch: list[Any] = ['Hello world']
    btch += [[3.14, -1, 2.71]]
    logmsg = 'Telnet access! Use ssh instead'
    btch += [[{'log_level': 'WARNING', 'log_message': logmsg}]]
    btch[2] += [{'log_level': 'INFO', 'log_message': 'User wil is connected'}]
    btch += [42]
    btch += [['Hi', 'five']]
    print("Send first batch of data on stream:", btch)
    datastream.process_stream(btch)
    print("== DataStream statistics ==")
    datastream.print_processors_stats()
    print("")
    print("Send 3 processed data from each processor to a CSV plugin:")
    csv = CSV()
    datastream.output_pipeline(3, csv)
    print("")
    print("== DataStream statistics ==")
    datastream.print_processors_stats()
    batch2: list[Any] = [21]
    batch2 += [['I love AI', 'LLMs are wonderful', 'Stay healthy']]
    batch2 += [[{'log_level': 'ERROR', 'log_message': '500 server crash'}]]
    notice_msg = 'Certificate expires in 10 days'
    batch2[2] += [{'log_level': 'NOTICE', 'log_message': notice_msg}]
    batch2 += [[32, 42, 64, 84, 128, 168]]
    batch2 += ['World hello']
    print("")
    print("Send another batch of data:", batch2)
    datastream.process_stream(batch2)
    print("")
    print("== DataStream statistics ==")
    datastream.print_processors_stats()
    json = JSON()
    print("")
    print("Send 5 processed data from each processor to a JSON plugin:")
    datastream.output_pipeline(5, json)
    print("")
    print("== DataStream statistics ==")
    datastream.print_processors_stats()
