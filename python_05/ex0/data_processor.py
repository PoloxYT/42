from typing import Any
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

    def ingest(self, data: list[int | float] | int | float) -> None:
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

    def ingest(self, data: list[dict[str, str]] | dict[str, str]) -> None:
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


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===")
    print("")
    print("Testing Numeric Processor...")
    test1 = NumericProcessor()
    test2 = NumericProcessor()
    test3 = NumericProcessor()
    test4 = NumericProcessor()
    print(" Trying to validate input '42':", test1.validate(42))
    print(" Trying to validate input 'Hello':", test2.validate('Hello'))
    print(" Test invalid ingestion of string 'foo' without prior validation:")
    try:
        test3.ingest('foo')
    except TypeError as e:
        print(" Got exception:", e)
    process: list[int | float] = [1, 2, 3, 4, 5]
    print(" Processing data:", process)
    test4.ingest(process)
    print(" Extracting 3 values...")
    res = test4.output()
    print(" Numeric value", f"{res[0]}:", res[1])
    res = test4.output()
    print(" Numeric value", f"{res[0]}:", res[1])
    res = test4.output()
    print(" Numeric value", f"{res[0]}:", res[1])
    print("")
    print("Testing Text Processor...")
    testtext1 = TextProcessor()
    print(" Trying to validate input '42':", testtext1.validate(42))
    process2 = ['Hello', 'Nexus', 'World']
    print(" Processing data:", process2)
    testtext1.ingest(process2)
    print(" Extracting 1 value...")
    res = testtext1.output()
    print(" Text value", f"{res[0]}:", res[1])
    print("")
    print("Testing Log Processor...")
    testlog1 = LogProcessor()
    print(" Trying to validate input 'Hello':", testlog1.validate('Hello'))
    proc3 = [{'level': '', 'message': ''}, {'level': '', 'message': ''}]
    proc3[0] = {'log_level': 'NOTICE', 'log_message': 'Connection to server'}
    proc3[1] = {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}
    print(" Processing data:", proc3)
    testlog1.ingest(proc3)
    print(" Extracting 2 values...")
    res = testlog1.output()
    print(" Log entry", f"{res[0]}:", res[1])
    res = testlog1.output()
    print(" Log entry", f"{res[0]}:", res[1])
