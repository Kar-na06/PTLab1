# -*- coding: utf-8 -*-
import xml.etree.ElementTree as ET

from DataReader import DataReader
from Types import DataType


class XmlDataReader(DataReader):

    def read(self, path: str) -> DataType:
        students: DataType = {}
        root = ET.parse(path).getroot()
        for student in root.findall("student"):
            name = student.get("name")
            subjects: list[tuple[str, int]] = []
            for subject in student.findall("subject"):
                title = subject.get("name")
                score = int(subject.text.strip())
                subjects.append((title, score))
            students[name] = subjects
        return students
